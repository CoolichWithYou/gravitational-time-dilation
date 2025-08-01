from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    METERS_PER_PIXEL: int
    BLACK_HOLE_MASS_IN_SUNS: int
    OBJECT_RADIUS: int

    model_config = SettingsConfigDict(env_file='.env')