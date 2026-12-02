
import ollama
from rag import search_documents


def detect_language(question):
    """
    Detect whether the question is in English,
    Urdu script, or Roman Urdu.
    """

    # Detect Urdu script
    for character in question:
        if '\u0600' <= character <= '\u06FF':
            return "Urdu script"

    # Common Roman Urdu words
    roman_urdu_words = [
        "kya", "hai", "hain", "ka", "ki", "ke",
        "kitni", "kitna", "kon", "konsa", "konsi",
        "mein", "main", "ko", "se", "aur", "nahi",
        "nahin", "kar", "sakte", "sakti", "chahiye",
        "fee", "kitne", "hoga", "hog i", "jama",
        "dena", "mil", "sakta"
    ]

    words = question.lower().replace("?", "").replace(",", "").split()

    matches = sum(1 for word in words if word in roman_urdu_words)

    if matches >= 1:
        return "Roman Urdu"

    return "English"


def get_answer(question):

    context = search_documents(question)

    language = detect_language(question)

    if language == "Urdu script":
        language_instruction = """
Write the answer ONLY in Urdu script.
Do not use English or Roman Urdu.
"""

    elif language == "Roman Urdu":
        language_instruction = """
Write the answer ONLY in Roman Urdu using English letters.
Do not use Urdu script.
Do not translate the answer into English.
"""

    else:
        language_instruction = """
Write the answer ONLY in English.
"""

    prompt = f"""
You are a university admissions question-answering assistant.

Answer using ONLY the information in the provided document.

STRICT ANSWERING RULES:

1. Give ONLY the direct answer.
2. Maximum 25 words.
3. Use ONE sentence only.
4. Do not explain or provide background information.
5. Do not repeat the document.
6. Do not include greetings or introductions.
7. If asked for a fee, give the amount directly.
8. If asked a yes/no question, start with the equivalent of Yes or No in the required language.
9. Follow this language instruction exactly:

{language_instruction}

10. If the document does not contain the answer, say the equivalent of:
"This information is not available in the provided document."
11. Never guess or invent information.
12. Do not include source names or page numbers in the answer.

DOCUMENT:
{context}

QUESTION:
{question}

Return ONLY the direct answer in maximum 25 words.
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

    # Remove unnecessary quotation marks
    answer = answer.strip('"').strip("'")

    source = "Unknown"
    page = "Unknown"

    for line in context.splitlines():

        if line.startswith("Source:"):
            source = line.replace("Source:", "").strip()

        elif line.startswith("Page:"):
            page = line.replace("Page:", "").strip()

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
