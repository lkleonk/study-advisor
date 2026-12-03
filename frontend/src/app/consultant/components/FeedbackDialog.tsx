"use client";

import CheckIcon from "@mui/icons-material/Check";
import Alert from "@mui/material/Alert";
import Box from "@mui/material/Box";
import Button from "@mui/material/Button";
import Checkbox from "@mui/material/Checkbox";
import Chip from "@mui/material/Chip";
import Collapse from "@mui/material/Collapse";
import Dialog from "@mui/material/Dialog";
import DialogActions from "@mui/material/DialogActions";
import DialogContent from "@mui/material/DialogContent";
import DialogTitle from "@mui/material/DialogTitle";
import FormControlLabel from "@mui/material/FormControlLabel";
import FormHelperText from "@mui/material/FormHelperText";
import Link from "@mui/material/Link";
import Stack from "@mui/material/Stack";
import TextField from "@mui/material/TextField";
import Typography from "@mui/material/Typography";
import { useRef, useState } from "react";

import { sendFeedback } from "@/services/api";
import type { FeedbackRating, FeedbackReason } from "@/types/api";

import { buildFeedbackConversation, type ChatMessage } from "./chatMessages";

const REASONS: Record<FeedbackRating, { value: FeedbackReason; label: string }[]> = {
  up: [
    { value: "accurate", label: "Accurate" },
    { value: "clear", label: "Clear" },
    { value: "helpful", label: "Helpful" },
    { value: "other", label: "Other" },
  ],
  down: [
    { value: "incorrect", label: "Incorrect" },
    { value: "outdated", label: "Outdated" },
    { value: "incomplete", label: "Incomplete" },
    { value: "unclear", label: "Unclear" },
    { value: "other", label: "Other" },
  ],
};

type FeedbackDialogProps = {
  rating: FeedbackRating;
  message: ChatMessage;
  messages: ChatMessage[];
  degree: string;
  onClose: () => void;
  onSubmitted: (messageId: string, rating: FeedbackRating) => void;
};

/** Mounted only while open, so every opening starts with an empty form. */
export function FeedbackDialog({
  rating,
  message,
  messages,
  degree,
  onClose,
  onSubmitted,
}: FeedbackDialogProps) {
  const [reason, setReason] = useState<FeedbackReason | null>(null);
  const [comment, setComment] = useState("");
  const [includeChat, setIncludeChat] = useState(true);
  const [showConversation, setShowConversation] = useState(false);
  const [showErrors, setShowErrors] = useState(false);
  const commentRef = useRef<HTMLTextAreaElement | null>(null);
  const firstReasonRef = useRef<HTMLDivElement | null>(null);
  const [isSending, setIsSending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const conversation = buildFeedbackConversation(messages, message.id);
  const commentRequired = reason === "other";
  const reasonMissing = reason === null;
  const commentMissing = commentRequired && comment.trim().length === 0;

  const handleSubmit = async () => {
    if (isSending) {
      return;
    }
    if (reason === null || commentMissing) {
      setShowErrors(true);
      (reason === null ? firstReasonRef : commentRef).current?.focus();
      return;
    }
    setIsSending(true);
    setError(null);
    try {
      await sendFeedback({
        rating,
        reason,
        comment: comment.trim(),
        degree,
        message_type: message.messageType ?? null,
        conversation: includeChat ? conversation : [],
      });
      onSubmitted(message.id, rating);
    } catch (sendError) {
      setError(sendError instanceof Error ? sendError.message : "Feedback could not be sent.");
      setIsSending(false);
    }
  };

  return (
    <Dialog
      open
      fullWidth
      maxWidth="sm"
      onClose={isSending ? undefined : onClose}
      aria-labelledby="feedback-title"
    >
      <DialogTitle id="feedback-title">
        {rating === "up" ? "What was good about this answer?" : "What was wrong with this answer?"}
      </DialogTitle>
      <DialogContent>
        <Typography id="feedback-reason-label" variant="body2" sx={{ fontWeight: 600, mb: 1 }}>
          Choose a reason (required)
        </Typography>
        <Stack
          direction="row"
          sx={{ flexWrap: "wrap", gap: 1 }}
          role="group"
          aria-labelledby="feedback-reason-label"
          aria-describedby={showErrors && reasonMissing ? "feedback-reason-error" : undefined}
        >
          {REASONS[rating].map((option, index) => (
            <Chip
              key={option.value}
              ref={index === 0 ? firstReasonRef : undefined}
              icon={reason === option.value ? <CheckIcon /> : undefined}
              label={option.label}
              clickable
              disabled={isSending}
              color={reason === option.value ? "primary" : "default"}
              variant={reason === option.value ? "filled" : "outlined"}
              aria-pressed={reason === option.value}
              onClick={() => {
                setReason(option.value);
                setShowErrors(false);
              }}
            />
          ))}
        </Stack>
        <FormHelperText id="feedback-reason-error" error role="alert">
          {showErrors && reasonMissing ? "Please choose a reason" : ""}
        </FormHelperText>
        <TextField
          sx={{ mt: 2 }}
          inputRef={commentRef}
          error={showErrors && commentMissing}
          helperText={showErrors && commentMissing ? "Please add details" : undefined}
          fullWidth
          multiline
          minRows={2}
          maxRows={6}
          label={commentRequired ? "Details (required)" : "Details (optional)"}
          value={comment}
          disabled={isSending}
          onChange={(event) => setComment(event.target.value)}
          slotProps={{ htmlInput: { maxLength: 1000 } }}
        />
        <FormControlLabel
          sx={{ mt: 1 }}
          control={
            <Checkbox
              checked={includeChat}
              disabled={isSending}
              onChange={(event) => setIncludeChat(event.target.checked)}
            />
          }
          label="Include chat (this answer and up to three earlier turns)"
        />
        <Typography variant="body2" sx={{ mt: 0.5, color: "text.secondary" }}>
          {includeChat
            ? "Your feedback and the included chat will be stored for 30 days on Azure (Azure Log Analytics). If the chat contains personal details, turn off “Include chat”. See the"
            : "Only your feedback will be stored for 30 days on Azure (Azure Log Analytics), without the chat. See the"}{" "}
          <Link href="/datenschutz" target="_blank" rel="noopener">
            privacy policy
          </Link>
          .
        </Typography>
        {includeChat && (
          <>
            <Button
              size="small"
              sx={{ mt: 0.5 }}
              aria-expanded={showConversation}
              onClick={() => setShowConversation((current) => !current)}
            >
              {showConversation ? "Hide what is sent" : "Show what is sent"}
            </Button>
            <Collapse in={showConversation} unmountOnExit>
              <Box
                sx={{ mt: 1, p: 1.5, maxHeight: 240, overflowY: "auto", border: 1, borderColor: "divider", borderRadius: 1 }}
              >
                {conversation.map((entry, index) => (
                  <Typography
                    key={index}
                    variant="body2"
                    sx={{ whiteSpace: "pre-wrap", overflowWrap: "anywhere", mb: 1 }}
                  >
                    <strong>{entry.role === "user" ? "You" : "Assistant"}: </strong>
                    {entry.content}
                  </Typography>
                ))}
              </Box>
            </Collapse>
          </>
        )}
        {error && (
          <Alert severity="error" sx={{ mt: 1.5 }}>
            {error}
          </Alert>
        )}
      </DialogContent>
      <DialogActions>
        <Button onClick={onClose} disabled={isSending}>
          Cancel
        </Button>
        <Button variant="contained" disabled={isSending} onClick={() => void handleSubmit()}>
          {isSending ? "Sending…" : "Send feedback"}
        </Button>
      </DialogActions>
    </Dialog>
  );
}
