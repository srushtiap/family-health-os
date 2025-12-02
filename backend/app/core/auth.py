from fastapi import Header, HTTPException, Request
def get_current_user(authorization: str = Header(None)):
    # Prototype stub: accept any token and return a fake user/family
    if not authorization:
        raise HTTPException(status_code=401, detail='Missing Authorization header')
    # token format: Bearer <userid>:<familyid>
    parts = authorization.split()
    if len(parts) != 2:
        raise HTTPException(status_code=401, detail='Invalid auth token format')
    token = parts[1]
    if ':' in token:
        user_id, family_id = token.split(':', 1)
    else:
        user_id = 'user-1'
        family_id = 'family-1'
    return {'user_id': user_id, 'family_id': family_id}
