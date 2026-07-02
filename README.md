# ArcCode

ArcCode is a gamified coding practice platform. Solve data structures &
algorithms problems in a sandboxed "boss battle" arena, earn XP and level up,
and study the underlying concepts in a dedicated Study Center — all backed by
a FastAPI + SQLAlchemy API and a React frontend.

## Features

### Practice Arena
- Submit Python solutions to 12 problems spanning Arrays, Linked Lists, and
  Trees (Two Sum, Valid Anagram, Reverse Linked List, Invert Binary Tree,
  Trapping Rain Water, and more).
- Code runs in a **sandboxed execution engine**: `exec()` with a restricted
  `__builtins__` allowlist (no `import`, `open`, `eval`, or filesystem/network
  access), stdout capture, and per-test-case pass/fail results.
- Linked list and tree problems are supported via `ListNode`/`TreeNode`
  helper classes exposed to the sandbox, so submissions work with real node
  objects, not just plain lists.
- Each submission returns a **damage percentage** (0–100%, based on tests
  passed) and triggers a **boss counter-attack** on any failed test or
  runtime error.
- Solving problems awards **XP** (scaled by difficulty and capped so
  resubmitting an already-achieved score doesn't farm XP) and can **level
  up** your account.
- The Arena shows the boss's "true form" — a reference diagram of the
  underlying data structure for the selected problem.

### Study Center
- 23 study modules covering Arrays, Linked Lists, Trees, Stacks, Queues,
  Hash Tables, Graphs, Heaps, Tries, Dynamic Programming, Recursion, Sorting,
  Binary Search, Two Pointers, Sliding Window, Backtracking, Greedy
  Algorithms, Bit Manipulation, Union-Find, Sets, Matrices, Strings, and
  Big-O/Complexity Analysis.
- Each module has a concept breakdown (intro, common patterns, time
  complexity), a reference diagram where a good one exists, and a short
  interactive quiz with instant feedback.

### Progress Dashboard
- Level, total XP, and an XP-to-next-level progress bar.
- Per-category progress (Arrays / Linked Lists / Trees: defeated vs. total).
- Full problem history: status, best damage dealt, and completion date.

### Authentication
- JWT-based auth (`/api/auth/register`, `/api/auth/login`, `/api/auth/me`).
- Passwords hashed with bcrypt via passlib; tokens signed with HS256.
- React frontend persists the token in `localStorage` and gates all pages
  behind login.

## Tech Stack

| Layer | Tech |
|---|---|
| Backend | FastAPI, SQLAlchemy 2.0, Pydantic, python-jose (JWT), passlib/bcrypt |
| Database | SQLite by default, swappable for PostgreSQL via `DATABASE_URL` |
| Frontend | React 18, Vite, react-router-dom |
| Testing | pytest |

## Project Structure

```
ArcCode/
├── app/
│   ├── main.py          # FastAPI app, CORS, router wiring, legacy /submit
│   ├── database.py       # SQLAlchemy engine/session, init_db()
│   ├── models.py         # User, Problem, UserProgress, StudyModule
│   ├── schemas.py         # Pydantic request/response models
│   ├── security.py        # Password hashing + JWT helpers
│   ├── deps.py            # get_current_user auth dependency
│   ├── engine.py           # Sandboxed code execution engine
│   ├── seed.py              # Seed data: problems + study modules
│   └── routes/
│       ├── auth.py           # /api/auth/*
│       ├── arena.py          # /api/arena/*
│       └── study.py          # /api/study/*
├── scripts/
│   └── init_db.py         # Create tables + seed the database
├── tests/
│   └── test_engine.py     # Engine unit tests (pytest)
├── frontend/
│   └── src/
│       ├── pages/          # ArenaPage, StudyPage, ProgressPage
│       ├── components/      # Navbar, AuthForms
│       ├── AuthContext.jsx   # JWT/session state
│       ├── api.js             # Backend API client
│       └── conceptDiagrams.js # Shared diagram URL map
├── requirements.txt
└── conftest.py
```

## API Endpoints

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | `/health` | – | Health check |
| POST | `/submit` | – | Legacy unauthenticated code execution (no XP tracking) |
| POST | `/api/auth/register` | – | Create a user account |
| POST | `/api/auth/login` | – | Get a JWT access token (form-encoded) |
| GET | `/api/auth/me` | ✅ | Current user profile |
| GET | `/api/arena/problems` | – | List all problems |
| GET | `/api/arena/progress` | ✅ | Current user's problem progress |
| POST | `/api/arena/submit` | ✅ | Run a submission, update progress, award XP |
| GET | `/api/study/modules` | – | List all study modules |
| GET | `/api/study/modules/{id}` | – | Get one study module |
| GET | `/api/study/progress-by-category` | ✅ | Defeated/total counts per category |

Interactive API docs are available at `/docs` once the backend is running.

## Getting Started

### Backend

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt

# create tables and seed problems/study modules
./venv/bin/python -m scripts.init_db

# run the API (defaults to http://localhost:8000)
./venv/bin/uvicorn app.main:app --reload
```

By default the backend uses a local SQLite file (`arccode.db`). To use
PostgreSQL instead, set `DATABASE_URL` before running, e.g.:

```bash
export DATABASE_URL="postgresql://user:pass@host/dbname"
```

Set a real JWT signing secret before running anywhere beyond your own
machine (it falls back to an insecure default otherwise):

```bash
export ARCCODE_SECRET_KEY="<a long random string>"
```

### Frontend

```bash
cd frontend
npm install
npm run dev   # runs at http://localhost:5173
```

The frontend expects the backend at `http://localhost:8000` (see
`frontend/src/api.js`).

### Tests

```bash
./venv/bin/pytest tests/ -v
```
