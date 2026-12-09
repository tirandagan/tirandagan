# LinkedIn profile update: matching the GitHub page

Drafted 9 December 2026 for linkedin.com/in/tdagan, from the profile as it stood that day and the
new GitHub profile page (github.com/tirandagan). The target reader is **enterprise AI leaders**:
hiring managers and clients for senior AI and data work.

Every fact below comes from your own LinkedIn entries, your own LinkedIn post about BePrepared, or
your GitHub READMEs. Nothing is invented. Lines marked **[you]** need a fact only you have.

Scores from the LinkedIn skill's scripts:

| | Now | Proposed |
|---|---|---|
| Headline (audience, outcome, proof, searchability, clarity) | 33/100, rewrite | 85/100, ship |
| About section checks (visible part before "see more", length, call to action) | no proof or call to action above the fold | pass, 1,830 of 2,600 characters |
| Whole-profile completeness | 93/100 | 100/100 |

## Order to do it in (about an hour)

1. Banner (2 minutes): upload `linkedin-banner.png` from this folder.
2. Headline (2 minutes).
3. Contact info: replace the dead website link (2 minutes).
4. About (5 minutes).
5. Featured: add the GitHub links (5 minutes).
6. Experience edits (15 minutes).
7. Projects section (15 minutes).
8. Skills and education clean-up (15 minutes).

---

## 1. Banner

Upload [`linkedin-banner.png`](linkedin-banner.png) (3168 × 792 pixels, LinkedIn's 4:1 shape at
double resolution). It uses the same design as the GitHub banner. The left third stays empty on
purpose because LinkedIn places your photo there. It replaces the landscape photo.

## 2. Headline

**Now:** CEO & Co-Founder | Artificial Intelligence Ph.D. Researcher

**Proposed (85/100):**

```
AI advisor for enterprise teams | I build AI agents that do careful work and show their sources | ex-Cognizant Chief Digital Officer, ex-IBM Partner | PhD candidate in AI, Stevens
```

The first 60 characters, the part people see in search results and invitations, name who you are
for. The middle segment is the GitHub tagline, word for word.

**Alternative (92/100), if you prefer a business outcome over the GitHub line:**

```
AI advisor for enterprise teams, taking AI agents from pilot to production | ex-Cognizant Chief Digital Officer, $200M+ in solutions revenue | PhD candidate in AI, Stevens
```

Both drop "CEO & Co-Founder" of BePrepared from the headline. It stays as your current role in
Experience. If you want it in the headline, say so and I'll rebalance it.

## 3. Contact info

- **Website:** your "Personal" link, tirandagan.com, redirects to www.tirandagan.com, which does not
  respond. Replace it with `https://github.com/tirandagan` (type: Portfolio), or fix the site.
- The second link is a bit.ly "Portfolio" link. **[you]** Check that it still goes somewhere current.

## 4. About

Paste as is. The first two sentences are what shows before "…see more".

```
I build AI agents that do careful work, and the tools that let you check it.

I work with enterprise teams that want AI agents running in real workflows and need to trust what those agents produce.

• At Cognizant I was Chief Digital Officer for Communications, Media and Technology and founded its Industry Solutions Group, which grew to more than 400 people and generated over $200 million in revenue.
• Before that I was a Partner for emerging technologies at IBM, where I won the firm's largest-ever advisory deal, an AI guest experience for a major US theme park. Earlier, I built the media and entertainment advisory practice at Ernst & Young.
• Today I build the agents myself. My open-source Claude Code plugins review research papers, draw diagrams and schedule jobs on a university computing cluster. The paper reviewer was blind-tested on 14 papers from the 2025 International Conference on Learning Representations and ranked them much as the human reviewers did.
• I'm a PhD candidate in AI at Stevens Institute of Technology and a Provost Doctoral Fellow, researching how much of a software specification-mining pipeline a large language model can take over. I also developed and teach a graduate program in AI-assisted development at Fairleigh Dickinson University, where students build prototypes with enterprise partners in 8 to 10 weeks.

I hold an agent to the standard I'd hold a consultant to: every claim cites a source, and the work is tested against real cases before anyone relies on it.

If you're shaping your AI strategy and deciding where agents fit, or you have a pilot that needs to earn people's trust, message me or book time through my profile. My open-source work is at github.com/tirandagan.
```

Your current About mentions GE, which appears nowhere in Experience. The draft leaves it out.
**[you]** Add a GE role to Experience, or confirm it can go.

## 5. Featured

Add, in this order:

1. **Link:** `https://github.com/tirandagan`. Title: "My open-source AI agents and tools". This is
   the one thing a stranger can judge in 60 seconds.
2. **Link:** `https://github.com/tirandagan/agentic-paper-reviewer`. Title: "Agentic Paper
   Reviewer: a grounded referee report on your own paper".
3. Keep the article "I Told an AI What I Wanted, Not How. It Found My Notes." It is about agents,
   so it fits the new headline. Move it up.
4. Keep the BePrepared "Mission Control" post.

Remove from Featured (they stay elsewhere on the profile): the 2016 IBM Design Thinking certificate,
which is in Licenses & certifications, and the article "The AI Didn't Turn Evil" if you want
Featured to stay on what you build.

## 6. Experience

### CEO & Co-Founder, BePrepared Solutions (Jan 2026 to present)

Replace the description with:

```
• Launched BePrepared, an AI platform that turns a family's members, location and budget into a 14-day emergency plan, with alerts, kits and guidance.
• Shipped the platform as a solo developer in under 4 weeks for about $6,000 in AI and cloud services, with a separate AI workflow server that keeps the site fast while plans are generated.
```

Both facts come from your Featured post. **[you]** If that workflow server is the
`llm-workflow-server` repository on your GitHub, add a third line: "The workflow server is open
source: github.com/tirandagan/llm-workflow-server".

### Consultant, Signal Sphere (Jul 2023 to present)

Replace with (same claims, plainer words, acronyms spelled out):

```
I help companies put AI agents into production, using AI-first software development tools we built at Signal Sphere, with integrations and data work for customer care, advertising, manufacturing and sales.
```

**[you]** Add one result with a number: a client outcome, how many deployments, or time saved.
This entry has no checkable result yet.

### Principal Advisor, Signal Sphere (Jul 2023 to present)

```
I advise boards and C-suites in telecommunications, media, consumer packaged goods, healthcare, banking and financial services, and technology on strategy, product, global markets and AI adoption.
```

### Adjunct Professor (2024 to 2026)

- Fix the school's name: it is **Fairleigh Dickinson University**, not "Dickenson". To get the
  school's logo, re-pick it from LinkedIn's list.
- **[you]** Add how many students, cohorts or prototypes so far. That turns it into an outcome.

### Smaller fixes

- **Ernst & Young entry:** "E.W. Scrippsusing" is missing a space: "E.W. Scripps using".
- **IBM entry:** "Head of Information Technology, 2013 to 2017" repeats the description of
  "Partner, Emerging Technologies". **[you]** Delete it, or give it its own description.

## 7. Projects (new section)

Profile → Add section → Recommended → Add projects. Associate each one with "Stevens Institute of
Technology" or leave it unassociated. Each entry includes its link.

| Project | Start | URL | Description |
|---|---|---|---|
| Agentic Paper Reviewer | Nov 2026 | github.com/tirandagan/agentic-paper-reviewer | Claude Code plugin that writes a grounded referee report on your own research paper, with a novelty check against arXiv. Blind-tested on 14 papers from the 2025 International Conference on Learning Representations, its scores ranked them much as the human reviewers did. |
| Diagram Generator | Mar 2026 | github.com/tirandagan/claude-diagram-generator | Claude Code plugin, listed in Anthropic's plugin directory. Describe a diagram in a sentence and it picks the right type from more than 20, renders it, fixes its own errors and saves the editable source. |
| Presentation Brain | Dec 2026 | github.com/tirandagan/presentation-brain | A presentation coach for AI agents: it critiques the story, then the slides, then the timing, with every finding tied to one of 185 dated sources. |
| Caruca v2 (PhD research) | Aug 2026 | github.com/tirandagan/caruca_v2 | Measures how much of Caruca's specification-mining pipeline for shell commands (Lamprou et al., 2025) a large language model can carry out, against the original and human ground truth. |
| Jarvis | Dec 2026 | github.com/tirandagan/stevens-jarvis | Claude Code skill that gets jobs started on Stevens' graphics processing unit (GPU) cluster within a wait budget, and shops alternatives when they won't start. |

## 8. Skills

Your list of about 30 skills has nothing on large language models or agents, and several entries
look dated. Top skills are the five LinkedIn shows in your About section.

- **Set as Top skills:** AI Strategy · AI Agents · Digital Transformation · Large Language Models
  (LLM) · Digital Strategy (keep it: it has 24 endorsements).
- **Add:** AI Agents, Agentic AI, Large Language Models (LLM), Generative AI, AI Strategy, Claude
  Code, Python, Digital Transformation, Machine Learning.
- **Remove** (they read as filler to the new audience): Workplace by Facebook, On-air Experience,
  Digital Consoles, Follow-on Offerings, Core Competences, LinkedIn API, IBM Certified, Associate
  Engagement, Technology Intelligence, IT as a Service (ITaaS).

## 9. Education clean-up

Three schools appear twice.

- **Stevens Institute of Technology:** keep "Doctor of Philosophy, Artificial Intelligence, 2026 to
  present" with the fellowship line. Delete the second "Doctoral Candidate" entry. Change its
  activities text to: "Provost Doctoral Fellow · Carmella Falzarano Distinguished Ph.D. Fellow".
  The current text repeats "Doctor of Philosophy (Ph.D.), Computer Science" as an activity.
- **Tel Aviv University:** keep one MBA entry, the one that says "International Marketing and
  Finance".
- **Bachelor's degree:** listed under both Ramapo College of New Jersey and SUNY Oswego. **[you]**
  Keep the school that issued the degree, and mention the other in its description: "Cross-registered
  at …".

## 10. Recommendations

The two on Featured date from 2018 and 2019, and neither mentions AI agents. Ask two people for a
recommendation about a specific piece of work, and offer a first draft:

1. Someone from Cognizant's Industry Solutions Group, about building the group to 400 people and
   $200M+.
2. A Signal Sphere client or a Fairleigh Dickinson enterprise partner, about putting AI to work.

One of the current two comes from someone who shares your surname. A stranger may read it as
family, whatever the relationship, so once newer ones arrive, feature those instead.
