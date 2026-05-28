def get_rule_based_priority(email):
    """
    Bestämmer prioritet med regler.
    """

    text = f"{email['sender']} {email['subject']} {email['body']}".lower()

    high_words = [
        "viktigt",
        "problem",
        "kunden",
        "väntar",
        "innan kl",
        "idag",
        "akut",
    ]

    low_words = [
        "newsletter",
        "rabatt",
        "erbjudanden",
        "50%",
        "kampanj",
    ]

    if any(word in text for word in high_words):
        return "High"

    if any(word in text for word in low_words):
        return "Low"

    return "Medium"


def analyze_email(email):
    """
    Skapar en stabil analys utan att lita på AI för struktur.
    """

    priority = get_rule_based_priority(email)

    text = f"{email['subject']} {email['body']}".lower()

    if priority == "Low":
        return {
            "priority": "Low",
            "summary": "Detta verkar vara reklam, nyhetsbrev eller lågprioriterad information.",
            "suggested_action": "Läs senare eller ignorera.",
            "reason": "Mailet innehåller typiska ord för reklam eller erbjudanden.",
        }

    if "problem" in text or "api" in text or "kunden" in text:
        return {
            "priority": "High",
            "summary": "Mailet gäller ett problem som verkar behöva hanteras.",
            "suggested_action": "Svara och bekräfta att du tittar på problemet.",
            "reason": "Mailet handlar om ett problem och nämner kund/projekt.",
        }

    if "viktigt" in text or "imorgon" in text or "idag" in text:
        return {
            "priority": "High",
            "summary": "Mailet gäller något tidskänsligt eller viktigt.",
            "suggested_action": "Läs mailet och svara vid behov.",
            "reason": "Mailet innehåller ord som tyder på att det bör hanteras snart.",
        }

    return {
        "priority": priority,
        "summary": "Mailet behöver läsas manuellt.",
        "suggested_action": "Läs och avgör nästa steg.",
        "reason": "Det fanns ingen tydlig regel som avgjorde innehållet.",
    }