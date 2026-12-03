import type {
  Citation,
  FeedbackRating,
  FeedbackRequest,
  MessageType,
  RuleCheckResult,
  StudyPlan,
  TranscriptUploadResponse,
} from "@/types/api";

import { CHAT_MESSAGES_STORAGE_KEY } from "./storage";

export type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  messageType?: MessageType;
  citations?: Citation[];
  ruleCheckResult?: RuleCheckResult | null;
  parsedStudyPlan?: StudyPlan | null;
  /** Set once feedback for this answer was sent. */
  feedback?: FeedbackRating;
};

// Keep in sync with the backend's FeedbackRequest limits.
const FEEDBACK_MAX_TURNS = 4;
const FEEDBACK_MAX_MESSAGE_LENGTH = 6000;
const TRANSCRIPT_UPLOAD_PREFIX = "Uploaded transcript: ";

export function createMessageId(): string {
  if (typeof crypto !== "undefined" && "randomUUID" in crypto) {
    return crypto.randomUUID();
  }
  return `${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

export function loadStoredChatMessages(): ChatMessage[] {
  if (typeof window === "undefined") {
    return [];
  }

  const stored = window.sessionStorage.getItem(CHAT_MESSAGES_STORAGE_KEY);
  if (!stored) {
    return [];
  }

  try {
    const parsed = JSON.parse(stored);
    if (!Array.isArray(parsed)) {
      return [];
    }

    const messages = parsed.filter(
      (message): message is ChatMessage =>
        typeof message === "object" &&
        message !== null &&
        !String((message as { id?: unknown }).id ?? "").startsWith("dummy-"),
    );
    if (messages.length !== parsed.length) {
      window.sessionStorage.setItem(CHAT_MESSAGES_STORAGE_KEY, JSON.stringify(messages));
    }
    return messages;
  } catch {
    return [];
  }
}

export function appendStoredChatMessages(messages: ChatMessage[]): void {
  if (typeof window === "undefined") {
    return;
  }

  const existing = loadStoredChatMessages();
  window.sessionStorage.setItem(
    CHAT_MESSAGES_STORAGE_KEY,
    JSON.stringify([...existing, ...messages]),
  );
}

/** Turn a transcript-upload result into the user+assistant pair shown in chat. */
export function buildTranscriptChatMessages(
  result: TranscriptUploadResponse,
): ChatMessage[] {
  return [
    {
      id: createMessageId(),
      role: "user",
      content: `${TRANSCRIPT_UPLOAD_PREFIX}${result.filename}`,
    },
    {
      id: createMessageId(),
      role: "assistant",
      content: result.reply,
      messageType: result.message_type,
      citations: [],
      ruleCheckResult: result.rule_check_result,
      parsedStudyPlan: result.parsed_study_plan,
    },
  ];
}

/**
 * The rated answer plus the turns before it, capped to what the backend accepts.
 * Uploaded file names are removed because they often contain a student's name.
 */
export function buildFeedbackConversation(
  messages: ChatMessage[],
  ratedMessageId: string,
): FeedbackRequest["conversation"] {
  const ratedIndex = messages.findIndex((message) => message.id === ratedMessageId);
  let start = ratedIndex;
  for (let turns = 0; start > 0 && turns < FEEDBACK_MAX_TURNS; ) {
    start -= 1;
    if (messages[start].role === "user") {
      turns += 1;
    }
  }

  const fileNames = messages
    .filter(
      (message) => message.role === "user" && message.content.startsWith(TRANSCRIPT_UPLOAD_PREFIX),
    )
    .map((message) => message.content.slice(TRANSCRIPT_UPLOAD_PREFIX.length))
    .filter((fileName) => fileName.length > 0);

  return messages
    .slice(start, ratedIndex + 1)
    .slice(-FEEDBACK_MAX_TURNS * 2)
    .map((message) => ({
      role: message.role,
      content: fileNames
        .reduce((text, fileName) => text.replaceAll(fileName, "[file name removed]"), message.content)
        .slice(0, FEEDBACK_MAX_MESSAGE_LENGTH),
    }));
}
