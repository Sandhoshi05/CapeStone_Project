import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langgraph.prebuilt import create_react_agent
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from langchain_community.tools import PythonREPLTool
load_dotenv()
os.getenv('hf_token')
llmg = ChatHuggingFace(
    llm=HuggingFaceEndpoint(
        repo_id="openai/gpt-oss-20b",
        max_new_tokens=256,
        temperature=0.1,
        top_p=0.9,
        return_full_text=False,
    )
)
api_wrapper = WikipediaAPIWrapper(
    top_k_results=1,
    doc_content_chars_max=1500
)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)
calc_tool = PythonREPLTool()
research_agent = create_react_agent(
    model=llmg,
    tools=[wiki_tool],
    name="res_agent",
    prompt=(
        "You are a world-class research expert with access to Wikipedia via the `wikipedia` tool. "
        "Use the tool to find accurate, concise information, and then summarize clearly. "
        "Do not perform mathematical derivations—focus on factual research."
    ),
)
math_agent = create_react_agent(
    model=llmg,
    tools=[calc_tool],
    name="mth_agent",
    prompt=(
        "You are a math expert. Solve math problems accurately and show minimal steps. "
        "Use the Python REPL tool for calculations when needed."
    ),
)
workflow = create_supervisor(
    [research_agent, math_agent],
    model=llmg,
    prompt=(
        "You are a team supervisor managing two experts: a research expert (res_agent) and a math expert (mth_agent). "
        "Route tasks appropriately:\n"
        "- For definitional, factual, or topical queries, use res_agent (it has Wikipedia access).\n"
        "- For numeric calculations or mathematical reasoning, use mth_agent.\n"
        "Ask at most once for clarification if absolutely necessary; otherwise decide and proceed."
    ),
)

 

app = workflow.compile()

 

res = app.invoke({

    "messages": [

        {"role": "user", "content": "what is quantum computing ?"}

    ]

})

 

print(res)

 

 