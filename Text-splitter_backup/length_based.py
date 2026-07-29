from langchain_text_splitters import CharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader


docs = PyPDFLoader('dl-curriculum.pdf').load()

# print(docs)


splitters = CharacterTextSplitter(  
    chunk_size=200,
    chunk_overlap=0,
    separator=''
    )

result = splitters.split_documents(docs)

print(result)