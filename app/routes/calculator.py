from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from services.calculator import Calculator
from fastapi.encoders import jsonable_encoder

router = APIRouter(tags=["Calculator"], prefix="/calculator")

@router.get("/addition")
def addition(number_1:float, number_2:float):
    """Retun addition.
    \nParameters:
    \n`number_1`: Specifies the first number to addition. Format `float`;
    \n`number_2`: Specifies the second number to addition. Format `float`;.
    """

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=jsonable_encoder(Calculator(number_1, number_2).addition())
    )

@router.get("/subtraction")
def subtraction(number_1:float, number_2:float):
    """Retun subtraction.
    \nParameters:
    \n`number_1`: Specifies the first number to subtraction. Format `float`;
    \n`number_2`: Specifies the second number to subtraction. Format `float`;.
    """

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=jsonable_encoder(Calculator(number_1, number_2).subtraction())
    )


@router.get("/multiplication")
def multiplication(number_1:float, number_2:float):
    """Retun multiplication.
    \nParameters:
    \n`number_1`: Specifies the first number to multiplication. Format `float`;
    \n`number_2`: Specifies the second number to multiplication. Format `float`;.
    """

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=jsonable_encoder(Calculator(number_1, number_2).multiplication())
    )

@router.get("/division")
def division(number_1:float, number_2:float):
    """Retun division.
    \nParameters:
    \n`number_1`: Specifies the first number to division. Format `float`;
    \n`number_2`: Specifies the second number to division. Format `float`;.
    """

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=jsonable_encoder(Calculator(number_1, number_2).division())
    )
