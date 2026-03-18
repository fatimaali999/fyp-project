from pymongo import MongoClient

db = MongoClient('mongodb://localhost:27017')['snipx']

correct_permissions = {
    'manage_admins': True,
    'manage_users': True,
    'manage_videos': True,
    'view_analytics': True,
    'system_settings': True,
    'support_chat': True,
    'delete_users': True,
    'delete_videos': True
}

result = db.admins.update_one(
    {'email': 'admin@snipx.com'},
    {'$set': {'permissions': correct_permissions, 'role': 'super_admin'}}
)
print(f"matched: {result.matched_count}, modified: {result.modified_count}")

# Verify
admin = db.admins.find_one({'email': 'admin@snipx.com'}, {'permissions': 1, 'role': 1})
print("New permissions:", admin.get('permissions'))
print("Role:", admin.get('role'))
