from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()

model = ChatGroq( model="openai/gpt-oss-safeguard-20b",temperature=0)
prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
    )
parser = StrOutputParser()


loader =TextLoader('cricket.txt',encoding='utf-8')



docs =loader.load()
# print(type(docs)) ---> list of documents object ----> page_content , metadata
# print(docs[0])  ----> document

# print(docs[0].metadata , docs[0].page_content)

chain = prompt | model | parser 

print(chain.invoke({'poem' : docs[0].page_content}))

