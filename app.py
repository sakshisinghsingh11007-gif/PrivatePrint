
from flask import Flask, render_template, request, jsonify
import time, threading

app = Flask(__name__)

# Temporary storage in RAM (no hard drive saving!)
jobs = {}
token_counter = 101

def auto_cleanup():
    while True:
        now = time.time()
        expired = [t for t, j in jobs.items() if j['status'] == 'pending' and (now - j['time'] > 600)]
        for t in expired:
            del jobs[t]
        time.sleep(10)

threading.Thread(target=auto_cleanup, daemon=True).start()

@app.route('/')
def user_page():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    global token_counter
    file = request.files.get('file')
    copies = int(request.form.get('copies', 1))
    color = request.form.get('color', 'bw')
    
    if not file:
        return jsonify({'error': 'No file'}), 400
    
    file_bytes = file.read()
    price = copies * (10 if color == 'color' else 2)
    
    token = str(token_counter)
    token_counter += 1
    
    jobs[token] = {
        'token': token,
        'copies': copies,
        'color': 'Colour' if color == 'color' else 'B&W',
        'price': price,
        'status': 'pending',
        'time': time.time(),
        'data': file_bytes
    }
    return jsonify({'token': token, 'price': price})

@app.route('/status/<token>')
def check_status(token):
    job = jobs.get(token)
    if not job:
        return jsonify({'status': 'deleted'})
    return jsonify({'status': job['status']})

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/jobs')
def get_jobs():
    safe_list = [
        {'token': j['token'], 'copies': j['copies'], 'color': j['color'], 'price': j['price'], 'status': j['status']}
        for j in jobs.values() if j['status'] == 'pending'
    ]
    return jsonify(safe_list)

@app.route('/api/print/<token>', methods=['POST'])
def print_job(token):
    if token in jobs:
        print(f"[SIMULATED PRINTER] Printing Token #{token}...")
        jobs[token]['data'] = None
        jobs[token]['status'] = 'deleted'
        del jobs[token]
        return jsonify({'success': True})
    return jsonify({'success': False}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)