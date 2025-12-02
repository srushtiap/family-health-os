from fastapi import APIRouter, Depends, HTTPException, Body
from app.core.auth import get_current_user
from app.core.store import DB, gen_id, now_iso
from datetime import datetime, timedelta

router = APIRouter()

member_programs_router = APIRouter()

@member_programs_router.post('/{member_id}/programs', status_code=201)
def create_program(member_id: str, payload: dict = Body(...), user=Depends(get_current_user)):
    # Basic validation and creation
    if member_id not in DB['members']:
        raise HTTPException(status_code=404, detail='Member not found')
    program_id = gen_id('prog')
    start_date = payload.get('start_date')
    if not start_date:
        start_date = datetime.utcnow().date().isoformat()
    end_date = (datetime.fromisoformat(start_date) + timedelta(days=90)).date().isoformat()
    program = {
        'id': program_id,
        'member_id': member_id,
        'family_id': user['family_id'],
        'title': payload.get('title','90-day program'),
        'description': payload.get('description',''),
        'start_date': start_date,
        'end_date': end_date,
        'components': payload.get('components',[]),
        'status': 'active',
        'created_at': now_iso()
    }
    DB['programs'][program_id] = program
    return program

@router.get('/{program_id}')
def get_program(program_id: str, user=Depends(get_current_user)):
    program = DB['programs'].get(program_id)
    if not program or program['family_id'] != user['family_id']:
        raise HTTPException(status_code=404, detail='Program not found')
    return program
