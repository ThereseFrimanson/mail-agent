from pathlib import Path
import ollama

def load_writing_style():
    """
    Läser in användarens skrivstil från fil.
    """

    style_file = Path("data/writing_style.txt")

    if not style_file.exists():
        return ""

    return style_file.read_text(encoding="utf-8")


def should_generate_reply(email, analysis):
    """
    Avgör om vi ens ska föreslå ett svar.
    Nyhetsbrev och lågprioriterade mail ska inte få svarsförslag.
    """

    if analysis["priority"] == "Low":
        return False

    return True


def generate_reply(email, analysis):
    """
    Genererar ett kort svarsförslag med Ollama.
    """

    if not should_generate_reply(email, analysis):
        return "Inget svarsförslag behövs."

    prompt = f"""
Skriv ett kort mailsvar på svenska.

Viktiga regler:
- Max 5 meningar.
- Skriv enkelt och naturligt.
- Hitta inte på information.
- Lova inte att problemet är löst.
- Skriv inte analys.
- Skriv bara själva svaret.
- Använd vanlig svenska.

Mailet handlar om:
{analysis["summary"]}

Föreslagen åtgärd:
{analysis["suggested_action"]}

Originalmail:
Ämne: {email["subject"]}
Innehåll: {email["body"]}
"""

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response["message"]["content"]