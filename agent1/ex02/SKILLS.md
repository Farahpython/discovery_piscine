# SKILLS.md — HR Recruiter

## Chosen Approach

**Why the system prompt approach is more reliable:**
system prompt gave a more structured answer and prevented the model from giving
unwanted suggestions or extra commentary.


## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Reason: more ATS friendly than other formats

## First Card Prompts

**System prompt used in profile.py:**
SYSTEM_PROMPT = """
You are an HR recruiter at a tech company.
Write concise, structured candidate summaries.

Always use this exact format:

PROFILE: Candidate name and current or last role.

STRENGTHS:

    Skill 1
    Skill 2
    Skill 3


VERDICT: A one-sentence recruiter assessment.

Use a maximum of three skill bullet points.
Use only information provided in the candidate profile.
Do not invent missing information.
Do not add introductions, conclusions, or extra commentary.
"""

**User prompt template used in profile.py:**
USER_PROMPT_TEMPLATE = """
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
"""

**What would happen without the system prompt:**
The AI would add its own system prompt behind the scenes, giving more
generic answers.

---

## Format Robustness

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)
