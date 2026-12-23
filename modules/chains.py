from modules.llm import llm
from modules.prompts import prompt
from modules.output_parser import output_parser

chain = prompt | llm | output_parser
