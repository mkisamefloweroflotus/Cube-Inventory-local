import json
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
DATA_FILE = 'cube_data.json'

def load_data():
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        # Start with 35 empty lists
        return {str(i): [] for i in range(1, 36)}

cubes_data = load_data()

@app.route('/')
def index():
    return render_template('index.html', cubes=cubes_data)

@app.route('/update', methods=['POST'])
def update_cube():
    data = request.json
    cubes_data[str(data['id'])] = data['items']
    save_data()
    return jsonify({"status": "success"})

@app.route('/manage_cubes', methods=['POST'])
def manage_cubes():
    global cubes_data
    action = request.json['action']
    current_count = len(cubes_data)
    
    if action == 'add':
        cubes_data[str(current_count + 1)] = []
    elif action == 'remove' and current_count > 0:
        cubes_data.pop(str(current_count))
        
    save_data()
    return jsonify({"status": "success"})

def save_data():
    with open(DATA_FILE, 'w') as f:
        json.dump(cubes_data, f)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
