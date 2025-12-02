import uuid, datetime
from typing import Dict, Any, List
# Very small in-memory store for prototype (replace with DB in prod)
DB = {
    'users': {},
    'families': {},
    'members': {},
    'programs': {},
    'meal_logs': {},
    'images': {},
    'adherence': {}
}

def gen_id(prefix='id'):
    return prefix + '-' + uuid.uuid4().hex[:8]

def now_iso():
    return datetime.datetime.utcnow().isoformat() + 'Z'
