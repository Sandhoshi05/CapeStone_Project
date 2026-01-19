from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_core.runnables import RunnableLambda,RunnableParallel
import os
from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from dotenv import load_dotenv
load_dotenv()
os.getenv('HUGGINGFACEHUB_API_TOKEN')
llmg=ChatHuggingFace(llm=HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b'))
prompt=ChatPromptTemplate.from_template(
    "Explain {topic} in one sentence, formatted as a JSON object with a single key named 'explanation'."
)
jsparser=JsonOutputParser()
chain=prompt | llmg | jsparser
result=chain.invoke({"topic": "LCEL in LangChain"})
print(result)