from flask import Blueprint, request, jsonify, current_app

api_bp = Blueprint('api', __name__)

@api_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@api_bp.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    
    if not data or 'question' not in data:
        return jsonify({"error": "No question provided"}), 400
        
    user_question = data['question']
    
    if not hasattr(current_app, 'faq_matcher'):
        return jsonify({"error": "NLP Engine is not initialized properly"}), 500
        
    try:
        # Get the best matching answer
        response_data = current_app.faq_matcher.get_best_match(user_question)
        return jsonify(response_data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
