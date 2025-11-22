from agents import RunConfig, AsyncOpenAI, OpenAIChatCompletionsModel, ModelSettings, Agent, Runner,TResponseInputItem, set_default_openai_client, set_default_openai_key
from dotenv import load_dotenv
import os
from agents import enable_verbose_stdout_logging


# enable_verbose_stdout_logging()

load_dotenv()

# Get the API keys from environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")

# if not openai_api_key:
#     raise ValueError("OPENAI_API_KEY environment variable is not set")

# Configure the external client for Gemini API
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Configure the model
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client,
)

# Configure the run configuration
config = RunConfig(
    model=model,
    model_settings=ModelSettings(),
    tracing_disabled=False,
)

# set_default_openai_client(client=external_client, use_for_tracing=True)
# set_default_openai_key(key=openai_api_key, use_for_tracing=True)

