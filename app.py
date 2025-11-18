from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory store for users: {id: {id, name, email}}
users = {}
_next_id = 1


def _get_next_id():
    global _next_id
    nid = _next_id
    _next_id += 1
    return nid


@app.route('/users', methods=['GET'])
def list_users():
    """Return list of all users."""
    return jsonify(list(users.values())), 200


@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user), 200


@app.route('/users', methods=['POST'])
def create_user():
    """Create a new user. JSON body: {"name": "...", "email": "..."}"""
    if not request.is_json:
        return jsonify({'error': 'Request body must be JSON'}), 400
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    if not name or not email:
        return jsonify({'error': 'Missing "name" or "email" field'}), 400

    uid = _get_next_id()
    user = {'id': uid, 'name': name, 'email': email}
    users[uid] = user
    return jsonify(user), 201


@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update existing user. JSON body may include "name" and/or "email"."""
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    if not request.is_json:
        return jsonify({'error': 'Request body must be JSON'}), 400
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')

    user = users[user_id]
    if name:
        user['name'] = name
    if email:
        user['email'] = email
    users[user_id] = user
    return jsonify(user), 200


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404
    del users[user_id]
    return '', 204


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
