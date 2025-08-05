import nltk
from nltk.chat.util import Chat, reflections

# Download NLTK resources (run once)
nltk.download('punkt')

# Sample pairs of patterns and responses
pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, how can I help you today?",]
    ],
    [
        r"hi|hello|hey",
        ["Hi there! How can I assist you?", "Hello! What can I do for you?"]
    ],
    [
        r"what is your name ?",
        ["I am your AI Assistant created for CodTech Internship."]
    ],
    [
        r"how are you ?",
        ["I'm good, thanks for asking!"]
    ],
    [
        r"sorry (.*)",
        ["No problem!", "It's okay, don’t worry."]
    ],
    [
        r"i'm (.*) doing good",
        ["Nice to hear that!", "Great! How can I help you today?"]
    ],
    [
        r"(.*) (location|city) ?",
        ["I'm an AI assistant, I exist in the digital world!"]
    ],
    [
        r"how is the weather in (.*)?",
        ["I don't have real-time weather data yet. Try using OpenWeatherMap API."]
    ],
    [
        r"(.*)help(.*)",
        ["Sure, I am here to help. What do you need assistance with?"]
    ],
    [
        r"quit",
        ["Bye! Have a great day!", "Goodbye!"]
    ],
]

def main():
    print("👋 Hi! I’m your AI Chatbot. Type 'quit' to exit.")
    chatbot = Chat(pairs, reflections)
    chatbot.converse()

if __name__ == "__main__":
    main()
