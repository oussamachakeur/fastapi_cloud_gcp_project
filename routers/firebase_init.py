import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase App
def init_firebase_app():
    if not firebase_admin._apps:  # Prevent re-initialization
        cred = credentials.Certificate("firebase-key.json")
        firebase_admin.initialize_app(cred)
    return firestore.client()

# Create Firestore client when module is imported
db = init_firebase_app()
