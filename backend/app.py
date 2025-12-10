import os
import requests
import hvac
from flask import Flask, request
from flask_cors import CORS
import base64

app = Flask(__name__)
CORS(app)

VAULT_ADDR = os.environ.get('VAULT_ADDR')
VAULT_TOKEN = os.environ.get('VAULT_TOKEN')

vault_client = hvac.Client(url=VAULT_ADDR, token=VAULT_TOKEN)

# 5.A
@app.get('/get-info')
def get_info():
    try:
        # Ophalen van de API_KEY via de hvac client
        vault_response = vault_client.secrets.kv.v2.read_secret_version(mount_point='secret', path='weather-api-key')
        api_key = vault_response['data']['data']['api_key']
        
        # Afhandelen van de request naar de weather API met de API key
        response = requests.get(f"http://api.weatherapi.com/v1/current.json?key={api_key}&q=Antwerp")
        # Teruggeven van de data naar de client
        return response.json()
        
    except Exception as e:
        return {"error": str(e)}, 500

@app.post("/encrypt")
def encrypt_data():
    try:
        #Ophalen van de plaintext data uit de request body
        json_data = request.get_json()
        data_to_encrypt = json_data.get("data")
        if not data_to_encrypt:
            return {"error": "No data provided for encryption"}, 400
        
        # Base64 encoderen van de plaintext data
        base64_encoded_data = base64.b64encode(data_to_encrypt.encode('utf-8')).decode('utf-8')

        # Encrypten van de data via Transit Engine
        encrypt_response = vault_client.secrets.transit.encrypt_data(
            name='backend-key',
            plaintext=base64_encoded_data
        )
        
        ciphertext = encrypt_response['data']['ciphertext']
        return {"ciphertext": ciphertext}
        
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
