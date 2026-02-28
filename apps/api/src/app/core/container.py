from dependency_injector import containers, providers
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.config import get_settings
from src.app.core.database import build_engine, build_session_factory
from src.app.repositories.user.user_repository import UserRepository
from src.app.services.auth.auth_service import AuthService


class Container(containers.DeclarativeContainer):
    config = providers.Singleton(get_settings)

    engine = providers.Singleton(build_engine, settings=config)
    session_factory = providers.Singleton(build_session_factory, engine=engine)

    db_session = providers.Dependency(instance_of=AsyncSession)

    user_repository = providers.Factory(UserRepository, db=db_session)

    auth_service = providers.Factory(
        AuthService,
        user_repository=user_repository,
        settings=config,
    )
