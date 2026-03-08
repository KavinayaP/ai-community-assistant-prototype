from scheme_documents import documents

def retrieve_document(question):

    q = question.lower()

    best_doc = None

    for doc in documents:

        if doc["title"].lower() in q:
            best_doc = doc

    return best_doc