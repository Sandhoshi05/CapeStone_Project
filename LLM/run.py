from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_core.runnables import RunnableLambda,RunnableParallel
import os
from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
load_dotenv()
os.getenv('hf_token')
llmg=ChatHuggingFace(llm=HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b'))
'''prompt2=ChatPromptTemplate.from_template(
    "Explain {topic} in one sentence."
)
def clean_topic(x):
    return {"topic": x["topic"].strip().lower()}
preprocess=RunnableLambda(clean_topic)
parser=StrOutputParser()
chain2=preprocess | prompt2 | llmg | parser
result=chain2.invoke({"topic":" LangChain LCEL  "})
print(result) '''
summary_prompt = ChatPromptTemplate.from_template(
    "Give a 1-line summary of {topic}"
)
pros_prompt = ChatPromptTemplate.from_template(
    "List 3 advantages of {topic}"
)
parser=StrOutputParser()
summary_chain = summary_prompt | llmg | parser
pros_chain = pros_prompt | llmg | parser
parallel_chain = RunnableParallel(
    summary=summary_chain,
    pros=pros_chain
)
result=parallel_chain.invoke({"topic": "LangChain LCEL"})
print(result)