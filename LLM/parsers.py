from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
import re
from langchain_core.output_parsers import BaseOutputParser

class CustomRegexParser(BaseOutputParser):
    def __init__(self, pattern):
        self.pattern = pattern

    def parse(self, text):
        match = re.search(self.pattern, text)
        if match:
            return match.group(0)
        raise ValueError("No match found")

# Example usage of StrOutputParser
str_parser = StrOutputParser()
print(str_parser.parse("This is a simple string."))

# Example usage of JsonOutputParser
json_parser = JsonOutputParser()
json_data = '{"name": "Alice", "age": 30}'
print(json_parser.parse(json_data))

# Example usage of CustomRegexParser
regex_parser = CustomRegexParser(r"\\d+")
print(regex_parser.parse("The number is 42"))

from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages(
    "Explain {topic} in one sentence. formatted as a JSON object with a single key 'explanation' "
)


