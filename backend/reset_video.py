from pymongo import MongoClient
from bson import ObjectId

db = MongoClient('mongodb://localhost:27017')['snipx']
result = db.videos.update_one(
    {'_id': ObjectId('69b2c9895abd165a94e6dfd1')},
    {'$set': {'status': 'uploaded', 'outputs': {'processed_video': None, 'thumbnail': None, 'subtitles': None, 'summary': None}}}
)
print('Modified:', result.modified_count)
v = db.videos.find_one({'_id': ObjectId('69b2c9895abd165a94e6dfd1')})
print('Status now:', v.get('status'))
print('Outputs:', v.get('outputs'))
