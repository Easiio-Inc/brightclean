# BrightClean Website, Backend, and WordPress Package

BrightClean is a **local classroom demonstration** of a San Jose cleaning-service website. This repository contains the complete source for:

1. The updated static website and AI Demo Lab
2. The local chatbot, CRM, RAG, and administration backend
3. A classic WordPress theme version of the website
4. A WordPress admin plugin that opens the BrightClean backend console
5. A repeatable WordPress Playground environment
6. An SEO blog draft and optimized service images

> **Important:** The business, prices, reviews, availability, and customer data are fictional classroom examples. The included servers bind to localhost and are not production hosting software. Verify all claims and replace classroom defaults before any public deployment.

## Repository layout

```text
.
├── index.html                         Updated static website
├── assets/                            Website CSS, JavaScript, and images
├── admin/                             Backend-console browser interface
├── backend/                           Chatbot, CRM, RAG, and AI demo source
├── admin_server.py                    Authenticated backend-console server
├── public_server.py                   Static-site and public API servers
├── content/                           Review-ready SEO article and WebP images
├── data/                              Non-secret seed/configuration data
├── scripts/                           Seed, smoke-test, MCP, and packaging tools
├── tests/                             Automated test suite
└── wordpress-conversion/
    ├── brightclean-wp-theme/          WordPress theme source
    ├── brightclean-backend-console/   WordPress backend-console plugin source
    ├── blueprint.json                 WordPress Playground setup
    ├── start-local-wordpress.sh       Playground launcher
    └── dist/                          Generated installable ZIP files
```

## Prerequisites

### Static website and local backend

- Linux, macOS, or WSL
- Python 3.11 or newer
- `curl`

The default local demo has no required pip or npm packages. Optional document upload and pgvector features have additional dependencies described below.

### WordPress Playground

- Node.js 18 or newer
- npm/npx
- Network access the first time `@wp-playground/cli` is downloaded

### Traditional WordPress installation

- A staging WordPress site with PHP and administrator access
- The generated theme and plugin ZIP files
- A separately running, browser-reachable BrightClean backend console

## Quick start: complete local demo

```bash
git clone git@github.com:Easiio-Inc/BrightClean.git
cd BrightClean
./start-demo.sh
```

Open:

| Component | URL |
|---|---|
| Updated website | http://127.0.0.1:8188/ |
| AI Demo Lab | http://127.0.0.1:8188/#ai-demo |
| Chatbot health | http://127.0.0.1:8199/health |
| Backend console | http://127.0.0.1:8200/ |

Stop the services with:

```bash
./stop-demo.sh
```

Runtime databases, logs, API keys, uploaded documents, and environment files are ignored by Git. See [README-ADMIN.md](README-ADMIN.md) for login configuration, password hashing, data handling, API-key storage, and security boundaries.

## Component 1: static website only

The static site depends on the local public API for chatbot and AI Demo Lab operations. The recommended launcher starts both the site and its APIs:

```bash
./start-demo.sh
```

For development, edit `index.html` and files under `assets/`, then reload `http://127.0.0.1:8188/`. Do **not** run `python -m http.server` over the repository root because that can expose source and local data files.

## Component 2: backend console and APIs

`./start-demo.sh` launches three loopback-only processes:

- Website server on `8188`
- Public chatbot/demo API on `8199`
- Authenticated admin console on `8200`

To reset fictional classroom records:

```bash
./reset-demo.sh
```

To select a Python executable:

```bash
export BRIGHTCLEAN_PYTHON=/path/to/python3
./start-demo.sh
```

For anything beyond isolated classroom use, configure a custom admin password hash as documented in [README-ADMIN.md](README-ADMIN.md). Never commit passwords, hashes, API keys, `.env` files, or runtime databases.

### Optional OpenAI-compatible model

Start the demo, sign in to the backend console, and use **Chatbot Settings → AI Model**. The key is stored only in the ignored `data/secrets/` directory and is never written to tracked JSON or browser-visible configuration. Restart the demo after changing model settings.

### Optional pgvector RAG and document uploads

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-rag.txt
read -r -s -p 'Local PostgreSQL password: ' RAG_POSTGRES_PASSWORD
printf '\n'
export RAG_POSTGRES_PASSWORD
docker compose -f docker-compose.rag.yml up -d
```

Apply `backend/sql/001_pgvector_rag.sql`, then set `EASIIO_RAG_DATABASE_URL` in the process environment or ignored `data/runtime.env`. Full limits and import instructions are in [README-ADMIN.md](README-ADMIN.md).

## Component 3: local WordPress Playground

The Playground launcher mounts and activates both the BrightClean theme and backend-console plugin, then seeds editable demonstration pages.

First start the BrightClean backend:

```bash
./start-demo.sh
```

In a second terminal:

```bash
cd wordpress-conversion
./start-local-wordpress.sh
```

Open the WordPress URL printed by the launcher, normally:

- Site: `http://127.0.0.1:8091/`
- Dashboard: `http://127.0.0.1:8091/wp-admin/`
- Embedded console: **Dashboard → BrightClean**

Use a different port when needed:

```bash
BRIGHTCLEAN_WP_PORT=8092 \
BRIGHTCLEAN_ADMIN_FRAME_ANCESTOR=http://127.0.0.1:8092 \
./start-demo.sh

BRIGHTCLEAN_WP_PORT=8092 ./wordpress-conversion/start-local-wordpress.sh
```

The frame ancestor must be one exact HTTP(S) origin. Wildcards, paths, credentials, queries, and fragments are rejected. Keep WordPress and the console on the same `127.0.0.1` site so the console's `SameSite=Strict` login cookie works inside the iframe. You still sign in normally; embedding never bypasses backend authentication. Playground is disposable, so edits made only inside it may disappear after restart.

## Component 4: install the theme on staging WordPress

Build fresh installable packages:

```bash
python3 scripts/package_wordpress.py
```

This produces:

```text
wordpress-conversion/dist/brightclean-wp-theme.zip
wordpress-conversion/dist/brightclean-backend-console.zip
```

In the staging WordPress dashboard:

1. Go to **Appearance → Themes → Add New → Upload Theme**.
2. Upload `brightclean-wp-theme.zip`.
3. Preview the theme before activation.
4. Activate it only after the preview is approved.
5. Configure a static front page and navigation as appropriate for the destination site.

Keep the previous theme installed for rollback. Do not overwrite or activate this theme directly on a production site without staging review.

## Component 5: install the backend-console WordPress plugin

1. Confirm the BrightClean backend is running and reachable from the administrator's **browser**.
2. In WordPress, go to **Plugins → Add New → Upload Plugin**.
3. Upload `wordpress-conversion/dist/brightclean-backend-console.zip`.
4. Activate **BrightClean Backend Console**.
5. Open **Dashboard → BrightClean**.

The plugin defaults to:

```text
http://127.0.0.1:8200/
```

For another deployment, define a browser-reachable URL in `wp-config.php`:

```php
define( 'BRIGHTCLEAN_BACKEND_CONSOLE_URL', 'https://console.example.com/' );
```

The backend must independently allow framing from the exact WordPress origin. For the included local backend:

```bash
export BRIGHTCLEAN_ADMIN_FRAME_ANCESTOR='https://wordpress.example.com'
./start-demo.sh
```

Security notes:

- The menu requires the WordPress `manage_options` capability.
- The plugin does not copy backend credentials, CRM records, or API keys into WordPress.
- The iframe is sandboxed and has a new-tab fallback.
- The console URL is resolved by the administrator's browser, not by WordPress PHP.
- Do not expose the included classroom backend directly to the internet.

## SEO article assets

The review draft is stored at:

```text
content/move-out-cleaning-san-jose-blog.md
```

Optimized WebP images are under `content/images/`. The article has not been published automatically. Verify service scope, service area, pricing, availability, internal links, and claims before creating a WordPress draft.

## Build and verification

```bash
python3 scripts/package_wordpress.py
python3 -m unittest discover -s tests -v
node --check admin/app.js
node --check assets/js/main.js
node --check assets/js/easiio-chatbot-widget.js
node --check wordpress-conversion/brightclean-wp-theme/assets/js/main.js
node --check wordpress-conversion/brightclean-wp-theme/assets/js/easiio-chatbot-widget.js
python3 -m json.tool wordpress-conversion/blueprint.json >/dev/null
./start-demo.sh
python3 scripts/smoke_demo.py
./stop-demo.sh
```

The package script validates both ZIP archives after building them. Automated tests cover admin authentication and authorization, public-route boundaries, tenant-scoped CRM/RAG behavior, AI Demo Lab tools, theme structure, plugin capabilities, iframe controls, and Playground activation.

## Production boundary

This repository is designed for local teaching and staging demonstrations. A production deployment requires, at minimum:

- A production-grade application server and TLS reverse proxy
- Persistent managed data stores and backups
- Secret management outside the repository
- Explicit origin, host, session, and iframe policies
- Removal of classroom credentials and fictional data
- Verified business claims, privacy terms, and legal review
- Monitoring, patching, rate limits, and incident procedures

Do not treat the included Python classroom servers or WordPress Playground as production infrastructure.
