import requests


def generate_health_prediction(glucose, haemoglobin, cholesterol):
    """
    Example external API integration placeholder.
    Replace with actual public health API.
    """

    try:
        # Example logic
        if glucose > 140:
            return "High Diabetes Risk"
        elif cholesterol > 240:
            return "High Cholesterol Risk"
        elif haemoglobin < 11:
            return "Possible Anaemia"
        else:
            return "Normal Health Indicators"

    except Exception:
        return "Unable to generate prediction"