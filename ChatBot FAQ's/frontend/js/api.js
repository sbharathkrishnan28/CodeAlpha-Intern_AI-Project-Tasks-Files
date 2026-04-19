const API_BASE_URL = 'http://localhost:5000/api';

class ApiService {
    /**
     * Send a question to the Flask backend and retrieve the answer.
     * @param {string} question - The user's typed question.
     * @returns {Promise<Object>} The JSON response containing the answer.
     */
    static async askQuestion(question) {
        try {
            const response = await fetch(`${API_BASE_URL}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            return {
                answer: "Sorry, I am having trouble connecting to the server right now. Please test that the backend is running.",
                confidence: 0
            };
        }
    }
}
