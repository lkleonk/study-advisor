import { expect, test } from "@playwright/test";

test("a student can choose a degree and receive a chat reply", async ({ page }) => {
  // Record what the frontend sends so we can check it at the end.
  let selectedDegree: string | undefined;
  let sentMessage: string | undefined;
  let sentFeedback: Record<string, unknown> | undefined;

  // Prevent the optional WizardFlow popup from covering the chat during this test.
  await page.addInitScript(() => {
    localStorage.setItem("fu-consultant-wizardflow-promo-dismissed", "1");
  });

  // Replace backend requests with predictable responses; no real LLM is called.
  await page.route("**/api/**", async (route) => {
    const request = route.request();
    const path = new URL(request.url()).pathname;

    if (path === "/api/degrees" && request.method() === "GET") {
      // Offer one degree for the welcome dialog.
      await route.fulfill({ json: [{
        id: "msc_informatik",
        display_name: "M.Sc. Informatik",
        regulation: "2014 Studien- und Pruefungsordnung",
        plan_validation_enabled: true,
      }] });
      return;
    }

    if (path === "/api/usage" && request.method() === "GET") {
      // Give the student enough requests to use the chat.
      await route.fulfill({ json: {
        limit: 25,
        used: 0,
        remaining: 25,
        reset_at: "2099-01-01T00:00:00Z",
        service: { limit: 100, used: 0, remaining: 100 },
        session_inactivity_ttl_seconds: 7200,
        diagnostic_tracing_enabled: false,
        quota_scope: "client_ip",
      } });
      return;
    }

    if (path === "/api/sessions" && request.method() === "POST") {
      // Capture the chosen degree and pretend the backend created a session.
      selectedDegree = request.postDataJSON().degree;
      await route.fulfill({ json: { session_id: "test-session", degree: selectedDegree } });
      return;
    }

    if (path === "/api/sessions/test-session/message" && request.method() === "POST") {
      // Capture the question and return a fixed assistant reply.
      sentMessage = request.postDataJSON().content;
      await route.fulfill({ json: {
        reply: sentMessage === "Which modules are ungraded?"
          ? "Known ungraded options include:\n\n- **Wissenschaftliches Arbeiten** — 5 LP\n- **Softwareprojekt B** — 10 LP\n\nCheck the [degree rules](https://www.fu-berlin.de/)."
          : "The master's program requires 120 LP in total.",
        message_type: "degree_question",
        citations: [],
        rule_check_result: null,
        parsed_study_plan: null,
      } });
      return;
    }

    if (path === "/api/feedback" && request.method() === "POST") {
      sentFeedback = request.postDataJSON();
      await route.fulfill({ status: 204 });
      return;
    }

    // Make any unhandled API request visible as a failure in the app.
    await route.fulfill({ status: 404, json: { detail: `Unexpected API request: ${path}` } });
  });

  // Open the app and choose the master's degree in the welcome dialog.
  await page.goto("/consultant");
  await expect(page.getByRole("dialog", { name: "Welcome to Modulio" })).toBeVisible();
  await page.getByRole("button", { name: /M\.Sc\. Informatik/ }).click();
  await page.getByRole("button", { name: "Start consultation" }).click();

  // Type a question and send it through the real chat UI.
  await page.getByPlaceholder("Message or upload a transcript PDF")
    .fill("How many LP do I need?");
  await page.getByRole("button", { name: "Send message" }).click();

  // Check both the displayed answer and the requests sent by the frontend.
  await expect(page.getByText("The master's program requires 120 LP in total.")).toBeVisible();
  expect(selectedDegree).toBe("msc_informatik");
  expect(sentMessage).toBe("How many LP do I need?");

  // A list answer keeps semantic bullets, emphasis, and its source link in chat.
  await page.getByPlaceholder("Message or upload a transcript PDF")
    .fill("Which modules are ungraded?");
  await page.getByRole("button", { name: "Send message" }).click();
  const options = page.getByRole("list").filter({ hasText: "Wissenschaftliches Arbeiten" });
  await expect(options.getByRole("listitem")).toHaveCount(2);
  await expect(options.locator("strong")).toHaveText([
    "Wissenschaftliches Arbeiten", "Softwareprojekt B",
  ]);
  await expect(page.getByRole("link", { name: "degree rules", exact: true }))
    .toHaveAttribute("href", "https://www.fu-berlin.de/");

  // Feedback needs a reason and carries the conversation up to the rated answer.
  await page.getByRole("button", { name: "Bad answer" }).last().click();
  const send = page.getByRole("button", { name: "Send feedback" });
  await send.click();
  await expect(page.getByText("Please choose a reason")).toBeVisible();
  await page.getByRole("button", { name: "Other" }).click();
  await expect(page.getByText("Please choose a reason")).toHaveCount(0);
  await send.click();
  await expect(page.getByText("Please add details")).toBeVisible();
  expect(sentFeedback).toBeUndefined();
  await page.getByRole("button", { name: "Incomplete" }).click();
  await send.click();
  await expect(page.getByText("Thanks for your feedback")).toBeVisible();
  expect(sentFeedback).toMatchObject({ rating: "down", reason: "incomplete" });
  expect(sentFeedback?.conversation).toHaveLength(4);

  // Turning off "Include chat" sends the feedback without any conversation.
  await page.getByRole("button", { name: "Good answer" }).first().click();
  await page.getByRole("button", { name: "Helpful" }).click();
  await page.getByRole("checkbox", { name: /Include chat/ }).uncheck();
  await expect(page.getByRole("button", { name: "Show what is sent" })).toHaveCount(0);
  await send.click();
  await expect(page.getByText("Thanks for your feedback")).toHaveCount(2);

  // The footer's About us opens the project description.
  await page.getByRole("button", { name: "About us" }).click();
  const about = page.getByRole("dialog", { name: "About us" });
  await expect(about.getByRole("link", { name: "GitHub: om3re" }))
    .toHaveAttribute("href", "https://github.com/om3re");
  await about.getByRole("button", { name: "Close" }).click();
  await expect(about).toHaveCount(0);
  expect(sentFeedback).toMatchObject({ rating: "up", reason: "helpful", conversation: [] });
});
