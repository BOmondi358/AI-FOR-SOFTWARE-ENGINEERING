# chatbot.py

print("Hi there 😊. I'm CryptoGeek — your friendly AI-powered crypto sidekick! 🤖💰")
print("I'm here to answer any question about crypto trends, sustainable coins, and advise you on which crypto to invest in!")

crypto_db = {  
    "Bitcoin": {  
        "price_trend": "rising",  
        "market_cap": "high",  
        "energy_use": "high",  
        "sustainability_score": 3  
    },  
    "Ethereum": {  
        "price_trend": "stable",  
        "market_cap": "high",  
        "energy_use": "medium",  
        "sustainability_score": 6  
    },  
    "Cardano": {  
        "price_trend": "rising",  
        "market_cap": "medium",  
        "energy_use": "low",  
        "sustainability_score": 8  
    }  
}

def respond(user_query):
    query = user_query.lower()

    # Fix common misspellings
    if "sustaineable" in query:
        query = query.replace("sustaineable", "sustainable")

    # Sustainability
    if "sustainable" in query or "eco" in query or "least risky" in query:
        recommend = max(crypto_db, key=lambda x: crypto_db[x]["sustainability_score"])
        return f"🌱 Invest in {recommend}! It’s eco-friendly and has long-term potential!"

    # Price trend
    elif "trending" in query or "rising" in query:
        rising = [coin for coin, data in crypto_db.items() if data["price_trend"] == "rising"]
        return f"📈 These coins are trending up: {', '.join(rising)}"

    # Long-term or growth
    elif "long-term" in query or "growth" in query:
        for coin, data in crypto_db.items():
            if data["price_trend"] == "rising" and data["sustainability_score"] >= 7:
                return f"🚀 {coin} is a strong choice for long-term growth and sustainability!"
        return "🔎 I couldn't find a perfect match. Try checking specific coins!"

    # Investment intent
    elif "invest" in query or "recommend" in query or "best" in query:
        for coin, data in crypto_db.items():
            if data["price_trend"] == "rising" and data["market_cap"] == "high":
                return f"💸 Try {coin} — it’s popular and profitable right now!"
        return "🤔 No clear winner, but consider diversifying!"

    # Exit
    elif "exit" in query or "bye" in query:
        return "👋 Goodbye! Remember: Crypto is risky — always do your own research before investing😉. Happy investments😎"

    # Unknown input
    else:
        return " I didn’t understand that 🙄. Ask me about trends, sustainability, or investment advice!"

# Chat loop
while True:
    user_input = input("\nYou: ")
    response = respond(user_input)
    print("CryptoGeek:", response)
    if "goodbye" in response.lower():
        break
