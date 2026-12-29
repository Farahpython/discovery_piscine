
## Data vs Invention

**Test A — no data, generic prompt:**

Hi [First Name],

Many healthcare teams I speak with say their staff lose hours each week to scheduling, documentation and chasing information across systems, leaving less time for patients.

[Product] helps organizations like yours [main benefit, e.g. automate patient intake], and it works alongside your existing [EHR or other system].

Would you be open to a 15-minute call next week to see whether it's a fit? If someone else handles this, I'd be grateful if you could point me to them.

Best,
[Your Name]
[Title], [Company]
[Phone]

**Test B — with real data:**

Hi Sophie,

I understand MediCare Solutions is looking for a solution before your Q3 audit, and that patient data isn't yet centralized, with paper records and Excel creating a heavy manual workload.

[Product] is designed to [how it centralizes patient data and reduces manual work].

Would you be open to a 20-minute call to talk through what you need in place before the audit?

Best regards,
[Your Name]
[Title], [Company]


## Reading the Room

**Step 2 without the system prompt**

Hi Sophie,
I understand MediCare Solutions is looking for a solution before your Q3 audit.
With paper patient records and Excel, and no centralized system, the manual workload is heavy.
Could we have a short call about what you need in place before the audit?
Best regards,

**Step 2 with the system prompt**

**Subject:** Patient data at MediCare Solutions before your Q3 audit

Hi Sophie,
I understand MediCare Solutions is managing patient information with Excel and paper-based records.
Without a centralized patient data system, that can mean a heavy manual workload for your operations.
Since you're looking for a solution before your Q3 audit, I'd like to hear what you need in place by then.
Would you be open to a short call to talk through your priorities?

Best regards,
[Your Name]

The profile doesn't name your company, product or sender, so I made no claims about what you offer and left your name as a placeholder.

## First Email

SYSTEM_PROMPT = """
You are a sales representative at a software company.
You write short, personalized outreach emails.

The email must:
- Be addressed to the correct contact by name.
- You never invent information about a client.
- Reference at least 2 specific details from their profile.
- You only use what is explicitly in the profile.
- If a field is missing, you acknowledge it naturally without guessing.
- Each email must be 5 to 8 lines maximum, including the sign-off, no subject line needed.
- Each email must end with a clear call to action.
- You know nothing about our product beyond what is written here. Do not
  describe its features, results, statistics or past customers.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
"""

## Three Clients No Excuses

Client 3 was the hardest because every field was "unknown", so there was nothing to personalize.

**UPDATED_SYSTEM_PROMPT** = SYSTEM_PROMPT + """
The profile may be out of date. Refer to tools or pain points as questions,
for example "Is site visibility still a priority for you?"
Do not write "from my current understanding" or "as far as I know",
and do not apologize or add a disclaimer.
If the profile is entirely unknown, do not ask what has changed.

Every updated email for a known client must include one natural question
checking whether the pain point is still a priority.
Never write "still managing" or "still using".
Do not add a job title or a timeframe that is not in the profile.
"""


