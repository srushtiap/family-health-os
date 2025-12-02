    # Family Health OS - Prototype Submission

This repository contains a minimal prototype backend (FastAPI) and a skeleton Expo React Native app.

## Structure
['backend', 'seed_data.json', 'mobile']

### Backend
- Run using uvicorn: `uvicorn app.main:app --reload --port 8000`
- The server uses an in-memory store (not a DB) for prototype convenience. Uploads are saved to `backend/uploads`.
- Use header `Authorization: Bearer user-1:family-1` to authenticate in prototype.

### Mobile
- Expo app in `/mobile` with camera capture skeleton.

### Seed data
- `seed_data.json` contains example user/family/members/programs.

## What to replace for production
- Replace in-memory store with Postgres / Cloud SQL
- Replace local uploads with GCS signed URLs
- Replace mock AI with a real model or API
- Add proper auth (Identity Platform) and RBAC

---
