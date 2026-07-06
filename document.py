class Document:
    def __init__(self,doc_id,title,text):
        self.doc_id = doc_id
        self.title = title
        self.text = text
    def __repr__(self):
        return f"Document(id={self.doc_id}, title={self.title!r})"
    