from flask import Flask, request, jsonify
from flask_cors import CORS
import paramiko

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests

SSH_HOST = "10.86.93.199"
SSH_PORT = 22
SSH_USER = "root"
SSH_PASS = "redhat"

@app.route('/')
def home():
    return "Welcome to the SSH Command API!"

@app.route('/ssh/command', methods=['POST'])
def ssh_command():
    data = request.json
    command = data.get('command')
    if not command:
        return jsonify({'success': False, 'output': 'No command provided'}), 400

    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(SSH_HOST, port=SSH_PORT, username=SSH_USER, password=SSH_PASS, timeout=10)
        stdin, stdout, stderr = ssh.exec_command(command)
        output = stdout.read().decode() + stderr.read().decode()
        ssh.close()
        return jsonify({'success': True, 'output': output})
    except Exception as e:
        return jsonify({'success': False, 'output': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

const SSH_API_URL = 'http://localhost:5000/ssh/command';