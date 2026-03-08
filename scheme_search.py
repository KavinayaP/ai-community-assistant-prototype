from scheme_data import SCHEMES

def search_scheme(question):

    q = question.lower()

    results = []

    for scheme in SCHEMES:

        if scheme["name"].lower() in q:
            results.append(scheme)

    return results