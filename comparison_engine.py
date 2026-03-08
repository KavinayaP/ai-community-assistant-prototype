from scheme_data import SCHEMES

def compare_schemes(question):

    q = question.lower()

    matched = []

    for scheme in SCHEMES:
        if scheme["name"].lower() in q:
            matched.append(scheme)

    if len(matched) < 2:
        return None

    s1 = matched[0]
    s2 = matched[1]

    result = f"Comparison: {s1['name']} vs {s2['name']}\n\n"

    result += "Benefits:\n"
    result += f"{s1['name']}: {s1['benefits']}\n"
    result += f"{s2['name']}: {s2['benefits']}\n\n"

    result += "Documents:\n"
    result += f"{s1['name']}: {', '.join(s1['documents'])}\n"
    result += f"{s2['name']}: {', '.join(s2['documents'])}\n\n"

    result += "Application Steps:\n"
    result += f"{s1['name']}:\n"

    for step in s1["apply_steps"]:
        result += f"- {step}\n"

    result += f"\n{s2['name']}:\n"

    for step in s2["apply_steps"]:
        result += f"- {step}\n"

    return result