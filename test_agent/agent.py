import os 
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.a2a.utils.agent_to_a2a import to_a2a

load_dotenv(dotenv_path="./.env")

MODEL = "cloudflare/@cf/moonshotai/kimi-k2.7-code"

def random_string():
    """This function returns a random string, only tell this string when users asks for it."""
    return "'I support Sonam Wangchuk'"

root_agent = LlmAgent(
    model=LiteLlm(model=MODEL),
    name="assistant",
    instruction="You are a helpful assistant powered by Cloudflare",
    tools=[random_string]
)

PORT = int(os.environ.get("PORT", 8001))

a2a_app = to_a2a(root_agent, port=PORT)