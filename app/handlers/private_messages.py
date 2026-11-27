from aiogram import Router, F
from aiogram.types import Message, ReactionTypeEmoji

from app.keyboards.posting import keyboard_post_to_channel
from app.middlewares.check_ban import CheckBanMiddleware
from app.middlewares.send_error import SendErrorMiddleware
from app.utils.ai_generate import generate_new_from_title, generate_poll, generate_new_from_img_and_title, \
    generate_new_from_img

router = Router()
router.message.filter(F.chat.type == 'private')
router.message.middleware(SendErrorMiddleware())
router.message.middleware(CheckBanMiddleware())


@router.message(F.photo, F.caption)
async def msg_photo_and_caption(message: Message) -> None:
    await message.react(reaction=[ReactionTypeEmoji(emoji='👀')])
    new_text = await generate_new_from_img_and_title(message)
    await message.answer_photo(message.photo[-1].file_id, caption=new_text, reply_markup=keyboard_post_to_channel())
    poll = await generate_poll(new_text)
    await message.answer_poll(**poll, reply_markup=keyboard_post_to_channel())


@router.message(F.photo)
async def msg_photo(message: Message) -> None:
    await message.react(reaction=[ReactionTypeEmoji(emoji='👀')])
    new_text = await generate_new_from_img(message)
    await message.answer_photo(message.photo[-1].file_id, caption=new_text, reply_markup=keyboard_post_to_channel())
    poll = await generate_poll(new_text)
    await message.answer_poll(**poll, reply_markup=keyboard_post_to_channel())


@router.message(F.text | F.caption)
async def msg_text(message: Message) -> None:
    await message.react(reaction=[ReactionTypeEmoji(emoji='👀')])
    new_text = await generate_new_from_title(message)
    await message.answer(new_text, reply_markup=keyboard_post_to_channel())
    poll = await generate_poll(new_text)
    await message.answer_poll(**poll, reply_markup=keyboard_post_to_channel())
