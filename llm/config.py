from langchain_openrouter import ChatOpenRouter

model = ChatOpenRouter(
    model="liquid/lfm-3-1.7b:free",   # pick from openrouter.ai/models
    temperature=0,
)