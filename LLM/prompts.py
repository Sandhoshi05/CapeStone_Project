from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

prompt1 = PromptTemplate.from_template("Explain {topic} like i am {age} years old")
print(prompt1.format(topic="starts", age=10))

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful physics tutor."),
    ("human", "Explain the concept of {topic} to a {age}-year-old."),
])
print(prompt2.format_messages(topic="gravity", age=10))

prompt3 = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Explain the concept of {topic} to a {age}-year-old."),
])
print(prompt3.format_messages(topic="supernova", age=10))