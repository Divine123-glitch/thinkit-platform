# ThinkItTechIt Platform

A modular full-stack platform for the ThinkItTechIt technology education and venture ecosystem. The project includes a React/Vite frontend, a FastAPI REST API, SQLite-backed local development storage, an authenticated content-management area and local media uploads.

> **Release:** 0.4.1 · **Status:** Development preview · **Production readiness:** Not yet approved

## Contents

- [Capabilities](#capabilities)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Run locally](#run-locally)
  - [Windows — PowerShell](#windows--powershell)
  - [Windows — Command Prompt](#windows--command-prompt-cmd)
  - [Bash — Git Bash, WSL, Linux or macOS](#bash--git-bash-wsl-linux-or-macos)
- [URLs and entry points](#urls-and-entry-points)
- [Environment configuration](#environment-configuration)
- [Deploy on Vercel without Docker](#deploy-on-vercel-without-docker)
- [Project structure](#project-structure)
- [Data and uploads](#data-and-uploads)
- [Security and deployment limitations](#security-and-deployment-limitations)
- [Version history](#version-history)

## Capabilities

- Multi-page public site with dedicated Home, Courses, BuildLab, Events, Opportunities, Community, About, Shop, Apply and Contact routes
- Shared navigation and footer, including a visible Admin link
- Studio SVG logo and brand-aligned navy/blue/cyan palette
- Persistent dark/light mode toggle across the public site and admin interface
- Public responsive landing page with course catalogue and managed-content sections
- FastAPI API for published course and content records
- Admin sign-in using password hashing and a signed, HttpOnly session cookie
- Admin dashboard at `/admin`
- Course create, edit, publish/unpublish and delete, including price and image fields
- Content management for events, BuildLab projects, opportunities, team profiles, campuses, success stories, partners and community groups
- Protected local image uploads (JPG, PNG and WebP; maximum 5 MB)
- Basic audit entries for sign-ins, content changes and uploads
- SQLite local development database and sample records

## Architecture

| Layer | Technology | Responsibility |
|---|---|---|
| Frontend | React, Vite, TypeScript-ready JavaScript | Public website and admin interface |
| Backend | FastAPI, Pydantic | REST API, validation, authentication and file handling |
| Persistence | SQLite, SQLAlchemy | Local development records |
| Media | Local uploads directory | Development image storage |

The Vite development server proxies `/api` and `/uploads` requests to FastAPI. This keeps the browser-facing frontend on one local origin during development.

## Requirements

- Python 3.11 or newer
- Node.js LTS and npm
- Git (optional, recommended)
- Windows PowerShell or Command Prompt, Git Bash, WSL, Linux shell or macOS Terminal

## Run locally

Run the backend and frontend in **two separate terminal windows**. The commands below assume the project directory is named `thinkit-platform`. Adjust the path if it differs.

### Windows — PowerShell

**Terminal 1 — FastAPI backend**

```powershell
cd .\thinkit-platform\backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:ADMIN_USERNAME = "your-admin-name"
$env:ADMIN_PASSWORD = "use-a-long-unique-local-password"
$env:APP_SECRET_KEY = (py -c "import secrets; print(secrets.token_urlsafe(48))")
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

If PowerShell blocks virtual-environment activation, either use the Command Prompt instructions below, or allow activation for the current PowerShell process only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Terminal 2 — React/Vite frontend**

```powershell
cd .\thinkit-platform\frontend
npm install
npm run dev
```

### Windows — Command Prompt (CMD)

**Terminal 1 — FastAPI backend**

```bat
cd thinkit-platform\backend
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
set ADMIN_USERNAME=your-admin-name
set ADMIN_PASSWORD=use-a-long-unique-local-password
for /f %i in ('py -c "import secrets; print(secrets.token_urlsafe(48))"') do set APP_SECRET_KEY=%i
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

In a saved `.bat` file, use `%%i` instead of `%i` in the `for` command. Alternatively, set `APP_SECRET_KEY` in Windows Environment Variables or use PowerShell for this step.

**Terminal 2 — React/Vite frontend**

```bat
cd thinkit-platform\frontend
npm install
npm run dev
```

### Bash — Git Bash, WSL, Linux or macOS

For Windows Git Bash, the virtual-environment activation path is `.venv/Scripts/activate`. For Linux, macOS and WSL, use `.venv/bin/activate`.

**Terminal 1 — FastAPI backend**

```bash
cd thinkit-platform/backend
python3 -m venv .venv
source .venv/bin/activate       # Linux, macOS, WSL
# source .venv/Scripts/activate # Windows Git Bash
python -m pip install -r requirements.txt
export ADMIN_USERNAME='your-admin-name'
export ADMIN_PASSWORD='use-a-long-unique-local-password'
export APP_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

If `python3` is not available on Windows Git Bash, use `python` instead.

**Terminal 2 — React/Vite frontend**

```bash
cd thinkit-platform/frontend
npm install
npm run dev
```

### First-run admin setup

The backend creates the first local administrator when it starts with `ADMIN_USERNAME` and `ADMIN_PASSWORD` set and there are no existing admin accounts in the SQLite database. Credentials must be configured in the backend terminal before starting FastAPI. They are not stored in the source code. Changing the environment variables after an account has been created does not change its password.

Use a unique, long local password. Do not commit real credentials, database files, uploads or applicant data to source control. The local development fallback for `APP_SECRET_KEY` is not suitable for deployment; set a unique secret as shown above.

## URLs and entry points

With both development servers running:

| Purpose | Address |
|---|---|
| Home | http://localhost:5173/ |
| Courses | http://localhost:5173/courses |
| BuildLab | http://localhost:5173/build-lab |
| Events | http://localhost:5173/events |
| Opportunities | http://localhost:5173/opportunities |
| Community | http://localhost:5173/community |
| About | http://localhost:5173/about |
| Shop | http://localhost:5173/shop |
| Apply information | http://localhost:5173/apply |
| Contact | http://localhost:5173/contact |
| Admin login / dashboard | http://localhost:5173/admin |
| FastAPI health check | http://127.0.0.1:8000/api/health |
| Interactive OpenAPI / Swagger UI | http://127.0.0.1:8000/docs |
| Alternative ReDoc API reference | http://127.0.0.1:8000/redoc |
| Published courses API | http://127.0.0.1:8000/api/courses |
| Published content API | `http://127.0.0.1:8000/api/content/{content_type}` |

Supported content types: `events`, `projects`, `opportunities`, `team`, `campuses`, `testimonials`, `partners`, `community` and `products`.

## Environment configuration

| Variable | Purpose | Local default / guidance |
|---|---|---|
| `ADMIN_USERNAME` | Username for initial local admin creation | Set before the first backend start |
| `ADMIN_PASSWORD` | Password for initial local admin creation | Set before the first backend start; do not commit |
| `APP_SECRET_KEY` | Signs the admin session cookie | Generate a new random value; required for deployment |
| `COOKIE_SECURE` | Marks the session cookie Secure | `false` for local HTTP; set `true` behind production HTTPS |
| `DATABASE_URL` | SQLAlchemy database connection | Defaults to local SQLite database |

For local use, the backend reads variables from the terminal environment. In production, configure secrets through the hosting provider’s secret-management settings, not a committed file.

## Deploy on Vercel without Docker

The repository is a monorepo with a Vite frontend and FastAPI backend. Deploy them as **two Vercel projects from the same Git repository**; this keeps the static frontend and Python API on Vercel without requiring Docker.

### 1. Create the backend project

- Import the repository into Vercel and set **Root Directory** to `backend`.
- Use the FastAPI/Python framework preset and Python 3.12. Vercel reads `requirements.txt` and the `app.main:app` entry point from `pyproject.toml`.
- Add these Production environment variables:

| Variable | Value |
|---|---|
| `APP_ENV` | `production` |
| `DATABASE_URL` | Managed PostgreSQL connection URL (`postgresql://` and `postgres://` URLs are normalized to the psycopg driver) |
| `APP_SECRET_KEY` | Unique random value with at least 32 characters |
| `COOKIE_SECURE` | `true` |
| `FRONTEND_ORIGINS` | Comma-separated exact browser origins allowed to call the API directly, with no trailing slash; optional when requests arrive through the frontend's `/api` proxy |
| `S3_BUCKET` | Bucket name for uploaded media |
| `S3_REGION` | Bucket region; defaults to `us-east-1` |
| `S3_ENDPOINT_URL` | S3-compatible endpoint; omit for AWS S3 |
| `S3_ACCESS_KEY_ID` | Storage access key |
| `S3_SECRET_ACCESS_KEY` | Storage secret key |
| `S3_PUBLIC_BASE_URL` | Public base URL for objects, without a trailing slash |

Use the storage provider’s public-read/CDN URL for `S3_PUBLIC_BASE_URL`; uploaded image URLs are returned directly to the browser. Do not put credentials in the repository or in frontend variables.

After the backend is deployed, run the bootstrap once from a trusted local terminal. Install `backend/requirements.txt`, set the same production variables you configured on the server (`APP_ENV`, `DATABASE_URL`, `APP_SECRET_KEY`, `S3_*`) plus `ADMIN_USERNAME` and `ADMIN_PASSWORD` in that terminal, then run `python -m app.bootstrap_admin` from the `backend` directory. This command creates the tables, the first administrator, and the demo course/content records the public pages expect. It is safe to re-run and never replaces an existing administrator. Production function startup does not create tables or add records.

### 2. Create the frontend project

- Import the same repository again as a second Vercel project and set **Root Directory** to `frontend`.
- Use the Vite preset, build command `npm run build`, and output directory `dist`.
- Leave `VITE_API_BASE_URL` unset. The rewrites in `frontend/vercel.json` forward `/api/*` to the backend origin (update the destination URL to match your backend deployment), so every browser request stays same-origin and the `SameSite=Strict` admin session cookie works. Set `VITE_API_BASE_URL` only if you later move both apps to custom domains on the same site, such as `www.example.com` and `api.example.com`; two different hosting domains (for example `*.vercel.app` and `*.onrender.com`) are separate browser sites, so a cross-origin setup would break the admin session.
- `FRONTEND_ORIGINS` on the backend is optional in this proxy setup; set it to the exact frontend origin (no trailing slash) only if you need to call the API directly from another origin.

The frontend includes an SPA fallback for direct navigation and refreshes on routes such as `/courses` and `/admin`. Local development keeps using Vite's existing API proxy when `VITE_API_BASE_URL` is unset.

### 3. Verify the deployment

- Open `https://<api-domain>/api/health`.
- Open the frontend on `/`, `/courses`, and `/admin`, including direct refreshes.
- Sign in, create or update content, and upload an image; verify that its returned media URL is publicly reachable.
- Check the Vercel function logs and database/storage provider logs if any check fails.

### Alternative: backend on a separate free host (Render)

The backend is stateless (PostgreSQL + S3), so it can run on any Python host instead of Vercel. [Render](https://render.com) offers a free web service with no credit card and no Docker:

- Create a Web Service from this repository with **Root Directory** `backend`, Python 3 runtime, and the **Free** instance type.
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Health check path: `/api/health`
- Configure the same Production environment variables as above (`APP_ENV`, `DATABASE_URL`, `APP_SECRET_KEY`, `COOKIE_SECURE`, `S3_*`; `FRONTEND_ORIGINS` is optional with the proxy).
- Point the rewrite destination in `frontend/vercel.json` at the Render URL (for example `https://thinkit-api.onrender.com/api/:path*`) and leave `VITE_API_BASE_URL` unset, then redeploy the frontend.
- Free instances sleep after 15 minutes without traffic; the first request then takes about a minute to wake them.

Vercel deployments are stateless: production requires managed PostgreSQL and S3-compatible object storage. The existing SQLite database and `backend/uploads/` are local-development storage only. This setup removes Docker as a requirement, but it does not by itself constitute a production security approval.

## Project structure

```text
thinkit-platform/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI application assembly and router registration
│   │   ├── config.py        # Settings and supported content types
│   │   ├── database.py      # SQLAlchemy engine, sessions and initialization
│   │   ├── models.py        # SQLAlchemy model classes
│   │   ├── schemas.py       # Pydantic request classes
│   │   ├── security.py      # Password and session-authentication classes
│   │   ├── services.py      # Bootstrap, audit, course and content service classes
│   │   └── routers/         # API route modules
│   ├── uploads/             # Local development media uploads
│   ├── requirements.txt
│   └── pyproject.toml       # Vercel FastAPI entry point and Python version
└── frontend/
    ├── src/
    │   ├── main.jsx         # Public site and route selection
    │   ├── Admin.jsx        # Admin content-management interface
    │   ├── style.css        # Public site styling
    │   └── admin.css        # Admin styling
    ├── vite.config.js       # Local API and uploads proxy
    ├── vercel.json          # /api proxy and SPA route fallback
    └── package.json
```

## Data and uploads

The local SQLite database is created at `backend/thinkit.db`; uploaded development images are stored in `backend/uploads/`. The application initializes tables and inserts sample data on startup when the relevant tables are empty. Back up the database and uploads together if you need to preserve local test content. Do not use this version to collect real applicant or payment data.

## Security and deployment limitations

This release is for local development and demonstrations. It is **not approved for public production use**. Before a public launch, the platform needs a production data and media-storage design, backups and restore testing, login rate limiting, password-change and recovery flows, stronger role management, security testing and deployment-specific origin/host configuration. Local SQLite and local uploaded files are not persistent shared storage on many serverless hosts.

The audit log is a basic local record, not a tamper-proof security log. The shop, payments, newsletter delivery, event registration and admissions workflows are not yet fully integrated production services.

## Version history

### 0.4.1 — Brand identity and theme modes

- Added the studio-provided SVG logo and used it as the site favicon
- Updated the palette to the studio’s navy, royal-blue and cyan branding
- Added a persistent dark/light mode toggle on public and admin pages
- Matched the type stack to Inter, Plus Jakarta Sans and JetBrains Mono

### 0.4.0 — Multi-page public site

- Replaced the single-page anchor layout with dedicated public routes
- Added shared navigation and footer with a visible admin entry point
- Added dedicated pages for courses, BuildLab, events, opportunities, community, about, shop, apply information and contact
- Added product catalogue content to the managed-content API
- Made published content types accessible from their matching public pages

### 0.3.1 — Modular backend structure

- Split the backend into configuration, database, models, schemas, security, services and route modules
- Moved domain operations into service classes
- Kept `main.py` as a small FastAPI application assembler
- Preserved existing API paths and the SQLite data model

### 0.3.0 — Multi-section content management

- Added protected CRUD APIs and admin editing for eight managed-content types
- Added public APIs and homepage cards for published managed content
- Added sample draft content and updated the API version

### 0.2.0 — Local admin and course management

- Added admin sign-in and protected course-management endpoints
- Added a dashboard for editing course details and publishing status
- Added local image upload and basic admin audit entries

### 0.1.0 — Foundation

- Set up the FastAPI backend and React/Vite frontend
- Connected the course list to the backend API
- Added local SQLite storage and sample course records
