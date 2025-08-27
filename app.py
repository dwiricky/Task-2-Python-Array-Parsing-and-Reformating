from flask import Flask, request, jsonify
from typing import List, Dict

# Inisialisasi aplikasi Flask
app = Flask(__name__)

def build_nested_from_rows(rows: List[List[str]]) -> Dict[str, Dict[str, List[Dict[str, str]]]]:  

    result: Dict[str, Dict[str, List[Dict[str, str]]]] = {}  
    for row in rows:  
        if not isinstance(row, list) or len(row) < 4:  
            continue  

        item_id, name, category, subcat = row  
        
        item_object = {"id": item_id, "name": name}  
        
        result.setdefault(category, {}).setdefault(subcat, []).append(item_object)  
        
    return result  

@app.route("/transform", methods=["POST"])
def transform_endpoint():

    payload = request.get_json(silent=True)
    if not payload or "items" not in payload or not isinstance(payload["items"], list):
        return jsonify({"error": "Payload JSON tidak valid. Harus berupa objek dengan key 'items' yang berisi sebuah list."}), 400


    try:
        rows = payload["items"]
        nested_data = build_nested_from_rows(rows)
        return jsonify(nested_data), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        app.logger.error(f"Terjadi kesalahan internal: {e}") 
        return jsonify({"error": "Terjadi kesalahan pada server."}), 500

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    print("Menjalankan Flask server di http://127.0.0.1:8000")
    print("Tekan CTRL+C untuk menghentikan server.")
    app.run(host="0.0.0.0", port=8000, debug=True)