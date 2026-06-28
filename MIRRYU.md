# Mirryu — Project Plan

**Tagline:** Your career, reflected back at you.
**Audience:** Tech and engineering professionals at every level — junior to senior, employed or job hunting.
**Core premise:** Most engineers are heads down and not tracking the bigger picture. Skills go stale, certifications expire, markets shift. Mirryu gives you a continuous pulse check on your career so you're never caught off guard.
**Key differentiator:** Everything else in this space is B2B — employers tracking their staff. Mirryu is owned by the individual. Your career data belongs to you.

---

## Name Shortlist

| Name | Status | Notes |
|---|---|---|
| Mirryu | Current | Mirror You compressed. Invented word, likely ownable. |
| BlueprHint | Reserve | Blueprint + Hint. Clever double meaning -- a plan that nudges rather than dictates. |

---

## What Blueprint Is (and Is Not)

**Is:** A personal career health monitor. Like a fitness tracker for your professional life.
**Is not:** A job board, a learning platform, or a recruitment tool (initially).

Three questions it answers at a glance:
1. Where am I strong?
2. Where am I exposed?
3. What should I be paying attention to right now?

---

## Tech Stack

| Layer | Technology | Reason |
|---|---|---|
| Backend | Python + FastAPI | Fast to build, easy to extend, async support |
| Database | PostgreSQL | Relational, proven, familiar |
| Frontend | React (Vite) | Component-driven UI, Recharts for charts |
| Charts | Recharts | Simple, composable, good radar chart support |
| Auth | JWT (initially) | Simple self-hosted auth for v1 |
| Email | SendGrid | Digest emails and cert expiry alerts |
| Market data | Scraping + jobs APIs | Skill demand signals |
| Deployment (v1) | Local / localhost | Just build and run it first |
| Deployment (v2) | AWS EC2 + RDS | Scale when ready |

---

## Feature Set (Full Vision)

### Core (Phase 1 — Build First)
- User account (register, login, JWT auth)
- Skill profile — add skills with proficiency level and last-used date
- Certification tracker — add certs with issuer, issue date, and expiry date
- Career goals — target role, target domain
- Dashboard with:
  - Radar chart (skill domain coverage)
  - Skill freshness list (ordered by how recently each skill was used)
  - Certifications panel (upcoming expiries highlighted)
  - Career health score (composite metric, explained below)

### Intelligence Layer (Phase 2)
- Market demand overlay — pull real signal on how in-demand each of your skills is
- Diversification warnings — "You are 80% backend Node.js. That is a single point of failure."
- Skill gap alerts — "You listed Senior DevOps as your target role. You are missing: Kubernetes, Terraform."
- Stale skill flags — "You have not used PHP in 18 months. Is this still relevant to your profile?"
- Hot tech alerts — "Rust is trending strongly in your domain. Worth investigating."

### Notifications (Phase 2)
- In-app notifications panel
- Email digest (weekly or monthly) — career health summary, alerts, suggestions
- Certification expiry reminders — 90 days, 30 days, 7 days before expiry

### Job Matching (Phase 3)
- Match your profile against a job description (paste in or pull from a board)
- Get a match percentage and a gap analysis
- Resource links to fill the gaps

### Job Board (Phase 4 — addon)
- Curated job listings relevant to your profile
- Match percentage shown inline
- Stretch goal, not a priority

---

## Career Health Score

A single number (0–100) that gives an at-a-glance read on how well-positioned you are. Composed of:

| Signal | Weight | Notes |
|---|---|---|
| Skill freshness | 25% | How recently have you actively used your skills |
| Skill breadth | 20% | Radar coverage across domains |
| Market alignment | 25% | How in-demand are your current skills |
| Certification status | 15% | Valid certs, none expiring, good coverage |
| Diversification | 15% | Not too concentrated in one tech or domain |

The score is designed to reward ongoing engagement, not just seniority. A junior who keeps their skills fresh and diversified can outscore a senior who has gone stale.

---

## Skill Domains (Radar Chart Axes)

These are the buckets used for the radar chart and diversification scoring:

- Frontend
- Backend
- Infrastructure / DevOps
- Data / ML / AI
- Security
- Mobile
- Testing / QA
- Architecture / System Design
- Soft Skills / Leadership

Each skill gets tagged to a domain. The radar shows coverage across all nine.

---

## Data Model

### users
```
id, email, password_hash, created_at, updated_at
```

### profiles
```
id, user_id, display_name, current_role, target_role, years_experience, created_at, updated_at
```

### skills
```
id, user_id, name, domain (enum), proficiency (1–5), last_used_date, is_active, created_at, updated_at
```

### certifications
```
id, user_id, name, issuer, issued_date, expiry_date, credential_url, is_active, created_at, updated_at
```

### notifications
```
id, user_id, type, message, is_read, created_at
```

### market_signals (Phase 2)
```
id, skill_name, demand_score, source, captured_at
```

---

## API Routes (Backend)

### Auth
```
POST /auth/register
POST /auth/login
POST /auth/refresh
```

### Profile
```
GET  /profile
PUT  /profile
```

### Skills
```
GET    /skills
POST   /skills
PUT    /skills/{id}
DELETE /skills/{id}
```

### Certifications
```
GET    /certifications
POST   /certifications
PUT    /certifications/{id}
DELETE /certifications/{id}
```

### Dashboard
```
GET /dashboard          — health score + all chart data in one call
GET /dashboard/score    — health score breakdown only
```

### Notifications
```
GET  /notifications
POST /notifications/{id}/read
```

---

## Frontend Pages

| Route | Purpose |
|---|---|
| `/` | Landing page (logged out) |
| `/login` | Login |
| `/register` | Register |
| `/dashboard` | Main career health dashboard |
| `/skills` | Manage skills |
| `/certifications` | Manage certifications |
| `/profile` | Edit profile and goals |
| `/notifications` | Notification history |

---

## Folder Structure

```
blueprint/
├── BLUEPRINT.md          ← this file
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env
│   ├── app/
│   │   ├── auth/
│   │   ├── profile/
│   │   ├── skills/
│   │   ├── certifications/
│   │   ├── dashboard/
│   │   ├── notifications/
│   │   └── db.py
├── frontend/
│   ├── package.json
│   ├── vite.config.ts
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── api/
│   │   └── App.tsx
└── docker-compose.yml    ← spins up Postgres locally
```

---

## Build Order (Day by Day)

### Week 1 — Foundation
- [ ] Init backend (FastAPI, DB connection, migrations)
- [ ] Init frontend (Vite + React + Tailwind)
- [ ] Auth (register, login, JWT)
- [ ] Profile CRUD
- [ ] Skills CRUD

### Week 2 — Core Dashboard
- [ ] Certifications CRUD
- [ ] Dashboard endpoint (aggregate data)
- [ ] Health score calculation
- [ ] Frontend: Radar chart
- [ ] Frontend: Skill freshness list
- [ ] Frontend: Certifications panel

### Week 3 — Polish and Intelligence
- [ ] Diversification warnings
- [ ] Stale skill flags
- [ ] Cert expiry highlighting (colour-coded)
- [ ] Notifications system (in-app)
- [ ] Basic market demand (manual seed data to start, scraping later)

### Week 4 — Email and Launch
- [ ] SendGrid integration — cert expiry reminders
- [ ] Weekly digest email
- [ ] Responsive design pass
- [ ] Localhost fully working, demo-ready

### Phase 2 (after v1 is solid)
- [ ] Real market demand data (scrape job boards for skill frequency)
- [ ] Job role matching / gap analysis
- [ ] AWS deployment (EC2 + RDS)
- [ ] Custom domain + landing page copy

---

## Business Model (Future Thinking)

| Tier | Price | Features |
|---|---|---|
| Free | $0 | 10 skills, 3 certs, no market data, no email digest |
| Pro | ~$8/mo | Unlimited skills and certs, market data, email digest, gap analysis |
| Team | TBD | Shared dashboards for small teams or bootcamps |

The individual-first angle makes it easy to offer a genuinely useful free tier and upsell on the intelligence layer. Market data and digest emails are the natural paywall.

---

## Open Questions (Decide as We Build)

- [ ] Auth: self-hosted JWT vs Clerk vs Supabase Auth?
- [ ] Market demand data source: scrape LinkedIn/Indeed job postings vs use a paid API?
- [ ] Proficiency scale: 1–5 numeric vs named levels (Beginner / Intermediate / Advanced / Expert)?
- [ ] Health score: show the breakdown or just the number?
- [ ] Mobile: responsive web first, or native app later (Flutter, per the AlturaFlow mobile doc)?

---

## Reading This Document

Every session, start by reading `BLUEPRINT.md`. It contains the full plan, current build order, and all open questions. Update the checkboxes as tasks are completed. Add new open questions as they arise. Do not start a session without reading this first.
