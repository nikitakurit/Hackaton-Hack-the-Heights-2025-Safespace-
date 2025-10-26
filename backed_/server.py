# server.py (add below your /auth/verify)
from fastapi import Request #Lets you read headers/body
from datetime import datetime #timestamps your Firestone dodcument

def verify_optional_token(request: Request):
    # Expect token in Authorization header: "Bearer <ID_TOKEN>"
    authz = request.headers.get("Authorization", "")
    parts = authz.split()
    if len(parts) == 2 and parts[0].lower() == "bearer":
        try:
            return auth.verify_id_token(parts[1])
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid token")
    return None

@app.post("/transcripts") #Reads JSON body
async def save_transcript(request: Request):
    payload = await request.json()
    text = payload.get("text", "")
    if not text.strip():
        raise HTTPException(status_code=400, detail="Missing text")

    user = verify_optional_token(request) #Auto check
    if user:
        uid = user["uid"]
        ref = db.collection("users").document(uid).collection("transcripts").document()
        ref.set({"text": text, "ts": datetime.utcnow().isoformat()})
        return {"ok": True, "saved": "cloud", "id": ref.id}
    else:
        # Guest path — backend does not persist; client should save locally
        return {"ok": True, "saved": "local"}

# if the request has a valid Firebase ID token, save the transcript to Firestore under the user's collection.

# If there's no token (guest) -> returns saved: "local" so the client knows to save locally instead. 