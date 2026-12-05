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
