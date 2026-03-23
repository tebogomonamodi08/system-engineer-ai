'''
What is inverted index- It a data stricture that allows us to map a term
or a token to the document it is located in, this is the foundation of search engines

Why:
1. Dictionary lookup-1(O)(Instant retrieval)
'''

#documents
document1:str = "The quick brown fox jumped over the lazy dog."
document2:str = "The lazy dog slept in the sun."

#tokenize and combine the documents(keep unique tokens)
token_1 = [token.strip('.') for token in document1.lower().split()]
token_2 = [token.strip('.') for token in document2.lower().split()]

#create a list of unique terms
terms = set(token_1+token_2)
#create an empty hashmap
doc_index = {}
#scan the tokens if they exists and map to the term
for term in terms:
    documents = []
    if term in token_1:
        documents.append('doc1')
    if term in token_2:
        documents.append('doc2')
    
    doc_index[term] = documents
        
for item in doc_index:
    print(f'{item}-> {doc_index[item]}')
        

