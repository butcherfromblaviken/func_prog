import asyncio
from dataclasses import dataclass
from enum import Enum
from typing import Generic, TypeVar, Union

def define_type(factory):
    return factory()

@define_type
def LoadState():
    return Enum("LoadState", "LOADING SUCCESS ERROR")

@dataclass(frozen=True)
class User:
    name: str
    age: int
    email: str

@define_type
def T(): return TypeVar("T")

@define_type
def E(): return TypeVar("E")

@dataclass(frozen=True)
class Success(Generic[T]):
    value: T

@dataclass(frozen=True)
class Failure(Generic[E]):
    error: E

@define_type
def Result():
    return Union[Success[T], Failure[E]]

def check_users(message):
    return lambda users: Success(users) if users else Failure(message)

def load_users() -> Result[list[User], str]:
    return check_users("Список пуст")([User("Анна", 21, "anna@example.com")])

print(LoadState.LOADING.name)
print(asyncio.run(asyncio.to_thread(load_users)))
print(check_users("Список пуст")([]))
