from flask import Flask, jsonify
from main import data_extract, normalize
app = Flask(__name__)

@app.route('/processExtraction', methods=['POST'])
def extract_data():
    try:
        text = data_extract()
        data = normalize(text)
        
        return jsonify({
            'status': 'success',
            'data'  : data
        }), 200
    except Exception as e:
        return jsonify({
            'status' : 'error',
            'message': str(e)
        }), 500
    
if __name__ == '__main__':
    app.run('0.0.0.0', 5000, True)