    # Backend (FastAPI) - Prototype

This is a minimal prototype server for the Family Health OS.

## Run locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Notes
- This prototype uses an in-memory store (`app/core/store.py`) for simplicity.
- Image uploads are saved under `backend/uploads`.
- Authentication is a simple header stub: set `Authorization: Bearer user-1:family-1` when calling endpoints.

Endpoints:
- `POST /api/members` -> create member (body: {display_name, date_of_birth})
- `GET /api/members/` -> list members
- `POST /api/members/{member_id}/meal-photos` -> upload multipart file (field `file`)
- `POST /api/members/{member_id}/programs` -> create program (JSON)
- `GET /api/programs/{program_id}/adherence/7day` -> sample adherence
