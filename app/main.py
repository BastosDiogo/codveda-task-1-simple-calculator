from routes import calculator
from version import __version__
from fastapi import FastAPI


app = FastAPI(
    title="Codveda Task 1 Simple Calculator",
    version=__version__,
    contact={
        "name": "Diogo Bastos",
        "url": "https://github.com/BastosDiogo",
        "email": "bmnetto.diogo@gmail.com",
    }
)

app.include_router(calculator.router)