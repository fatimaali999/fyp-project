from pymongo import MongoClient
from bson import ObjectId
import os

db = MongoClient('mongodb://localhost:27017')['snipx']
v = db.videos.find_one({'_id': ObjectId('69b2c9895abd165a94e6dfd1')})
print('status:', v.get('status'))
print('outputs:', v.get('outputs'))
sub = v.get('outputs', {}).get('subtitles')
if sub:
    jp = sub.get('json')
    print('JSON path:', jp)
    print('File exists:', os.path.exists(jp) if jp else False)
    if jp and os.path.exists(jp):
        import json
        data = json.load(open(jp, encoding='utf-8'))
        segs = data.get('segments', [])
        print(f'Segments: {len(segs)}')
        for s in segs[:3]:
            print(f'  [{s["start"]:.1f}s] {s["text"][:80]}')
