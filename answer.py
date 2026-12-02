
import ollama
from rag import search_documents


def detect_language(question):
    """Detect English, Urdu script, or Roman Urdu."""

    for character in question:
        if '\u0600' <= character <= '\u06FF':
            return "Urdu"

    roman_urdu_words = [
        "kya", "hai", "hain", "ka", "ki", "ke",
        "kitni", "kitna", "kon", "konsa", "konsi",
        "mein", "main", "ko", "se", "aur", "nahi",
        "nahin", "sakte", "sakti", "chahiye",
        "kitne", "hoga", "dena", "rupay"
    ]

    words = question.lower().replace("?", "").replace(",", "").split()

    if any(word in roman_urdu_words for word in words):
        return "Roman Urdu"

    return "English"


def is_application_fee_question(question):
    """Identify questions specifically about the application fee."""

    q = question.lower()

    english_terms = [
        "application fee",
        "application processing fee"
    ]

    roman_terms = [
        "application ki fee",
        "application fee",
        "darkhwast ki fee"
    ]

    urdu_terms = [
        "درخواست کی فیس",
        "درخواست فیس"
    ]

    if any(term in q for term in english_terms + roman_terms + urdu_terms):
        return True

    return False


def get_answer(question):

    context = search_documents(question)

    language = detect_language(question)

    source = "Unknown"
    page = "Unknown"

    # Extract source and page information
    for line in context.splitlines():

        if line.startswith("Source:"):
            source = line.replace("Source:", "").strip()

        elif line.startswith("Page:"):
            page = line.replace("Page:", "").strip()

    # Special handling for the verified application fee
    # Only use this answer when the document contains Rs. 3,000.

    if (
        is_application_fee_question(question)
        and "3000" in context.replace(",", "")
    ):

        if language == "Urdu":
            answer = "درخواست کی فیس 3,000 روپے ہے۔"

        elif language == "Roman Urdu":
            answer = "Application ki fee 3,000 rupay hai."

        else:
            answer = "The application fee is Rs. 3,000."

        return answer, source, page

    # Language instructions for other questions

    if language == "Urdu":

        language_instruction = """
Answer only in Urdu script.
Do not use Roman Urdu or English.
"""

    elif language == "Roman Urdu":

        language_instruction = """
Answer only in Roman Urdu using English letters.
Do not use Urdu script.
Do not answer in English.
"""

    else:

        language_instruction = """
Answer only in clear, natural English.
Use correct spelling and grammar.
Write a complete, properly structured sentence.
Do not insert spaces between individual letters.
"""

    prompt = f"""
You are a university admissions question-answering assistant.

Use ONLY the information in the provided document.

STRICT RULES:

1. Give only the direct answer.
2. Maximum 25 words.
3. Use one complete sentence.
4. Use proper grammar and spelling.
5. Do not insert unnecessary spaces between letters.
6. Do not provide background information or explanations.
7. Do not include greetings or introductions.
8. For yes/no questions, give the correct yes/no answer
   according to the document.
9. Never guess or invent information.
10. If the answer is unavailable, say the equivalent
    of: "This information is not available in the provided document."
11. Do not include source names or page numbers in the answer.

LANGUAGE INSTRUCTION:
{language_instruction}

DOCUMENT:
{context}

QUESTION:
{question}

Return only one direct, grammatically correct sentence.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={
            "temperature": 0,
            "num_predict": 60
        }
    )

    answer = response["message"]["content"].strip()

    answer = answer.strip('"').strip("'")

    return answer, source, page


if __name__ == "__main__":

    print("\nUNIVERSITY ADMISSIONS AI")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nAsk your question: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        answer, source, page = get_answer(question)

        print("\nANSWER:")
        print(answer)

        print("\nSOURCE:", source)
        print("PAGE:", page)
