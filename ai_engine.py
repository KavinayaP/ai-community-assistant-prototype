import re

from scheme_search import search_scheme
from eligibility_engine import check_eligibility
from comparison_engine import compare_schemes
from copilot_engine import copilot_step
from rag_engine import retrieve_document
from profile_engine import extract_profile
from explain_engine import simplify_text
from form_assistant import generate_application_guide


def generate_response(question, profile):

    question = question.lower()

    # Update citizen profile
    profile.update(extract_profile(question, profile))


    # -----------------------------------
    # Show Profile
    # -----------------------------------

    if "my profile" in question:

        if not profile:
            return "No profile information saved yet."

        result = "Citizen Profile\n\n"

        for key, value in profile.items():
            result += f"{key}: {value}\n"

        return result


    # -----------------------------------
    # Copilot Assistant
    # -----------------------------------

    if "help me find scheme" in question or "recommend scheme" in question:

        step = copilot_step(question, profile)

        if step != "profile_complete":
            return step


    # -----------------------------------
    # Scheme Comparison
    # -----------------------------------

    if "compare" in question:

        comparison = compare_schemes(question)

        if comparison:
            return comparison

        return "Please mention two schemes to compare."


    # -----------------------------------
    # Simple Explanation Mode
    # -----------------------------------

    simple_mode = False

    if "explain simply" in question or "explain like" in question:
        simple_mode = True


    # -----------------------------------
    # Eligibility Detection
    # -----------------------------------

    if "eligible" in question or "i am" in question or "scheme for me" in question:

        eligible = check_eligibility(profile)

        if not eligible:
            return "No schemes matched your profile."

        response = "Based on your profile, you may be eligible for:\n\n"

        for scheme in eligible:

            response += f"{scheme['name']}\n"
            response += f"Benefits: {scheme['benefits']}\n\n"

        return response


    # -----------------------------------
    # RAG Retrieval
    # -----------------------------------

    doc = retrieve_document(question)

    if doc:

        response = f"{doc['title']}\n\n"
        response += doc["content"]

        return response
        


    # -----------------------------------
    # Form Assistant
    # -----------------------------------

    if "apply" in question or "how to apply" in question:

        guide = generate_application_guide(question)

        if guide:
            return guide


    # -----------------------------------
    # Scheme Search
    # -----------------------------------

    schemes = search_scheme(question)

    if schemes:

        s = schemes[0]

        answer = f"{s['name']}\n\n"

        answer += f"Benefits: {s['benefits']}\n\n"

        answer += "Documents Required:\n"

        for d in s["documents"]:
            answer += f"- {d}\n"

        answer += "\nApplication Steps:\n"

        for step in s["apply_steps"]:
            answer += f"- {step}\n"

        if simple_mode:
            answer = simplify_text(answer)

        return answer
    ai = bedrock_answer(question)
    if ai:
        return ai


    # -----------------------------------
    # Default Response
    # -----------------------------------


    return "Ask about government schemes, eligibility, or compare schemes."
