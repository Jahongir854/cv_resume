from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title='Svagger haqida',
    description='Bu FastAPI da yaratilgan svagger',
    version='1.0.1',
    redoc_url=None,
    contact={
        'name':'Jahongir Yoldoshev',
        'email':'jahongiryoldoshev2011@gmail.com'
    }
)

class User(BaseModel):
    name:str
    age:int

@app.get('/')
def home():
        """Bu asosiy sahifa"""
        return{
            'xabar':f'Salom FastAPI ga xush kelibsiz! '
        }
    
@app.get('/hello/{name}')
def hello(name:str):
        """Bu sahifa userlarga salom beradi"""
        return{
            'xabar':f'Salom{name}'
        }
    
@app.post('/users')
def user_add(user:User):
        """Bu sahifada userlar malumotlari saqlanadi"""
        return{
            'xabar':'User ma\'umotlari saqlanadi.',
            'data':user
        }