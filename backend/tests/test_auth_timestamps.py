from __future__ import annotations

from datetime import UTC, datetime

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import RefreshToken, User
from app.services.auth_service import AuthService, _hash_token


@pytest.mark.asyncio
async def test_generate_tokens_stores_naive_utc_expiry(db_session: AsyncSession):
    service = AuthService(db_session)
    user = User(id=13, email="learner@example.com", name="Learner", password_hash="x")

    await service._generate_tokens(user)

    token = next(obj for obj in db_session.new if isinstance(obj, RefreshToken))
    assert token.expires_at.tzinfo is None


@pytest.mark.asyncio
async def test_logout_revocation_stores_naive_utc(db_session: AsyncSession):
    service = AuthService(db_session)
    user = User(email="learner@example.com", name="Learner", password_hash="x")
    db_session.add(user)
    await db_session.flush()
    assert user.id is not None

    token = RefreshToken(
        user_id=user.id,
        token_hash=_hash_token("x"),
        expires_at=datetime.now(UTC).replace(tzinfo=None),
    )
    db_session.add(token)
    await db_session.flush()

    await service.logout(user.id, "x")

    assert token.revoked_at is not None
    assert token.revoked_at.tzinfo is None
