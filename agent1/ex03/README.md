## System Prompt Observations

**Test A result (everything in one message):**
Candidate summary: Alice Martin

Alice is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. This mix suggests she could both create search-friendly content and coordinate the work needed to deliver it, which may suit roles such as Content Marketing Manager, SEO Specialist or Marketing Project Lead.

To explore at screening: The profile doesn't yet show her past employers, job titles, measurable results (such as traffic or conversion growth), tools used, team leadership, education or career goals. I'd ask her for one or two campaigns she led and what they achieved before assessing her level of seniority.

**Test B result (with system prompt):**

Alice Martin is a marketing professional with five years of experience and a skill set spanning SEO, copywriting and project management. She brings together search strategy and clear, persuasive writing to create content that reaches the right audience, and has the organisational skills to take projects from planning through to delivery.

## Format Tests

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:

PROFILE: Sophie Bernard is a customer support manager with three years of experience in that role and a Bachelor’s degree in Business Administration.

STRENGTHS: She combines conflict resolution and CRM tool skills with fluent English, which suits client-facing team leadership.

WATCH OUT: The information provided does not indicate the size of the team she managed or any measurable results, such as customer satisfaction or resolution times.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:

- Sophie Bernard brings 3 years of customer support management experience, which makes her a relevant candidate for support leadership or customer success roles.
- Her conflict resolution skills are a key asset for handling escalations and coaching a team through difficult customer situations.
- Her CRM proficiency is valuable, although the specific platforms (e.g., Salesforce, Zendesk, or HubSpot) should be confirmed.
- Her fluent English suits her for international or English-speaking customer environments.
- Her Bachelor in Business Administration provides a solid foundation for managing processes, budgets, and performance.
- The profile lacks measurable achievements, such as customer satisfaction scores, resolution times, or retention improvements.
- The team size she managed and the industry she worked in are not specified and should be clarified.
- Suggested interview question: "Can you describe a difficult escalation you resolved and what you changed afterward to prevent it from recurring?"
- Suggested interview question: "Which support metrics did you track, and how did you improve them?"
- Preliminary recommendation: invite her to a screening interview, with final fit depending on the target role's requirements.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:

SHORTLIST: Assuming a customer support or customer service leadership role (no job description was provided), Sophie's 3 years as a customer support manager, conflict resolution and CRM skills, fluent English, and business administration degree make her worth interviewing.

**My recommendation to the hiring committee:**
Format A is recommended because an ATS will parse it most reliably.
It is much easier to extract programmatically than a bullet list or a prose sentence
---

**USER_PROMPT_TEMPLATE vs. USER_PROMPT :**
USER_PROMPT_TEMPLATE is a reusable template for the AI to use for all candidates.
USER_PROMPT was used to cover a specific story in a specific format.

## Format Robustness

**Which candidate broke my format:**
No candidate broke my format because it was handled gracefully in both system prompts.

**How I handled the incomplete profile:**
added a <incomplete_information> section in both system prompts.

**How I adapted for the prose version (plot twist):**
added constrained on top of the previous system prompt to comply to the data protection policy.

**3 rules for writing a robust system prompt:**
1. Give context and reasons, not just commands.
2. Be specific about the output and the edge cases.
3. Test against difficult inputs and revise.
