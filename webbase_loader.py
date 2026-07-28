from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()

model = ChatGroq( model="openai/gpt-oss-safeguard-20b",temperature=0)
prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text -\n {text}',
    input_variables=['question', 'text']
    )
parser = StrOutputParser()


url="https://www.flipkart.com/red-tape-men-clogs/p/itm34f410c9e78c4?pid=SNDHNBRX6ZB2YZVH&marketplace=FLIPKART&ov_redirect=true"

loader = WebBaseLoader(url)

docs = loader.load()
chain = prompt | model | parser 
res= chain.invoke({
    'question':'What is the product that we are talking about?',
    'text' : docs[0]
})
print(res)
