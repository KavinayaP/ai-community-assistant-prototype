from scheme_search import search_scheme

def generate_application_guide(question):

    schemes = search_scheme(question)

    if not schemes:
        return None

    s = schemes[0]

    guide = f"{s['name']} Application Guide\n\n"

    guide += "Documents Needed:\n"

    for d in s["documents"]:
        guide += f"- {d}\n"

    guide += "\nSteps to Apply:\n"

    step_number = 1

    for step in s["apply_steps"]:
        guide += f"{step_number}. {step}\n"
        step_number += 1

    return guide