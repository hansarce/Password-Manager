from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# Import your settings and Base
from app.core.config import settings
from app.db.base import Base

# Import ALL models so Alembic can detect them
# If you skip this, Alembic won't know your tables exist
from app.models.user import User
from app.models.vault import VaultItem
from app.models.security_code import SecurityCode, RecoveryCode

# This reads the alembic.ini logging config
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# This tells Alembic what tables to look for
# Base.metadata contains all your model definitions
target_metadata = Base.metadata


def get_url():
    """Get database URL from our .env file"""
    return settings.DATABASE_URL


def run_migrations_offline() -> None:
    """
    Run migrations without a live database connection.
    Useful for generating SQL scripts to review before running.
    """
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Run migrations with a live database connection.
    This is what happens when you run 'alembic upgrade head'
    """
    configuration = config.get_section(config.config_ini_section)
    configuration["sqlalchemy.url"] = get_url()
    
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


# Alembic calls either offline or online depending on context
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()