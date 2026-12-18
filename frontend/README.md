# ThinkItTechIt Frontend

Standalone frontend package for the ThinkItTechIt platform. Built with React and Vite. The UI includes public multi-page routes, the admin interface, the supplied brand logo, blue/cyan visual styling and persistent dark/light mode.

## Requirements

- Node.js LTS and npm
- The FastAPI backend running at `http://127.0.0.1:8000` for course/content data and admin operations

## Run locally

Open a terminal in this `frontend` folder:

```bash
npm install
npm run dev
```

On Windows PowerShell or Command Prompt, the same npm commands apply. Open the URL printed by Vite, typically http://localhost:5173.

The Vite development proxy sends `/api` and `/uploads` requests to `http://127.0.0.1:8000`. Start the FastAPI backend separately. Without it, the public pages render but data-backed sections and admin operations cannot load.

## Build for deployment

```bash
npm run build
```

Vite writes the production frontend bundle to `dist/`. Deployment requires configuring the frontend host to forward `/api` and `/uploads` to the FastAPI service, or providing an equivalent API base URL/proxy in the deployment configuration.

## Routes

- `/` — home
- `/courses` — academy catalogue
- `/build-lab` — projects
- `/events` — events
- `/opportunities` — career opportunities
- `/community` — community groups
- `/about` — team, campuses, stories and partners
- `/shop` — product catalogue
- `/apply` — admissions information
- `/contact` — contact information
- `/admin` — admin sign-in and content dashboard

## Brand assets and modes

- `public/thinkittechit-logo.png` — logo image cropped from the image supplied for the project
- `public/thinkittechit-logo.svg` — studio SVG mark
- The selected dark/light theme is stored in browser local storage.
