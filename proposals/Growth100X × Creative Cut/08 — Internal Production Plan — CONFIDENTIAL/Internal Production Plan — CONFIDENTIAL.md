# 🔒 Internal Production Plan: CONFIDENTIAL

> **Do not share with Growth100X or any client.** This file contains team size, capacity, cost assumptions and margin logic. None of it appears in the client deck.

*Prepared 4 Dec 2026. Every ₹ figure for internal cost is a **placeholder assumption** (marked ⚙️). Replace it with real editor costs before pricing. The live calculator is in `Capacity & Pricing Calculator.xlsx` in this folder.*

---

## 1. Capacity assumptions

| Item | Assumption | Note |
|---|---|---|
| Editors | 3 | All have existing client commitments |
| Hours each editor can give this client | **10–12 h/week** ⚙️ | Confirm with each editor before signing |
| Raw capacity | 30–36 h/week | Mon–Fri only, no planned weekend work |
| Non-production overhead | 20% | Calls, client messages, context switching, file management, renders |
| **Productive capacity** | **24–29 h/week ≈ 104–125 h/month** | **Plan commitments on 105 h** (lower bound) |
| Creative lead / strategy | Included in the above | Research, scripting and QC are done by the team, not extra people |

**Never assume all three editors are fully available.** If one editor drops to ~5 h/week, capacity falls to ~85 h/month, so cut volume rather than stretch.

---

## 2. Hours per video (realistic, including failures and revisions)

| Stage | A. Presenter-led Proof | B. Hybrid Explainer | C. Cinematic Micro-story | Standard short (client footage) |
|---|---|---|---|---|
| Research & scripting | 1.5 | 1.5 | 2.0 | 1.0 |
| Storyboard & prompts | 0.5 | 1.0 | 2.0 | 0.25 |
| AI generation incl. failed attempts | 0.75 (HeyGen) | 1.5 (4 shots) | 5.0 (~10 shots) | – |
| Screen capture / asset prep | 0.5 | – | – | 0.5 |
| Editing + motion graphics | 2.5 | 5.5 | 4.5 | 2.5 |
| Sound design + captions | 0.75 | 1.0 | 2.0 | 0.5 |
| Quality control | 0.5 | 0.5 | 0.5 | 0.25 |
| Revision allowance (2 rounds) | 1.0 | 1.5 | 2.0 | 0.75 |
| Communication & approvals | 0.5 | 0.5 | 0.5 | 0.25 |
| **Total, first run** | **8.5 h** | **13.0 h** | **18.5 h** | **6.0 h** |
| **Total, templated (Month 2+)** | **7.0 h** | **11.0 h** | **16.5 h** | **5.0 h** |

One-off setup in Month 1 (brand style frames, AE templates, avatar setup, character references): **~10 h**.

---

## 3. Capacity check by month

| Period | Mix | Hours | vs 105 h plan | Verdict |
|---|---|---|---|---|
| **Pilot** (2 weeks) | 1A + 1B + 1C + setup 10 h | 50 h (~25 h/wk) | – | ✅ Fits |
| Month 1, 8 videos | 5A + 2B + 1C + setup | 97 h | 92% | ✅ Comfortable |
| Month 1, 10 videos | 6A + 3B + 1C + setup | 118.5 h | 113% | ⚠️ Only at upper capacity (≥ 11.5 h/editor/wk) |
| Month 1, 12 videos | 8A + 3B + 1C + setup | 135.5 h | 129% | ❌ Not without standard-footage edits replacing avatar videos |
| Month 2–3, 12 videos | 8A + 3B + 1C (templated) | 105.5 h | 100% | ✅ Fits |
| Month 2–3, 14 videos | 9A + 4B + 1C | 123.5 h | 118% | ⚠️ Stretch, needs ~12 h/editor/wk |
| Month 2–3, 16 videos | 11A + 4B + 1C | 137.5 h | 131% | ❌ Only if Sumit supplies on-camera footage (standard edits at 5 h) |

### Recommended sustainable mix
- **Month 1:** commit to **8**, stretch to 10. Presented to the client as "8–12, depending on complexity and approvals".
- **Months 2–3:** commit to **12** (8 A · 3 B · 1 C), stretch to 14. Present 16 only if the client films raw footage, which lowers hours per video.
- **Cinematic:** maximum 1 per month on Scenario B credits. A second one is a paid add-on with extra time.
- **Buffer:** the 105 h plan already sits ~20% below raw capacity. Keep Friday afternoons for revisions and regenerations.

---

## 4. Internal cost & pricing logic

**Formula:** `Price = (Hours × loaded cost per hour × 1.10 PM overhead) ÷ (1 − margin)`

⚙️ **Placeholder loaded cost: ₹450/hour** (editor cost plus software share). Replace with real numbers in the calculator.

| Package | Hours | Internal cost (₹450/h + 10%) | **Floor price** (25% margin) | **Target price** (40% margin) |
|---|---|---|---|---|
| Paid pilot (3 videos: 1A+1B+1C) | 50 | ₹24,750 | **₹33,000** | **₹41,000** |
| Month 1 (8–10 videos) | 97–118.5 | ₹48,000–58,700 | ₹64,000–78,200 | ₹80,000–97,800 |
| Months 2–3 (12 videos) | 105.5 | ₹52,200 | ₹69,600 | ₹87,000 |

**Indicative per-video targets (40% margin, first run):** A ≈ ₹7,000 · B ≈ ₹10,700 · C ≈ ₹15,300 · Standard ≈ ₹5,000.

### Negotiation guidance
- **Ask for the client's budget first.** Do not quote before Discovery.
- If budget < floor, **reduce volume or shift the mix towards Format A / client footage.** Never cut QC or revisions.
- 90-day commitment can earn a modest discount (≤ 10%) on the target, never below the floor.
- Pilot: **50% advance**, balance on delivery, two revision rounds per video, approval SLA 24–48 h. Delayed approvals shift delivery dates.
- AI subscriptions are billed to the client's own accounts (Scenario A ≈ ₹10k/mo, B ≈ ₹18.4k/mo plus GST). **Never absorb AI costs into the fee** without pricing them in.
- Out-of-scope work (thumbnails, publishing, channel management, paid ads, extra cinematic pieces) is quoted separately.

### Risks to watch
| Risk | Mitigation |
|---|---|
| Editors' other clients spike | Commit at 105 h, not 125 h; use overlapping batches |
| AI regeneration overruns | Hard credit ceiling per video; drafts on cheap models first |
| Slow client approvals | 24–48 h approval SLA in the agreement; batch approvals on Tuesdays |
| Avatar likeness/consent issues | Written consent from Sumit or licensed stock avatars only |
| Expectation of virality | Every document states no guaranteed views; targets set only after baseline |
| Scope creep (thumbnails, posting) | Responsibilities confirmed in writing at Discovery |

---

## 5. Weekly production rhythm (internal)
- **Editor 1:** Format A series owner (avatar + screen proof), ~4 videos/week in Months 2–3.
- **Editor 2:** Format B explainers + motion template library.
- **Editor 3:** Format C cinematic + QC owner for all videos (fresh eyes).
- Scripts and hooks are drafted Monday with Claude and finalised by the creative lead. Client approval happens Tuesday. Generation runs Wednesday; edits Thursday; QC and delivery Friday.
- Overlap: batch N in edit while batch N+1 is in script and approval.
