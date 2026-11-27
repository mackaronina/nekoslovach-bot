import random

from aiogram.types import Message

from app.config import SETTINGS
from app.prompts import NEW_PHOTO_PROMPT, POLL_PROMPT, COMMENT_TEXT_PROMPT, COMMENT_PHOTO_PROMPT, \
    COMMENT_PHOTO_AND_CAPTION_PROMPT, NEW_PHOTO_AND_TITLE_PROMPT, NEW_TITLE_PROMPT, NEW_TOPIC_PROMPT
from app.schemas import NewModel, PollModel, PollDict, CommentModel
from app.utils.api_calls import send_chat_completion_request
from app.utils.date import cur_date
from app.utils.images import get_img_as_base64


async def generate_new_from_img_and_title(message: Message) -> str:
    base64_image = await get_img_as_base64(message)
    new = await send_chat_completion_request(
        NewModel,
        NEW_PHOTO_AND_TITLE_PROMPT.format(
            title=message.text or message.caption,
            date=cur_date()
        ),
        base64_image
    )
    new.tags.append(SETTINGS.TAG_BY_USER)
    return str(new)


async def generate_new_from_img(message: Message) -> str:
    base64_image = await get_img_as_base64(message)
    new = await send_chat_completion_request(
        NewModel,
        NEW_PHOTO_PROMPT.format(
            date=cur_date()
        ),
        base64_image
    )
    new.tags.append(SETTINGS.TAG_BY_USER)
    return str(new)


async def generate_new_from_title(message: Message) -> str:
    new = await send_chat_completion_request(
        NewModel,
        NEW_TITLE_PROMPT.format(
            title=message.text or message.caption,
            date=cur_date()
        )
    )
    new.tags.append(SETTINGS.TAG_BY_USER)
    return str(new)


async def generate_new_from_topic() -> str:
    topic = random.choice(SETTINGS.NEW_TOPICS)
    new = await send_chat_completion_request(
        NewModel,
        NEW_TOPIC_PROMPT.format(
            topic=topic,
            date=cur_date()
        )
    )
    return str(new)


async def generate_poll(new_text: str) -> PollDict:
    poll = await send_chat_completion_request(
        PollModel,
        POLL_PROMPT.format(
            new_text=new_text.replace('\n', ' ')
        )
    )
    return poll.as_dict()


async def generate_reply_comment_text(message: Message, post_text: str) -> str:
    comment = await send_chat_completion_request(
        CommentModel,
        COMMENT_TEXT_PROMPT.format(
            post_text=post_text.replace('\n', ' '),
            user_name=message.from_user.full_name,
            comment_text=message.text or message.caption
        )
    )
    return str(comment)


async def generate_reply_comment_img(message: Message, post_text: str) -> str:
    base64_image = await get_img_as_base64(message)
    comment = await send_chat_completion_request(
        CommentModel,
        COMMENT_PHOTO_PROMPT.format(
            post_text=post_text.replace('\n', ' '),
            user_name=message.from_user.full_name
        ),
        base64_image,
    )
    return str(comment)


async def generate_reply_comment_img_and_caption(message: Message, post_text: str) -> str:
    base64_image = await get_img_as_base64(message)
    comment = await send_chat_completion_request(
        CommentModel,
        COMMENT_PHOTO_AND_CAPTION_PROMPT.format(
            post_text=post_text.replace('\n', ' '),
            user_name=message.from_user.full_name,
            comment_text=message.text or message.caption
        ),
        base64_image,
    )
    return str(comment)
