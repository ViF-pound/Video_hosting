from pydantic import BaseModel


class Upload(BaseModel):

    name: str
    description: str