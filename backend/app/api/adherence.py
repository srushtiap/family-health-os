from fastapi import APIRouter, Depends, HTTPException
from app.core.auth import get_current_user
from app.core.store import DB
router = APIRouter()

@router.get('/{program_id}/adherence/7day')
def get_7day_adherence(program_id: str, user=Depends(get_current_user)):
    # prototype: compute simple aggregation for the member tied to program
    program = DB['programs'].get(program_id)
    if not program or program['family_id'] != user['family_id']:
        raise HTTPException(status_code=404, detail='Program not found')
    member_id = program['member_id']
    # collect last 7 days from stored adherence (naive)
    import datetime
    today = datetime.date.today()
    window = []
    for i in range(7):
        d = (today - datetime.timedelta(days=i)).isoformat()
        v = DB['adherence'].get((member_id,d))
        if v:
            window.append(v['nutrition_adherence'])
        else:
            window.append(0.0)
    overall = round(sum(window)/len(window),2)
    return {'program_id': program_id, 'member_id': member_id, '7day_overall': overall, 'daily': window}
