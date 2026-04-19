document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const ui = new UI();

    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const question = userInput.value.trim();
        if (!question) return;

        // 1. Display user's question
        ui.appendMessage(question, 'user');
        
        // 2. Clear input field
        userInput.value = '';
        
        // 3. Show loading/typing indicator
        ui.showTyping();

        // 4. Simulate slight network delay for better UX aesthetics, then fetch API
        // This makes the transition feel more natural rather than instantly snapping text
        setTimeout(async () => {
            const responseData = await ApiService.askQuestion(question);
            
            // 5. Hide typing indicator and show answer
            ui.hideTyping();
            
            // If the confidence is somewhat low, we could prepend something.
            // For now, simply append the answer.
            ui.appendMessage(responseData.answer, 'bot');
        }, 600);
    });
});
