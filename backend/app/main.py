from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import members, programs, meal_photos, adherence
from app.core.store import DB
from pathlib import Path
import json
app = FastAPI(title='Family Health OS - Prototype')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(members.router, prefix='/api/members', tags=['members'])
# Member-scoped programs (create/list) mounted under /api/members
app.include_router(programs.member_programs_router, prefix='/api/members', tags=['programs'])
# Program by id mounted under /api/programs
app.include_router(programs.router, prefix='/api/programs', tags=['programs'])
app.include_router(meal_photos.router, prefix='/api/members', tags=['meal_photos'])
app.include_router(adherence.router, prefix='/api/programs', tags=['adherence'])

@app.get('/health')
def health():
    return {'status':'ok'}

@app.on_event('startup')
def load_seed_data():
    # Load seed_data.json once on cold start if stores are empty
    if any(DB[k] for k in ['users','families','members','programs']):
        return
    try:
        repo_root = Path(__file__).resolve().parents[2]
        seed_path = repo_root / 'seed_data.json'
        if seed_path.exists():
            with seed_path.open('r') as f:
                data = json.load(f)
            for key in ['users', 'families', 'members', 'programs']:
                items = data.get(key, [])
                for item in items:
                    DB[key][item['id']] = item
    except Exception:
        # Best-effort seed load; ignore failures in prototype
        pass
