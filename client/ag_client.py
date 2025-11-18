from autogen_ext.models.openai import OpenAIChatCompletionClient

def create_openai_model_client(model: str, key: str, base_url: str, model_info: dict | None = None) -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=model,
        api_key=key,
        base_url=base_url,
        model_info=model_info,
    )
