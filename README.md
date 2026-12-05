# Quietly

Quietly is a writing-first social journal. The frontend demo lets you keep journal entries, publish entries to your demo feed, and follow sample writers.

## Run the frontend

Install Node.js 24 LTS. From the repository root, run:

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open the URL Vite prints, usually http://localhost:5173. Use Ctrl+C to stop the server. On macOS or Linux, use `npm` in place of `npm.cmd`.

```powershell
npm.cmd run lint
npm.cmd run build
npm.cmd run preview
```

## Walk through the demo

1. Open **Write**, enter a title and some text, and save with **Private journal** selected.
2. Open **My Journal**. Edit your entry, change its visibility to **Publish to demo feed**, and save again.
3. Check **Home** for the published entry. Switch the entry back to private to remove it from the feed.
4. Open **Discover** and follow a sample writer to see their writing in **Home**.
5. Edit your display name and bio in **Profile**. Reload to check that your changes persist in the current browser and origin.
6. Open **Landing** by clicking the Quietly wordmark. The account screens explain how to continue to the demo.

## How the frontend fits together

| Part | Purpose |
| --- | --- |
| `frontend/src/main.jsx` | Mounts React and starts React Router. |
| `frontend/src/App.jsx` | Connects routes and shares journal, follow, and profile state across pages. Saves that state to browser storage. |
| `frontend/src/pages/` | Renders the feed, editor, journal, writer discovery, profile, landing, and account previews. |
| `frontend/src/sampleData.js` | Provides sample writers and their entries. |
| `frontend/src/index.css` | Styles layouts, responsive navigation, buttons, and forms. |

The demo stores entries in the browser. Visibility controls determine whether an entry appears in the local feed. Use sample content. Account registration, login, shared posts, and data sync belong to the backend phase.

## Backend models

The backend uses Django and a local SQLite database. In PowerShell, from the repository root:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/admin/ to manage accounts, entries, and follows. An entry with an empty publication date is a draft. A future date keeps the entry hidden until that date.

| Model | Purpose |
| --- | --- |
| Account | Django user credentials, unique username and email, display name, and bio. |
| Entry | A text journal entry with private, followers-only, or public visibility. |
| Follow | A one-way relationship between two accounts. |
| Like | A single reaction per account and entry. |
| Comment | A text reply to a published entry. |

Use `Entry.objects.visible_to(viewer)` to look up entries for readers and `Entry.objects.following_feed(viewer)` for the feed. Use the functions in `journal/services.py` to create likes and comments with visibility checks. Future API endpoints should read related likes and comments through a visible entry. The React demo currently uses browser storage. Signup, session login, and the API connection are the next phase.

## Host the demo on Render

The root render.yaml Blueprint defines a static React site, a Django web service, and a PostgreSQL database. React continues to use browser storage while the API is pending. The Django service exposes /healthz/ and /admin/.

1. Push the branch containing render.yaml to GitHub.
2. In the Render dashboard, choose **New > Blueprint**, connect the repository, and select that branch.
3. Review the services and deploy. Once the backend is live, open /healthz/ on its URL and look for a 200 response with status ok.

The Blueprint generates the Django secret and supplies the database URL. It applies migrations at startup so it can run on a free web service. The hosted database starts empty and has its own admin accounts. The free PostgreSQL instance expires after 30 days. Use a persistent database plan for a longer-lived deployment.
