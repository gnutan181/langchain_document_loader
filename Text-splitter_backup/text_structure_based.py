from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader


docs = PyPDFLoader('dl-curriculum.pdf').load()

# print(docs)


splitters = RecursiveCharacterTextSplitter(  
    chunk_size=500,
    chunk_overlap=0,
    # separator=''
    )

result = splitters.split_documents(docs)

print(result[0])