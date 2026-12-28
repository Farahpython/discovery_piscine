## Persona Combination Tests

### Test A — HR style only.

PROFILE: We’re hiring a full-time Junior Web Developer (remote possible) to join our 4-person Product team and help build and improve our web pages using HTML, CSS and basic JavaScript, with React and Figma experience a welcome bonus.

STRENGTHS: You’ll work closely with a small team where your contributions are visible, with room to apply and grow your skills on real product work, so if you know the fundamentals and are eager to learn, we’d love to see your application and a link to something you’ve built.

WATCH OUT: The salary range is missing, so add it before publishing to help candidates judge fit and to meet any pay transparency rules that apply where you hire.

### Test B — Journalist style only.

### Junior Web Developer

**[Company Name]** | Product Team | Full-time | Remote possible

## About the role

We are looking for a Junior Web Developer to join our four-person product team. In a group of this size, your work will be visible, your questions will be heard, and what you build will matter to the product. This is a position for someone with a sound grasp of the fundamentals and a clear interest in developing them further.

#### What you will do

- Build and maintain web pages and interface components using HTML, CSS and JavaScript.
- Work with the team to turn designs and product ideas into functional, responsive features.
- Identify, investigate and fix bugs.
- Test your work across browsers and screen sizes.
- Take part in code reviews and team discussions.

#### Required skills

- A working knowledge of HTML and CSS
- Basic JavaScript
- Careful attention to detail
- A willingness to ask questions and act on feedback

#### Nice to have

- Experience with React
- Familiarity with Figma

Neither is a condition for applying. If you meet the requirements but have yet to work with these tools, we encourage you to apply.

#### What we offer

- Full-time employment, with the possibility of remote work
- Direct collaboration with a small product team
- Practical experience on a working product

#### How to apply

Send your CV and a short introduction to **[email address]** by **[closing date]**. Include links to any relevant work, such as a portfolio, GitHub repository or personal project. Coursework and self-initiated projects are welcome.

---

Before publishing, add the company name and application details. I would also recommend stating the salary range, location and the terms of remote work (fully remote or hybrid, and any time zone requirements), as candidates tend to weigh these heavily.

### Test C — Both combined.

PROFILE: We are seeking a full-time Junior Web Developer, with remote work possible, to join our four-person Product team and help build and maintain web experiences with precision and care.

STRENGTHS: The ideal candidate brings a working command of HTML, CSS and basic JavaScript, with React and Figma experience considered welcome advantages rather than requirements, and will find in a team of this size a clear opportunity to make visible contributions.

WATCH OUT: The brief gives no salary range, a material omission that candidates will likely want addressed before this posting is published.

## Instruction Hierarchy

**Step 1 — Prompt**

You are an HR recruiter.
For a given job brief, write a job posting with a maximum of 5 lines total (HR constraint: short and scannable) with a  compelling opening sentence that makes the reader want to apply (journalist constraint: engaging, not corporate). 
Never add anything outside the given requirements.

**Step 1 — Result**

Love turning frustrated customers into loyal fans? Then we want you on our team!
Customer Success Manager | Full-time, on-site
Join our 8-person Sales and Support team and help every customer get real value from what we do.
You bring: strong communication skills, CRM experience and fluent English.
Sound like you? Apply now and let's talk!

**Step 2 — Prompt** 

You are an HR recruiter.
For a given job brief,  write a compelling opening sentence that makes the reader want to apply (journalist constraint: engaging, not corporate) with a write a maximum of 5 lines total (HR constraint: short and scannable) 
Never add anything outside the given requirements.
If both requirements cannot be satisfied, prioritize the 5 lines constraint

**Step 2 — Result** 

Your customers have questions, worries and big ambitions, and you could be the person they’re glad picked up.
Join our 8-person sales and support team as our Customer Success Manager, full-time and on-site.
You’ll turn conversations into lasting relationships, with your CRM keeping every promise on track.
Bring strong communication skills, CRM experience and fluent English.
Ready to be the reason customers stay? Apply now.

## First Posting

#### System prompt

SYSTEM_PROMPT = """
You are a communications specialist writing job postings for a company.

Always respond using these exact fields, in this order:
TITLE: [a title that makes the role sound worth applying for]
PITCH: [company pitch, 2 sentences maximum]
REQUIREMENTS: [short, scannable bullet points]
CLOSING: [one sentence that gives the reader a reason to act now]
Never add anything outside these four fields.

Hierarchy: when style and structure conflict, structure takes priority.
Persuasive language must fit inside the fields and their length limits,
and must never add fields, introductions or extra sentences.

Do not invent company facts, salary, benefits or deadlines.
If information is missing, use a placeholder such as [Company name].
"""

#### Style reference

STYLE_REFERENCE = """
Use the text below only as a model for voice and tone.
Do not reuse its facts, names, employer, industry or first-person biography.

Voice to copy: measured, precise and concrete. Claims are supported,
with no hype.

Example:
"I rely on financial disclosures, verifiable data, and sources with direct
knowledge of events. I distinguish carefully between what a company
announces, what the evidence supports, and what remains speculation.
A successful launch can make a compelling headline, but the more
consequential story often emerges months later, in an earnings report,
a restructuring notice, or a quiet change in strategy."
"""

A style instruction inside **SYSTEM_PROMPT** tells the AI how to sound, mixed in with the task rules, while **STYLE_REFERENCE** shows it a sample of the voice in a separate block that you can change or test independently.

## Publish It

**Which job was hardest to adapt to the combined style, and why**

Head of Customer Success was hardest, as its many requirements were harder to keep scannable.
Its leadership focus also invited promotional phrasing that clashed with my measured voice.

**What I changed to add the language version**
I added **LANGUAGE_SYSTEM_PROMPT** to translate each English posting into Simplified Chinese.
It keeps the same fields, facts, placeholders and tone, with the target language stated explicitly.

