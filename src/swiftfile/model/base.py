"""Shared Pydantic model configuration."""

from pydantic import BaseModel, ConfigDict


class SwiftFileModel(BaseModel):
    """Base model for immutable, explicit tax data structures."""

    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        populate_by_name=True,
        str_strip_whitespace=True,
        use_enum_values=False,
    )
