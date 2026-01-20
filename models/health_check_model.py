from pydantic import BaseModel


class HealthCheckResponse(BaseModel):
    model_config = {
        "extra": "allow",
    }

    db: bool

