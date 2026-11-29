import logging

from aiohttp import ClientSession, ClientTimeout
from pydantic import BaseModel

from app.config import SETTINGS
from app.prompts import SYSTEM_PROMPT


async def send_chat_completion_request(json_model: type[BaseModel], prompt: str,
                                       base64_image: str | None = None) -> BaseModel:
    logging.info(f'Sending prompt: {prompt}')
    link = f'https://api.cloudflare.com/client/v4/accounts/{SETTINGS.CLOUDFLARE.ACCOUNT_ID}/ai/run/{SETTINGS.CLOUDFLARE.MODEL_NAME}'
    headers = {
        'Authorization': f'Bearer {SETTINGS.CLOUDFLARE.API_KEY.get_secret_value()}'
    }
    if base64_image is None:
        content = prompt
    else:
        content = [
            {
                'type': 'text',
                'text': prompt
            },
            {
                'type': 'image_url',
                'image_url': {
                    'url': f'data:image/jpg;base64,{base64_image}'
                }
            }
        ]
    data = {
        'messages': [
            {
                'role': 'system',
                'content': SYSTEM_PROMPT
            },
            {
                'role': 'user',
                'content': content
            }
        ],
        'temperature': SETTINGS.CLOUDFLARE.MODEL_TEMPERATURE,
        'response_format': {
            'type': 'json_schema',
            'json_schema': {
                'name': json_model.__name__,
                'schema': json_model.model_json_schema(),
                'strict': True
            }
        },
    }
    exc_to_raise = None
    for retry in range(3):
        try:
            async with ClientSession() as session:
                resp = await session.post(link, json=data, headers=headers,
                                          timeout=ClientTimeout(total=SETTINGS.CLOUDFLARE.REQUEST_TIMEOUT_SECONDS))
                json = await resp.json()
                if 'response' in json['result']:
                    content = json['result']['response']
                    return json_model.model_validate(content)
                else:
                    content = json['result']['choices'][0]['message']['content']
                    return json_model.model_validate_json(content)
        except Exception as e:
            exc_to_raise = e
    raise exc_to_raise
