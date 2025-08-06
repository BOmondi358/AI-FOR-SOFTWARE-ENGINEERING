# chatbot.py
def get_crypto_advice(question):
    # Predefined data (simplified for demo)
    crypto_data = {
        "profitability": {"Bitcoin": "Trending up (high market cap)", "Ethereum": "Stable growth"},
        "sustainability": {"Cardano": "Low energy use (high environmental score)", "Ethereum": "Improving sustainability"},
        "long_term": {"Cardano": "Good for long-term due to eco-friendliness", "Bitcoin": "Reliable but energy-intensive"}
    }
    
    question = question.lower()
    if "trending up" in question:
        return crypto_data["profitability"]["Bitcoin"]
    elif "most sustainable" in question:
        return crypto_data["sustainability"]["Cardano"]
    elif "long-term growth" in question:
        return crypto_data["long_term"]["Cardano"]
    else:
        return "Sorry, I can only advise on trending, sustainable, or long-term growth cryptos. Try again!"

# Chat loop
print("Welcome to CryptoGeek! Ask me about cryptocurrencies (e.g., 'Which crypto is trending up?'). Type 'Bye' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["bye", "exit"]:
        print("CryptoGeek: Goodbye!")
        break
    response = get_crypto_advice(user_input)
    print(f"CryptoGeek: {response}")