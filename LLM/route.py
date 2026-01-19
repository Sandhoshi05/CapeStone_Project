from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_core.runnables import RunnableLambda,RunnableParallel
import os
from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
load_dotenv()
os.getenv('hf_token')
llmg=ChatHuggingFace(llm=HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b'))
def route(x):
    if len(x["input"])<20:
        return "short"
    return "long"
router=RunnableLambda(route)
short_prompt = ChatPromptTemplate.from_template(
    "Give a short answer of which can be confined to one line: {input}"
)
long_prompt = ChatPromptTemplate.from_template(
    "Give a detailed explanation in as much as two lines: {input}"
)
parser=StrOutputParser()
routes = {
    "short": short_prompt | llmg | parser,
    "long": long_prompt | llmg | parser
}
chain = router | routes
result=chain.invoke({"input": "What is LCEL?"})
print(result)