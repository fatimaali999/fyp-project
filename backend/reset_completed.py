from pymongo import MongoClient
from bson import ObjectId

db = MongoClient('mongodb://localhost:27017')['snipx']
result = db.videos.update_many(
    {'status': 'completed'},
    {'$set': {'status': 'uploaded', 'processing_progress': 0, 'outputs': {'processed_video': None, 'thumbnail': None, 'subtitles': None, 'summary': None}}}
)
print(f'Reset {result.modified_count} completed video(s) back to uploaded')
