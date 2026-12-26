import os
from dotenv import load_dotenv

load_dotenv()

IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_URL = os.getenv("IBM_URL")


class SentimentUnavailable(Exception):
    pass


def analyze_sentiment(text: str) -> dict:
    """Analyze sentiment and emotion using IBM Watson NLU."""
    try:
        from ibm_watson import NaturalLanguageUnderstandingV1
        from ibm_watson.natural_language_understanding_v1 import (
            Features, SentimentOptions, EmotionOptions, KeywordsOptions, CategoriesOptions
        )
        from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

        authenticator = IAMAuthenticator(IBM_API_KEY)
        nlu = NaturalLanguageUnderstandingV1(
            version='2022-04-07',
            authenticator=authenticator
        )
        nlu.set_service_url(IBM_URL)

        response = nlu.analyze(
            text=text,
            features=Features(
                sentiment=SentimentOptions(targets=[text[:50]]),
                emotion=EmotionOptions(),
                keywords=KeywordsOptions(sentiment=True, limit=5),
            )
        ).get_result()

        sentiment = response.get("sentiment", {}).get("document", {})
        emotion = response.get("emotion", {}).get("document", {}).get("emotion", {})
        keywords = response.get("keywords", [])

        # Calculate dominant emotion
        dominant_emotion = max(emotion, key=emotion.get) if emotion else "neutral"
        
        # Brand-specific insights
        brand_insights = _generate_brand_insights(sentiment, emotion, dominant_emotion)

        return {
            "success": True,
            "sentiment": {
                "label": sentiment.get("label", "neutral"),
                "score": round(sentiment.get("score", 0), 3),
            },
            "emotions": {k: round(v, 3) for k, v in emotion.items()},
            "dominant_emotion": dominant_emotion,
            "keywords": [kw["text"] for kw in keywords[:5]],
            "brand_insights": brand_insights,
        }

    except Exception as e:
        print(f"[Sentiment] IBM Watson failed: {e}")
        raise SentimentUnavailable("Sentiment analysis is unavailable. Check the IBM Watson configuration and try again.") from e


def _generate_brand_insights(sentiment: dict, emotion: dict, dominant_emotion: str) -> list:
    """Generate actionable branding insights from sentiment data."""
    insights = []
    label = sentiment.get("label", "neutral")
    score = sentiment.get("score", 0)

    if label == "positive" and score > 0.5:
        insights.append("✅ Your brand messaging is strongly positive — this builds customer trust.")
    elif label == "positive":
        insights.append("👍 Your messaging leans positive. Consider amplifying emotional language.")
    elif label == "negative":
        insights.append("⚠️ Your brand text reads as negative. Try reframing with benefits instead of problems.")
    else:
        insights.append("💡 Neutral tone detected. Add more passion and personality to stand out.")

    if emotion:
        joy = emotion.get("joy", 0)
        trust_val = emotion.get("disgust", 0)
        fear = emotion.get("fear", 0)
        
        if joy > 0.5:
            insights.append("😊 High joy score — great for consumer/lifestyle brands.")
        if fear > 0.3:
            insights.append("😰 Fear detected — reduce urgency/scarcity language for a friendlier feel.")
        if dominant_emotion == "trust":
            insights.append("🤝 Trust-forward tone — ideal for financial, health, or professional services.")

    return insights
