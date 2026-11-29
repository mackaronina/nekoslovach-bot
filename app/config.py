from pathlib import Path

from pydantic import SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Don't change it
TG_ANONYMOUS_ID = 777000
BASE_DIR = Path(__file__).resolve().parent.parent


class ConfigBase(BaseSettings):
    model_config = SettingsConfigDict(env_file=f'{BASE_DIR}/.env', env_file_encoding='utf-8', extra='ignore',
                                      case_sensitive=False)


class CloudflareSettings(ConfigBase):
    model_config = SettingsConfigDict(env_prefix='CLOUDFLARE_')
    API_KEY: SecretStr
    ACCOUNT_ID: str
    MODEL_NAME: str = '@cf/meta/llama-4-scout-17b-16e-instruct'
    MODEL_TEMPERATURE: float = 1.2
    REQUEST_TIMEOUT_SECONDS: int = 30


class PostgresSettings(ConfigBase):
    model_config = SettingsConfigDict(env_prefix='POSTGRES_')
    USER: str
    PASSWORD: SecretStr
    HOST: str
    PORT: int
    NAME: str

    def get_url(self) -> str:
        return (f'postgresql+asyncpg://{self.USER}:{self.PASSWORD.get_secret_value()}'
                f'@{self.HOST}:{self.PORT}/{self.NAME}')


class Settings(ConfigBase):
    BOT_TOKEN: SecretStr
    TAG_BY_USER: str = '#предложка'
    NEW_TOPICS: list[str] = [
        'спорт', 'финансы', 'технологии', 'международные отношения', 'политика', 'общество', 'наука',
        'красота и здоровье', 'шоу-бизнес', 'компьютерные игры', 'погода', 'мнения', 'астрология', 'туризм',
        'военные действия', 'культура', 'фильмы и сериалы', 'интервью', 'историческая правда', 'проишествия',
        'власть', 'образование', 'криминал', 'разоблачение', 'благотворительность', 'мода', 'ИТ-технологии',
        'кибербезопасность', 'изменение климата', 'медицина', 'выборы', 'коррупция', 'развлечения',
        'социальные сети', 'мистика', 'кулинария', 'история успеха', 'литература и книги',
        'развенчивание мифов', 'архитектура и урбанистика', 'беженцы и мигранты', 'аниме', 'терроризм',
        'археология', 'страшная история', 'природа', 'криптовалюта', 'лайфхаки', 'кринж', 'база',
        'инсайдерская информация', 'недвижимость', 'космос', 'демография', 'авиация', 'бизнес аналитика',
        'саморазвитие', 'репортаж', 'права человека', 'искусство', 'музыка', 'кино', 'санкции', 'тренды',
        'праздники', 'грустная история'
    ]
    WEBHOOK_DOMAIN: str
    HOST: str = '0.0.0.0'
    PORT: int = 80
    ADMIN_CHAT_ID: int
    ADMIN_USERNAME: str = 'admin'
    ADMIN_PASSWORD: SecretStr = 'admin'
    CHANNEL_CHAT_ID: int
    COMMENTS_CHAT_ID: int
    TIME_ZONE: str = 'UTC'
    USE_POLLING: bool = False
    POSTING_CONFIRMATION: bool = False
    AUTO_POSTING: bool = True
    POST_INTERVAL_HOURS: int = 12
    USE_SQLITE: bool = False
    SQLITE_URL: str = 'sqlite+aiosqlite:///db.sqlite3'
    POSTGRES: PostgresSettings = Field(default_factory=PostgresSettings)
    CLOUDFLARE: CloudflareSettings = Field(default_factory=CloudflareSettings)


SETTINGS = Settings()
