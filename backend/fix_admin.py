import bcrypt
from pymongo import MongoClient
from datetime import datetime

db = MongoClient('mongodb://localhost:27017')['snipx']

# Check if admin@snipx.com is in users collection (causes login block)
user = db.users.find_one({'email': 'admin@snipx.com'})
print(f"admin@snipx.com in users collection: {user is not None}")
if user:
    print(f"  -> This BLOCKS admin login! User _id: {user['_id']}")

# Check admins collection
admin = db.admins.find_one({'email': 'admin@snipx.com'})
print(f"admin@snipx.com in admins collection: {admin is not None}")
if admin:
    print(f"  -> Admin is_active: {admin.get('is_active', True)}")
    # Test password - handle both str and bytes stored in DB
    raw = admin.get('password_hash', '')
    pw_hash = raw if isinstance(raw, bytes) else raw.encode('utf-8')
    try:
        match = bcrypt.checkpw(b'admin123', pw_hash)
        print(f"  -> Password 'admin123' matches: {match}")
    except Exception as e:
        print(f"  -> Password check error: {e}")
        match = False

# If admin doesn't exist, create one
if not admin:
    print("\nCreating admin account...")
    password_hash = bcrypt.hashpw(b'admin123', bcrypt.gensalt())
    result = db.admins.insert_one({
        'email': 'admin@snipx.com',
        'password_hash': password_hash.decode('utf-8'),
        'name': 'Super Admin',
        'role': 'super_admin',
        'is_active': True,
        'created_at': datetime.utcnow(),
        'permissions': ['manage_users', 'manage_videos', 'view_analytics', 'manage_admins', 'manage_settings']
    })
    print(f"Admin created with id: {result.inserted_id}")
elif not match:
    print("\nResetting admin password to 'admin123'...")
    password_hash = bcrypt.hashpw(b'admin123', bcrypt.gensalt())
    db.admins.update_one(
        {'email': 'admin@snipx.com'},
        {'$set': {'password_hash': password_hash.decode('utf-8'), 'is_active': True}}
    )
    print("Password reset done.")
else:
    print("\nAdmin account is OK.")
