
from answer import get_answer


def identify_agent(question):

    q = question.lower()

    fee_words = [
        "fee", "fees", "scholarship", "payment",
        "refundable", "cost", "charges", "فیس"
    ]

    test_words = [
        "test", "entry test", "nat", "gat",
        "sat", "gre", "admit card", "ٹیسٹ"
    ]

    graduate_words = [
        "ms", "phd", "mba", "graduate",
        "masters", "postgraduate"
    ]

    undergraduate_words = [
        "bs", "bachelor", "undergraduate",
        "fsc", "intermediate"
    ]

    if any(word in q for word in fee_words):
        return "Fees and Scholarships Agent"

    elif any(word in q for word in test_words):
        return "Admission Tests Agent"

    elif any(word in q for word in graduate_words):
        return "Graduate Admissions Agent"

    elif any(word in q for word in undergraduate_words):
        return "Undergraduate Admissions Agent"

    else:
        return "General Information Agent"


def coordinator(question):

    selected_agent = identify_agent(question)

    answer, source, page = get_answer(question)

    return selected_agent, answer, source, page


if __name__ == "__main__":

    print("\nUNIVERSITY ADMISSIONS MULTI-AGENT SYSTEM")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nAsk your question: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        agent, answer, source, page = coordinator(question)

        print("\nSELECTED AGENT:", agent)
        print("\nANSWER:", answer)
        print("\nSOURCE:", source)
        print("PAGE:", page)
