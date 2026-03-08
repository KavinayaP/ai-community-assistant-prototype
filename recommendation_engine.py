def recommend_schemes(schemes):

    result="Recommended schemes:\n\n"

    for scheme in schemes:

        result+=f"Scheme: {scheme['name']}\n"
        result+=f"Benefits: {scheme['benefits']}\n"

        result+="Documents:\n"
        for doc in scheme["documents"]:
            result+=f"• {doc}\n"

        result+="Application steps:\n"
        for step in scheme["apply_steps"]:
            result+=f"- {step}\n"

        result+="\n"

    return result