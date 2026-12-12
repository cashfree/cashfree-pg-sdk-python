from typing import Union

from pydantic import Field
from typing_extensions import Annotated


OrderCustomerPhone = Union[
    Annotated[str, Field(strict=True, min_length=10, max_length=10)],
    Annotated[str, Field(strict=True, pattern=r"^\+[1-9][0-9]{1,14}$")],
]
