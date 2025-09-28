from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/getUnitInfo', methods=['GET'])
def get_unit_info():
    serial_number = request.args.get('SerialNumber')
    if not serial_number:
        return jsonify({'error': 'SerialNumber parameter is missing'}), 400

    # Példa válasz – itt jöhetne adatbázis lekérdezés vagy más logika
    return jsonify({
        'SerialNumber': serial_number,
        'Status': 'Active',
        'Model': 'X1000'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)