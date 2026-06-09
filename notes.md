# Internship Hunt — Backend Notes

My personal "wish I knew this earlier" log. Not a tutorial — just things that bit me, surprised me, or finally clicked.

---

## 🛠 Mac & Terminal Setup

- `python3 --version` → check Python version (need 3.11+)
- Homebrew = standard Mac package manager. Install once, use forever.
- `code .` opens current folder in VS Code (set up via Cmd+Shift+P → "Shell Command: Install 'code' command")
- `Ctrl+C` (not Cmd+C) stops a running server in Terminal
- `Cmd+T` opens a new Terminal tab (useful: server in one tab, commands in another)
- `ls` lists files in current folder
- `pwd` shows where I am in the file system

---

## 🐍 Python Virtual Environments

- A venv = isolated mini-pantry for each project. Keeps dependencies separate.
- Create: `python3 -m venv venv`
- Activate: `source venv/bin/activate` → prompt gets `(venv)` prefix
- **MUST reactivate every new Terminal session**: `source venv/bin/activate`
- Forgetting to activate = #1 source of "command not found" errors
- Delete the `venv/` folder = environment is gone. Mac is untouched.
- Always add `venv/` to `.gitignore` (don't commit it to GitHub)

---

## 📦 The Tools Installed

- **FastAPI** = web framework. Lets me define routes that respond to HTTP requests.
- **Uvicorn** = the actual web server. FastAPI is the chef, Uvicorn is the waiter.
- **SQLAlchemy** = ORM. Translates between Python and SQL databases.
- **Pydantic** = data validation (comes with FastAPI). Auto-rejects bad request data.
- **SQLite** = database that lives in a single `.db` file. Zero setup. Perfect for dev.

---

## 🌐 The Mental Model of a Web App

```
Browser  →  sends URL request  →  Uvicorn  →  FastAPI  →  Python function  →  returns data
Browser  ←  receives JSON      ←  Uvicorn  ←  FastAPI  ←
```

- `127.0.0.1` = "this computer talking to itself" (localhost)
- Port `8000` = default for Uvicorn (can be anything, just a numbered door)
- Visiting a URL = browser knocks on that port, asks for a path
- Every web app on Earth follows this exact pattern (Instagram, banks, Swiggy)

---

## 🚀 Running the Server

- `uvicorn main:app --reload`
  - `main` = the file `main.py`
  - `app` = the FastAPI instance inside that file (`app = FastAPI()`)
  - `--reload` = auto-restart whenever I save the file (magic for dev)
- "Could not import module 'main'" = file doesn't exist, or I'm in wrong folder, or typo
- When in doubt, run `ls` and `pwd` first
- `http://127.0.0.1:8000/docs` = FastAPI's auto-generated Swagger UI (test routes without curl/Postman)

---

## 🎯 The Four HTTP Verbs (CRUD)

| Verb   | What it does | Decorator       |
|--------|--------------|-----------------|
| GET    | Read data    | `@app.get`      |
| POST   | Create data  | `@app.post`     |
| PUT    | Update data  | `@app.put`      |
| DELETE | Remove data  | `@app.delete`   |

- CRUD = Create, Read, Update, Delete — backbone of every web app
- IDs go in the URL (`/movies/3`), data goes in the request body (JSON)
- Don't cram data into the URL — use the body for anything beyond identifiers

---

## 🔍 FastAPI Patterns

- `@app.get("/path/{name}")` → decorator says "run this function when someone visits this URL"
- URL parameters: anything in `{curly_braces}` becomes a function argument
- FastAPI auto-converts types: `def f(x: int)` → rejects non-integers automatically
- Return a Python dict → FastAPI auto-converts to JSON
- `raise HTTPException(status_code=404, detail="message")` → proper error response
- 404 = "not found"; 200 = OK; 422 = validation error (FastAPI throws this on bad input)

---

## 🗄 Database (SQLAlchemy + SQLite)

- `Base = declarative_base()` → parent class for all my table models
- A class extending `Base` = a table. Its attributes = columns.
- `Base.metadata.create_all(bind=engine)` → creates tables in the DB file if missing
- `SessionLocal()` = open a fresh connection (like dialing a phone)
- `db.close()` = always close it (hang up the phone). Don't leak connections.

### The core query patterns
- `db.query(Movie).all()` → all rows
- `db.query(Movie).filter(Movie.id == 3).first()` → first match, or None
- `db.query(Movie).filter(Movie.title.ilike(f"%{title}%")).first()` → case-insensitive search
- `db.add(obj)` + `db.commit()` → save new row
- `obj.field = new_value` + `db.commit()` → update row
- `db.delete(obj)` + `db.commit()` → remove row

### ⚠️ THE BIG ONE
- `db.commit()` is **mandatory** or changes don't save. Like Cmd+S for the DB.
- Editing a Python object alone does NOTHING to the database until commit.

---

## 📋 Pydantic Models

- Separate from SQLAlchemy models. Different jobs.
- SQLAlchemy model (`Movie`) = represents the database table.
- Pydantic model (`MovieCreate`, `MovieUpdate`) = validates incoming JSON.
- Use small focused Pydantic classes for different actions:
  - `MovieCreate` for POST (all fields required)
  - `MovieUpdate` for PUT (only the field being changed)
- FastAPI knows: parameter typed as a Pydantic model → comes from request body

---

## ⚠️ Errors I've Actually Hit

- **"command not found: uvicorn"** → forgot to activate venv
- **"Could not import module 'main'"** → no `main.py` in current folder
- **422 Unprocessable Entity** → request JSON doesn't match Pydantic schema
- **Changes "disappear" after server restart** → forgot `db.commit()`
- **Database connection errors** → forgot `db.close()` somewhere

---

## 🧠 Mental Models That Clicked

- Web app = client asks, server answers. Both sides just exchange messages.
- Decorators (`@app.get`) = sticky notes attached to functions that tell FastAPI what to do
- ORM = a translator. I write Python, it writes SQL.
- `--reload` flag means I can code and see changes instantly — huge for learning
- Active recall > re-reading. Test myself, don't just re-read notes.

---

## 🧭 Workflow Habits (Build These In)

- Always activate venv first: `source venv/bin/activate`
- Commit to GitHub at the end of every coding session, even if ugly
- Test every new route in `/docs` before moving on
- Read error messages fully — they almost always tell you what's wrong
- When stuck, run `ls` and `pwd` before assuming the code is broken
- Don't memorize syntax — understand patterns. Syntax is googleable.

---

## 🔥 Things to NEVER Do

- Don't commit `venv/` to GitHub (use `.gitignore`)
- Don't skip `db.commit()`
- Don't put sensitive data (API keys, passwords) in code — use `.env` files later
- Don't tutorial-hop. Pick one resource, finish it, move on.
- Don't spend more than 20 min stuck without asking or googling

---

## 📚 Reference Links (Keep Handy)

- FastAPI docs: https://fastapi.tiangolo.com
- FastAPI tutorial: https://fastapi.tiangolo.com/tutorial/
- SQLAlchemy quickstart: https://docs.sqlalchemy.org/en/20/orm/quickstart.html
- Pydantic docs: https://docs.pydantic.dev
- HTTP status code reference: https://httpstatuses.com

---

## 📝 Add Future Lessons Below This Line

<!-- 
Format suggestion:
- One-line takeaway, written in past tense ("X did Y because Z")
- Date it if you want to see how fast you're learning
-->