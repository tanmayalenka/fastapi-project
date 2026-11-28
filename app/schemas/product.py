from pydantic import BaseModel, ConfigDict, Field, model_validator


# Schema for creating a product
class ProductCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100, description="Product name")

    description: str | None = Field(default=None, max_length=500)

    price: float = Field(gt=0, description="Product price must be greater than zero")

    quantity: int = Field(default=0, ge=0, description="Quantity cannot be negative")


# Schema for updating a product
class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)

    description: str | None = Field(default=None, max_length=500)

    price: float | None = Field(default=None, gt=0)

    quantity: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_not_empty(self):

        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        for field in ("name", "price", "quantity"):
            if field in self.model_fields_set & getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")

        return self


# Schema for returning product information
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    quantity: int

    model_config = ConfigDict(from_attributes=True)
