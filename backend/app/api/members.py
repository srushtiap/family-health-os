from fastapi import APIRouter, Depends, HTTPException, Body
from app.core.auth import get_current_user
from app.core.store import DB, gen_id, now_iso

router = APIRouter()

@router.post('/', status_code=201)
def create_member(payload: dict = Body(...), user=Depends(get_current_user)):
    data = payload or {}
    member_id = gen_id('member')
    member = {
        'id': member_id,
        'family_id': user['family_id'],
        'display_name': data.get('display_name','Unknown'),
        'date_of_birth': data.get('date_of_birth'),
        'created_at': now_iso()
    }
    DB['members'][member_id] = member
    return member

@router.get('/')
def list_members(user=Depends(get_current_user)):
    family_id = user['family_id']
    members = [m for m in DB['members'].values() if m['family_id'] == family_id]
    return members

@router.get('/{member_id}')
def get_member(member_id: str, user=Depends(get_current_user)):
    member = DB['members'].get(member_id)
    if not member or member['family_id'] != user['family_id']:
        raise HTTPException(status_code=404, detail='Member not found')
    return member
