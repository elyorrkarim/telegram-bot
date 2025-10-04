from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State,StatesGroup
import logging
import asyncio
from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import Command

class RegState(StatesGroup):
    name = State()
    phone_num = State()
    adres = State()
    photo = State()

api = '8367829170:AAHbFzbg0HoYdxDHsc8mRr904j4wTT7Qi7U'
bot = Bot(api)
dp = Dispatcher()

@dp.message(Command('start'))
async def send_hello(sms: types.Message):
    await sms.answer(text='Hello')
    
@dp.message(F.text == 'reg')
async def start(sms: types.Message,state: FSMContext):
    await sms.answer(text='Напишите имя')
    await state.set_state(RegState.name)
    
@dp.message(RegState.name)
async def save_name(sms: types.Message,state: FSMContext):
    await state.update_data(ati=sms.text)
    await sms.answer(text='отправь фото')
    await state.set_state(RegState.photo)
       
       
@dp.message(RegState.photo)
async def save_photo(sms:types.Message,state:FSMContext):
    foto = sms.photo[0].file_id
    await state.update_data(suwret = foto)
    infos = await state.get_data()
    await sms.answer_photo(
        photo=infos['suwret'],
        caption=infos['ati']
    )
    await bot.send_photo(
        chat_id=6219245764,
        photo=infos['suwret'],)
    

# @dp.message(RegState.phone_num)
# async def save_num(sms: types.Message,state: FSMContext):
#     await state.update_data(nomer=sms.text)
#     await sms.answer(text='Напиши адрес')
#     await state.set_state(RegState.adres)
    
# @dp.message(RegState.adres)
# async def save_address(sms: types.Message,state: FSMContext):
#     await state.update_data(adres=sms.text)
#     await sms.answer(text='Все')
#     data = await state.get_data()
#     print(data)

async def main():
    await dp.start_polling(bot)

if __name__=='__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
