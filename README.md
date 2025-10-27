# Odoo 18 + Academy Student

Production-ready quickstart to run Odoo 18 with the **academy_student** addon in Docker.

## Overview

- Stack: Odoo 18.0, PostgreSQL 16
- Targets: local development and reproducible CI environments
- Compose services: `odoo18_web`, `odoo18_db`

## Requirements

- Docker 24+ and Docker Compose v2
- Ports 8069 and 8072 available

## Project Layout

```
project-root/
├─ addons/
│  └─ academy_student/
├─ config/
│  └─ odoo.conf
└─ docker-compose.yml
```

## Configuration

`config/odoo.conf` example:

```ini
[options]
admin_passwd = admin
db_host = db
db_port = 5432
db_user = odoo18
db_password = odoo18
addons_path = /usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
http_port = 8069
longpolling_port = 8072
log_level = info
```

## Quick Start

```bash
docker compose up -d
open http://localhost:8069
```

Create a database named `odoo18_dev` with master password `admin`.

## Install the Addon

UI path:

1. Apps
2. Update Apps List
3. Clear Apps filter
4. Search `academy_student`
5. Install

CLI:

```bash
MODULE=academy_student
docker compose exec odoo18_web bash -lc "odoo -c /etc/odoo/odoo.conf -d odoo18_dev -i $MODULE --stop-after-init" && docker compose restart odoo18_web
```

## Development Workflow

Upgrade after code changes:

```bash
MODULE=academy_student
docker compose exec odoo18_web bash -lc "odoo -c /etc/odoo/odoo.conf -d odoo18_dev -u $MODULE --stop-after-init" && docker compose restart odoo18_web
```

Addon must contain `__manifest__.py`. Odoo 18 list views use `<list>`.

## Useful Commands

```bash
docker compose up -d             # start
docker compose stop              # stop
docker compose down              # remove containers
docker compose logs -f odoo18_db # database logs
docker compose logs -f odoo18_web# web logs
docker compose restart odoo18_web
```

## Docker Compose Reference

Pin images and add a DB healthcheck.

```yaml
version: "3.9"
services:
  odoo18_db:
    image: postgres:16
    container_name: odoo18_db
    environment:
      POSTGRES_USER: odoo18
      POSTGRES_PASSWORD: odoo18
      POSTGRES_DB: odoo18_dev
      TZ: Asia/Jakarta
    volumes:
      - db_data:/var/lib/postgresql/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo18 -d odoo18_dev"]
      interval: 10s
      timeout: 5s
      retries: 5

  odoo18_web:
    image: odoo:18.0
    container_name: odoo18_web
    depends_on:
      odoo18_db:
        condition: service_healthy
    ports:
      - "8069:8069"
      - "8072:8072"
    environment:
      TZ: Asia/Jakarta
    volumes:
      - odoo_data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
    command: ["odoo", "-c", "/etc/odoo/odoo.conf"]
    restart: unless-stopped

volumes:
  db_data:
  odoo_data:
```

## Troubleshooting

- Password auth failed. Align `db_user` and `db_password` in `odoo.conf` with Postgres env. Remove `db_data` to reset if needed.
- Addon not visible. Update Apps List, clear filter, verify `addons/academy_student/__manifest__.py`.
- Web restart loop. Check `addons_path` and file permissions. On Windows WSL ensure mounts are readable.
- Port conflict. Stop the conflicting process or change the host port mapping.

## Security Notes

- Change `admin_passwd` and database credentials for non-local use.
- Do not expose Postgres to the public network.
- Consider a dedicated network and secrets manager in production.

## URLs

- Odoo `http://localhost:8069`
- Postgres `localhost:5432`
- Default login `admin@example.com` with password `admin`
