from yaml import safe_load
from pathlib import Path

# Get the project root directory (parent of src/)
_project_root = Path(__file__).parent.parent

with open(_project_root / 'config.yaml', 'r') as file:
    config=safe_load(file)

resume_path= config['paths']['resume_path'] 
jd_path= config['paths']['jd_path']
client= config['llm']['client']
openai_model= config['llm']['openai_model']
genai_model= config['llm']['genai_model']
max_tokens= config['llm']['max_tokens']
output_path= config['paths']['output_path']
project_name= config['project']['project_name']
run= config['project']['run']
jd_id= config['project']['jd_id']

system_prompt= config['prompt']['system']