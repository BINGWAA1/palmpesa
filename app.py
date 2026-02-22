"""
PalmPesa STK Push Test Application
Deploy this to different hosting platforms to test API connectivity
"""
from flask import Flask, render_template, request, jsonify
import requests
import json
import socket
from datetime import datetime
import urllib3
import logging
from logging.handlers import RotatingFileHandler
import os

# Disable SSL warnings (only for development/testing)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# Configure logging
if not os.path.exists('logs'):
    os.makedirs('logs')

# Create logger
logger = logging.getLogger('palmpesa')
logger.setLevel(logging.DEBUG)

# File handler with rotation
file_handler = RotatingFileHandler('logs/palmpesa.log', maxBytes=10485760, backupCount=10)
file_handler.setLevel(logging.DEBUG)
file_formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
file_handler.setFormatter(file_formatter)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console_handler.setFormatter(console_formatter)

# Add handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# PalmPesa Configuration
PALMPESA_CONFIG = {
    'api_url': 'https://palmpesa.drmlelwa.co.tz/api',
    'api_token': 'Ub8QUNfDYIktARM4sqKcoF56i62WWQS45RR4EdBCiAXFeWpONhq0Ri9LnGhK',
    'user_id': '112'
}

def get_server_info():
    """Get server IP and hostname"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        
        # Try to get public IP
        try:
            public_ip = requests.get('https://api.ipify.org', timeout=5).text
        except:
            public_ip = 'Unable to fetch'
        
        return {
            'hostname': hostname,
            'local_ip': local_ip,
            'public_ip': public_ip
        }
    except Exception as e:
        return {
            'hostname': 'Unknown',
            'local_ip': 'Unknown',
            'public_ip': str(e)
        }

@app.route('/')
def index():
    """Main test page"""
    server_info = get_server_info()
    return render_template('index.html', server_info=server_info)

@app.route('/test-stk-push', methods=['POST'])
def test_stk_push():
    """Test STK Push payment"""
    try:
        data = request.get_json()
        phone = data.get('phone', '255712345678')
        amount = int(data.get('amount', 200))
        
        logger.info("="*80)
        logger.info("STK PUSH REQUEST INITIATED")
        logger.info(f"Phone: {phone}, Amount: {amount}")
        
        # Normalize phone number
        phone = phone.replace('+', '').replace(' ', '')
        if phone.startswith('0'):
            phone = '255' + phone[1:]
        elif not phone.startswith('255'):
            phone = '255' + phone
        
        logger.info(f"Normalized Phone: {phone}")
        
        # Generate reference
        reference = f"TEST{datetime.now().strftime('%Y%m%d%H%M%S')}"
        logger.info(f"Transaction Reference: {reference}")
        
        # Prepare request
        endpoint = f"{PALMPESA_CONFIG['api_url']}/pay-via-mobile"
        headers = {
            'Authorization': f"Bearer {PALMPESA_CONFIG['api_token']}",
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'Python-Test-App/1.0'
        }
        
        payload = {
            'user_id': PALMPESA_CONFIG['user_id'],
            'name': 'Test Customer',
            'email': 'test@example.com',
            'phone': phone,
            'amount': amount,
            'transaction_id': reference,
            'address': 'Tanzania',
            'postcode': '00000',
            'buyer_uuid': '123456'
        }
        
        # Log request details
        logger.info(f"Endpoint: {endpoint}")
        logger.info(f"Headers: {json.dumps({k: v for k, v in headers.items() if k != 'Authorization'}, indent=2)}")
        logger.info(f"Payload: {json.dumps(payload, indent=2)}")
        
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'type': 'REQUEST',
            'endpoint': endpoint,
            'headers': {k: v for k, v in headers.items() if k != 'Authorization'},
            'payload': payload
        }
        
        # Make request
        logger.info("Sending request to PalmPesa API...")
        response = requests.post(
            endpoint,
            json=payload,
            headers=headers,
            timeout=30,
            verify=False
        )
        
        logger.info(f"Response Status Code: {response.status_code}")
        logger.info(f"Response Headers: {json.dumps(dict(response.headers), indent=2)}")
        logger.info(f"Response Body: {response.text}")
        
        # Log response
        log_entry_response = {
            'timestamp': datetime.now().isoformat(),
            'type': 'RESPONSE',
            'status_code': response.status_code,
            'headers': dict(response.headers),
            'body': response.text[:1000]  # Limit to 1000 chars
        }
        
        # Try to parse JSON response
        try:
            response_json = response.json()
            logger.info(f"Parsed JSON Response: {json.dumps(response_json, indent=2)}")
        except Exception as json_error:
            response_json = {'raw': response.text}
            logger.warning(f"Failed to parse JSON response: {json_error}")
        
        logger.info("STK PUSH REQUEST COMPLETED")
        logger.info("="*80)
        
        return jsonify({
            'success': response.status_code == 200,
            'status_code': response.status_code,
            'reference': reference,
            'response': response_json,
            'request_log': log_entry,
            'response_log': log_entry_response,
            'server_info': get_server_info()
        })
        
    except Exception as e:
        logger.error(f"STK PUSH ERROR: {str(e)}", exc_info=True)
        logger.info("="*80)
        return jsonify({
            'success': False,
            'error': str(e),
            'server_info': get_server_info()
        }), 500

@app.route('/test-order-status', methods=['POST'])
def test_order_status():
    """Test order status check"""
    try:
        data = request.get_json()
        order_id = data.get('order_id', '')
        
        if not order_id:
            logger.warning("Order status check failed: order_id required")
            return jsonify({'success': False, 'error': 'order_id required'}), 400
        
        logger.info("="*80)
        logger.info("ORDER STATUS CHECK INITIATED")
        logger.info(f"Order ID: {order_id}")
        
        # Prepare request
        endpoint = f"{PALMPESA_CONFIG['api_url']}/order-status"
        headers = {
            'Authorization': f"Bearer {PALMPESA_CONFIG['api_token']}",
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        payload = {'order_id': order_id}
        
        logger.info(f"Endpoint: {endpoint}")
        logger.info(f"Payload: {json.dumps(payload, indent=2)}")
        
        # Make request
        logger.info("Sending request to PalmPesa API...")
        response = requests.post(
            endpoint,
            json=payload,
            headers=headers,
            timeout=30,
            verify=False
        )
        
        logger.info(f"Response Status Code: {response.status_code}")
        logger.info(f"Response Body: {response.text}")
        
        # Try to parse JSON response
        try:
            response_json = response.json()
            logger.info(f"Parsed JSON Response: {json.dumps(response_json, indent=2)}")
        except Exception as json_error:
            response_json = {'raw': response.text}
            logger.warning(f"Failed to parse JSON response: {json_error}")
        
        logger.info("ORDER STATUS CHECK COMPLETED")
        logger.info("="*80)
        
        return jsonify({
            'success': response.status_code == 200,
            'status_code': response.status_code,
            'response': response_json,
            'server_info': get_server_info()
        })
        
    except Exception as e:
        logger.error(f"ORDER STATUS CHECK ERROR: {str(e)}", exc_info=True)
        logger.info("="*80)
        return jsonify({
            'success': False,
            'error': str(e),
            'server_info': get_server_info()
        }), 500

@app.route('/test-connectivity', methods=['GET'])
def test_connectivity():
    """Test basic connectivity to PalmPesa API"""
    results = []
    
    # Test 1: DNS Resolution
    try:
        import socket
        host = 'palmpesa.drmlelwa.co.tz'
        ip = socket.gethostbyname(host)
        results.append({
            'test': 'DNS Resolution',
            'success': True,
            'message': f'{host} resolves to {ip}'
        })
    except Exception as e:
        results.append({
            'test': 'DNS Resolution',
            'success': False,
            'message': str(e)
        })
    
    # Test 2: HTTPS Connection
    try:
        response = requests.get(
            'https://palmpesa.drmlelwa.co.tz',
            timeout=10,
            verify=False
        )
        results.append({
            'test': 'HTTPS Connection',
            'success': True,
            'status_code': response.status_code,
            'message': f'Connected successfully (HTTP {response.status_code})'
        })
    except Exception as e:
        results.append({
            'test': 'HTTPS Connection',
            'success': False,
            'message': str(e)
        })
    
    # Test 3: API Endpoint Reachability
    try:
        response = requests.post(
            f"{PALMPESA_CONFIG['api_url']}/order-status",
            json={'order_id': 'TEST123'},
            headers={
                'Authorization': f"Bearer {PALMPESA_CONFIG['api_token']}",
                'Content-Type': 'application/json'
            },
            timeout=10,
            verify=False
        )
        results.append({
            'test': 'API Endpoint',
            'success': response.status_code in [200, 400, 404],  # Any response means reachable
            'status_code': response.status_code,
            'message': f'API responded with HTTP {response.status_code}'
        })
    except Exception as e:
        results.append({
            'test': 'API Endpoint',
            'success': False,
            'message': str(e)
        })
    
    return jsonify({
        'tests': results,
        'server_info': get_server_info(),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'server_info': get_server_info()
    })

if __name__ == '__main__':
    # For local testing
    # Use use_reloader=False to prevent watchdog from monitoring all Python files
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
