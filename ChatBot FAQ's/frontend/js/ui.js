class UI {
    constructor() {
        this.chatContainer = document.getElementById('chat-container');
        this.typingIndicatorId = 'typing-indicator';
    }

    /**
     * Appends a message to the chat interface.
     * @param {string} text - The message text.
     * @param {string} sender - 'user' or 'bot'.
     */
    appendMessage(text, sender) {
        const messageWrapper = document.createElement('div');
        messageWrapper.classList.add('message-wrapper');
        
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message');
        messageDiv.classList.add(sender === 'user' ? 'user-message' : 'bot-message');
        
        // Add avatars to mimic ChatGPT
        if (sender === 'bot') {
            const avatar = document.createElement('div');
            avatar.classList.add('avatar', 'bot-avatar');
            avatar.innerHTML = `<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><path d="M8 14s1.5 2 4 2 4-2 4-2"></path><line x1="9" y1="9" x2="9.01" y2="9"></line><line x1="15" y1="9" x2="15.01" y2="9"></line></svg>`;
            messageDiv.appendChild(avatar);
        }

        const contentDiv = document.createElement('div');
        contentDiv.classList.add('message-content');
        
        const textElement = document.createElement('p');
        textElement.textContent = text;
        contentDiv.appendChild(textElement);
        
        messageDiv.appendChild(contentDiv);
        messageWrapper.appendChild(messageDiv);
        this.chatContainer.appendChild(messageWrapper);
        this.scrollToBottom();
    }

    /**
     * Shows a bouncy typing indicator from the bot.
     */
    showTyping() {
        if (document.getElementById(this.typingIndicatorId)) return;

        const wrapper = document.createElement('div');
        wrapper.id = this.typingIndicatorId;
        wrapper.classList.add('message-wrapper');

        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', 'bot-message');

        const avatar = document.createElement('div');
        avatar.classList.add('avatar', 'bot-avatar');
        avatar.innerHTML = `<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><path d="M8 14s1.5 2 4 2 4-2 4-2"></path><line x1="9" y1="9" x2="9.01" y2="9"></line><line x1="15" y1="9" x2="15.01" y2="9"></line></svg>`;
        
        const indicator = document.createElement('div');
        indicator.classList.add('typing-indicator');
        
        for (let i = 0; i < 3; i++) {
            const dot = document.createElement('div');
            dot.classList.add('dot');
            indicator.appendChild(dot);
        }

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(indicator);
        wrapper.appendChild(messageDiv);
        
        this.chatContainer.appendChild(wrapper);
        this.scrollToBottom();
    }

    /**
     * Removes the typing indicator.
     */
    hideTyping() {
        const indicator = document.getElementById(this.typingIndicatorId);
        if (indicator) {
            indicator.remove();
        }
    }

    scrollToBottom() {
        this.chatContainer.scrollTop = this.chatContainer.scrollHeight;
    }
}
