from flask import Flask, render_template, jsonify, request
import os
import threading

app = Flask(__name__)

thread_local = threading.local()

def get_manager():
    if not hasattr(thread_local, 'manager'):
        from systemctl_manager import SystemctlManager
        thread_local.manager = SystemctlManager()
    return thread_local.manager

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/services', methods=['GET'])
def get_services():
    try:
        mgr = get_manager()
        services = mgr.get_all_services()
        return jsonify({
            'success': True,
            'services': services
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>', methods=['GET'])
def get_service_details(service_name):
    try:
        mgr = get_manager()
        details = mgr.get_service_details(service_name)
        return jsonify({
            'success': True,
            'details': details
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/logs', methods=['GET'])
def get_service_logs(service_name):
    lines = request.args.get('lines', 20, type=int)
    try:
        mgr = get_manager()
        result = mgr.get_service_logs(service_name, lines)
        return jsonify({
            'success': True,
            'logs': result['output']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/full_logs', methods=['GET'])
def get_full_service_logs(service_name):
    try:
        mgr = get_manager()
        result = mgr.get_full_service_logs(service_name)
        return jsonify({
            'success': True,
            'logs': result['output']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/start', methods=['POST'])
def start_service(service_name):
    try:
        mgr = get_manager()
        result = mgr.start_service(service_name)
        return jsonify({
            'success': result['exit_code'] == 0,
            'output': result['output'],
            'error': result['error']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/stop', methods=['POST'])
def stop_service(service_name):
    try:
        mgr = get_manager()
        result = mgr.stop_service(service_name)
        return jsonify({
            'success': result['exit_code'] == 0,
            'output': result['output'],
            'error': result['error']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/restart', methods=['POST'])
def restart_service(service_name):
    try:
        mgr = get_manager()
        result = mgr.restart_service(service_name)
        return jsonify({
            'success': result['exit_code'] == 0,
            'output': result['output'],
            'error': result['error']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/disable', methods=['POST'])
def disable_service(service_name):
    try:
        mgr = get_manager()
        result = mgr.disable_service(service_name)
        return jsonify({
            'success': result['exit_code'] == 0,
            'output': result['output'],
            'error': result['error']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/services/<service_name>/enable', methods=['POST'])
def enable_service(service_name):
    try:
        mgr = get_manager()
        result = mgr.enable_service(service_name)
        return jsonify({
            'success': result['exit_code'] == 0,
            'output': result['output'],
            'error': result['error']
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    from dotenv import load_dotenv
    load_dotenv()
    
    print("=" * 60)
    print("Systemctl Service Manager GUI")
    print("=" * 60)
    print(f"\nServer running at: http://127.0.0.1:5002")
    print(f"                  http://0.0.0.0:5002")
    print(f"\nConnecting to: {os.getenv('host')}")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5002, debug=False, threaded=True, processes=1)
