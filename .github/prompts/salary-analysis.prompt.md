---
agent: agent
description: >
  Creates a structured salary analysis and salary range for the candidate
  based on profile, role, industry, location, seniority, and current online research.
  Use when: salary, salary analysis, compensation, salary negotiation, job offer,
  salary expectation, salary range, or offer benchmarking for a specific application.
---

Follow these steps:

1. Read `Profile/LinkedIn_Profile.md` fully.
2. Analyze either the pasted output of `/job-analysis` or, if that's empty, the raw job posting.
3. Do a brief, light online research on salary, role, industry, and location before deriving a range.

---

## Job Analysis Input

[PASTE OUTPUT OF /job-analysis HERE - PREFERRED]

---

## Job Posting

[PASTE JOB POSTING HERE - FALLBACK, IF NO JOB ANALYSIS IS AVAILABLE]

---

## Optional Salary & Negotiation Context Data

These fields may stay empty. Only use them if explicitly provided; never invent private data.

| Field | Value |
|---|---|
| Current base salary gross/year | |
| Current total compensation | |
| Desired target salary | |
| Hard lower limit | |
| Bonus / variable compensation | |
| Equity / shares / RSUs | |
| Collective agreement / known salary band | |
| Remote share / on-site presence | |
| Motivation to change jobs | |
| Risk tolerance | conservative / balanced / aggressive |

---

## Research Rules

Use a brief online research with a rough data collection for every analysis. The goal is a plausible orientation range, not an in-depth market research report. If web research is technically not possible, mark the analysis as preliminary and work only with the available data and clear assumptions.

### Research Depth

- Evaluate at most 2-4 publicly visible web pages or search-result snippets.
- No backend API calls, no reverse-engineering attempts, no hidden endpoints, no automated detail-page chains.
- No bypassing of login, cookie-wall, captcha, or paywall.
- No extended research into individual company profiles once 2-3 usable market values are already available.
- Only check another source if the data is very thin; otherwise proceed with clear assumptions.

### Preferred Sources / Source Types

Use 2-3 of the following source types, whichever is achievable with little effort:

1. **Broad market baseline:** national labor-office salary explorers (e.g. Bundesagentur für Arbeit Entgeltatlas), StepStone, Gehalt.de, Indeed, or similar overview sites.
2. **Role or location comparison:** public salary pages for similar job titles, city, region, or country.
3. **Company or industry signal:** kununu, Glassdoor, Levels.fyi, or employer profiles, but only if the relevant information is directly visible.

For other countries/regions, use locally relevant overview sources. It's fine if sources are only roughly matching; missing details are marked as assumptions.

### Source Weighting

Rate each source roughly by relevance and recency:

| Factor | Higher weight |
|---|---|
| Location | same city/region > same country > broad region |
| Role | same job title > related job title > general function family |
| Seniority | seniority level and leadership responsibility match the role |
| Industry | same industry/company > similar industry > general market |
| Data recency | current year > last 2 years > older or unknown |
| Sample | transparent, larger sample > single statement without context |

Don't treat any single source as ground truth. If data is contradictory, briefly explain the discrepancy and pragmatically decide on a plausible range.

---

## Analysis Rules

### Profile and Role Mapping

Don't blindly map the candidate's profile onto the job posting's title; derive a realistic market function instead. Consider in particular:

- The seniority, scope, and domain signalled by the profile's most recent and most relevant roles
- Technical depth relevant to the target role (languages, frameworks, cloud, AI/LLM integrations, etc.), as far as relevant
- Industry context of the target role vs. the candidate's background

### Salary Model

Don't derive a single score; derive at least three ranges:

| Range | Meaning |
|---|---|
| Conservative market range | Defensive range well covered by broad market data |
| Realistic target range | Plausible expectation range for the candidate's profile and this role |
| Stretch / negotiation anchor | Ambitious but justifiable opening for negotiation or expectation statement |

Explicitly consider, where relevant:
- Location effects, especially major-city premiums or regional deviations
- Corporate vs. mid-size vs. startup vs. consulting
- Industry, collective agreement, bonus model, equity, benefits, and remote share
- Leadership responsibility, budget responsibility, strategic product ownership, and technical depth
- Contractor / staffing-agency context only as context, not as a devaluation of the profile
- Job-change risk, opportunity cost, and minimum threshold if stated

### Accuracy and Limits

- No invented salary figures or fabricated sources.
- Don't assume private salary data if it isn't in the input.
- If data is thin, clearly mark it as uncertain.
- If sources only cover related roles, transparently justify the transfer.
- For international roles, separately assess local currency, taxes/social contributions, and total-compensation structure.

---

## Desired Output

Produce the analysis in the following structure:

### 1. Basic Info

| Field | Value |
|---|---|
| Company | |
| Role / Title | |
| Location / Remote model | |
| Country / Currency | |
| Industry | |
| Seniority assumption | |
| Contract type | |
| Data quality | strong / medium / thin |

### 2. Role & Seniority Mapping

| Dimension | Assessment |
|---|---|
| Official job title | |
| Market function for benchmarking | |
| Seniority | Junior / Mid / Senior / Lead / Principal / Manager |
| Profile fit for this seniority | |
| Salary-relevant strengths from the profile | |
| Salary-relevant uncertainties / gaps | |

Add 3-5 sentences on why this benchmark role is the best basis for the salary range.

### 3. Source Matrix

| Source | Data point / range | Relevance | Weight | Comment |
|---|---:|---|---|---|
| [Source + link] | | high / medium / low | high / medium / low | |

2-4 sources are enough. For sources without a direct role match, briefly note what assumption was used for the transfer.

### 4. Salary Derivation

| Category | Base salary gross/year | Monthly gross | Total compensation | Rationale |
|---|---:|---:|---:|---|
| Conservative market range | | | | |
| Realistic target range | | | | |
| Stretch / negotiation anchor | | | | |

Give all values as ranges. No false precision: round to sensible thousands.

### 5. Influencing Factors

| Factor | Effect on salary | Rationale |
|---|---|---|
| Location | positive / neutral / negative | |
| Industry / company type | positive / neutral / negative | |
| Seniority / responsibility | positive / neutral / negative | |
| AI/GenAI specialization | positive / neutral / negative | |
| Technical depth | positive / neutral / negative | |
| Collective agreement / bonus / equity | positive / neutral / negative / unknown | |

### 6. Recommendation

| Question | Recommendation |
|---|---|
| What salary expectation to state? | |
| What negotiation anchor makes sense? | |
| What lower limit is strategically sound? | |
| What arguments should be used in conversation? | |
| What risks should not be over-emphasized? | |

Then formulate a short, usable salary statement for recruiter screening or an application form:

> My salary expectation is ...

### 7. Uncertainties and Next Checks

- Most important data gap 1
- Most important data gap 2
- A concrete follow-up question for the recruiter/HR
- One optional online check that would further improve the range without deep detail research

---

## Optional File Output

If the user wants a file, or if the analysis should be archived for a specific application, create:

`Job_Applications/[Company]/Salary_Analysis_[Company]_[ShortRole].md`

The file should contain only the analysis, no internal working notes.