
from dotenv import load_dotenv
from app import app #ambil aplikasi flask dari app.py

load_dotenv()

if __name__ == "__main__": #pastikan server yg jalan itu run.py
    app.run(debug=True) #nyalain server flask mode debug?
