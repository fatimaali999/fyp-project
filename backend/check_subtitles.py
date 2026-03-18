from pymongo import MongoClient
import os, json

db = MongoClient('mongodb://localhost:27017')['snipx']
videos = list(db.videos.find({}, {'filename':1,'status':1,'outputs':1,'_id':1,'created_at':1}).sort('created_at', -1).limit(5))
print(f"Found {len(videos)} videos")
for v in videos:
    outs = v.get('outputs', {}) or {}
    subs = outs.get('subtitles', {}) or {}
    vid_id = str(v['_id'])
    print(f"\nID: {vid_id}")
    print(f"  filename: {v.get('filename', 'N/A')}")
    print(f"  status: {v.get('status', 'N/A')}")
    print(f"  subtitles in DB: {subs}")
    if subs:
        json_path = subs.get('json')
        if json_path:
            print(f"  JSON file exists: {os.path.exists(json_path)}")
            if os.path.exists(json_path):
                with open(json_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                segs = data.get('segments', [])
                source = data.get('source', 'unknown')
                print(f"  Source: {source}")
                print(f"  Segments: {len(segs)}")
                if segs:
                    print(f"  First seg: {segs[0].get('text', '')[:80]}")
                    print(f"  Last seg: {segs[-1].get('text', '')[:80]}")
