from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, Form
from app.core.auth import get_current_user
from app.core.store import DB, gen_id, now_iso
from app.services.mock_ai import extract_nutrition_from_image_stub
import os, shutil
from pathlib import Path

router = APIRouter()

# Store uploads under repository /backend/uploads for local dev
REPO_ROOT = Path(__file__).resolve().parents[2]
UPLOAD_DIR = str(REPO_ROOT / 'uploads')
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post('/{member_id}/meal-photos', status_code=201)
async def upload_meal_photo(member_id: str, file: UploadFile = File(...), timestamp: str = Form(None), user=Depends(get_current_user)):
    if member_id not in DB['members']:
        raise HTTPException(status_code=404, detail='Member not found')
    if DB['members'][member_id]['family_id'] != user['family_id']:
        raise HTTPException(status_code=403, detail='Member not in your family')
    image_id = gen_id('img')
    filename = os.path.join(UPLOAD_DIR, image_id + '_' + file.filename)
    with open(filename, 'wb') as f:
        shutil.copyfileobj(file.file, f)
    DB['images'][image_id] = {'id':image_id, 'path': filename, 'status':'uploaded', 'created_at': now_iso()}
    # Call mock AI synchronously for prototype
    extracted = extract_nutrition_from_image_stub(filename)
    # create meal log
    meal_id = gen_id('meal')
    meal = {
        'id': meal_id,
        'program_id': None,
        'member_id': member_id,
        'family_id': user['family_id'],
        'timestamp': timestamp or now_iso(),
        'image_id': image_id,
        'calories': extracted['calories'],
        'protein': extracted['protein'],
        'meal_type': extracted['meal_type'],
        'raw_extraction': extracted,
        'created_at': now_iso()
    }
    DB['meal_logs'][meal_id] = meal
    # basic adherence update: compute daily protein adherence and store
    date = meal['timestamp'][:10]
    # naive: assume protein target 60g (for prototype)
    target = 60.0
    total_protein = sum([m['protein'] for m in DB['meal_logs'].values() if m['member_id']==member_id and m['timestamp'][:10]==date])
    adherence = min(1.0, total_protein / target)
    DB['adherence'][(member_id, date)] = {'member_id': member_id, 'date': date, 'nutrition_adherence': round(adherence,2)}
    return {'image_id': image_id, 'meal_log': meal, 'adherence': DB['adherence'][(member_id,date)]}

@router.get('/{member_id}/meal-photos/{image_id}')
def get_image_status(member_id: str, image_id: str, user=Depends(get_current_user)):
    img = DB['images'].get(image_id)
    if not img:
        raise HTTPException(status_code=404, detail='Image not found')
    return img
