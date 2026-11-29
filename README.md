# Robotics Lab (Maadi) — Decoupled Web Platform

A modern, decoupled web platform built for **Robotics Lab (Maadi, Cairo)** focused on two core pillars:
1. **Youth Robotics, Coding & STEM Engineering (Ages 6–18)**
2. **Custom Hardware Development & Rapid Prototyping (PCB Design, 3D Printing, Embedded Systems & CAD)**

## Architecture Overview

- **Backend (`/backend`)**: Wagtail CMS + Django REST API v2 pre-configured for **Render** (`gunicorn`, `psycopg2-binary`, `dj-database-url`, `whitenoise`, `django-cors-headers`, and `django-storages` + `boto3` for AWS S3 media).
- **Frontend (`/frontend`)**: Astro SSR (`output: 'server'`) pre-configured with `@astrojs/vercel/serverless`, `@astrojs/tailwind`, and `@astrojs/sitemap` for **Vercel**.
- **Zero-Cache Real-Time Synchronization**:
  - Wagtail API v2 endpoints (`/api/v2/pages/`, `/api/v2/testimonials/`) enforce `Cache-Control: no-cache, no-store, must-revalidate` via `NoCacheAPIMiddleware` and `ZeroCacheMixin` (which also whitelists `?t=...` cache-busting query parameters).
  - Astro’s central API client (`frontend/src/lib/api.js`) appends `?t=${Date.now()}` and passes `{ cache: 'no-store' }` on every request.

---

## Deploying Backend (Wagtail CMS) on Render

1. Push this repository to GitHub/GitLab.
2. In Render, create a new **Blueprint** (using `render.yaml`) or a **Web Service** pointing to `rootDir: backend`:
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn robotics_lab.wsgi:application --bind 0.0.0.0:$PORT --workers 3 --timeout 120`
3. Configure Environment Variables on Render:
   - `DJANGO_SETTINGS_MODULE=robotics_lab.settings.production`
   - `SECRET_KEY=<your-secure-secret-key>`
   - `DATABASE_URL=<render-postgres-connection-string>`
   - `ALLOWED_HOSTS=.onrender.com,localhost,127.0.0.1`
   - `CORS_ALLOWED_ORIGINS=https://your-vercel-domain.vercel.app`
   - Optional AWS S3 Media Storage: `USE_S3_MEDIA=True`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_STORAGE_BUCKET_NAME`, `AWS_S3_REGION_NAME`.

---

## Deploying Frontend (Astro SSR) on Vercel

1. Import the repository in Vercel and set **Root Directory** to `frontend`.
2. Framework Preset: **Astro** (`npm run build`).
3. Set Environment Variables in Vercel:
   - `PUBLIC_API_URL=https://<your-render-service>.onrender.com`
   - `PUBLIC_SITE_URL=https://<your-vercel-project>.vercel.app`
   - `PUBLIC_WHATSAPP_NUMBER=201000000000`
