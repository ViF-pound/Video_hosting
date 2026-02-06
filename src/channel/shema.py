from pydantic import BaseModel


class CreateChannel(BaseModel):

    name: str
    special_name: str
    description: str

class Update(BaseModel):

    name: str | None
    special_name: str | None
    description: str | None