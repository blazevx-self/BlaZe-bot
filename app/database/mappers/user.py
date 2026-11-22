from app.database.models.common.user import UserOrm
from app.types.entities.user import UserData

def orm_to_user(user: UserOrm) -> UserData:
    return UserData(
        id=user.id,
        telegram_id=user.telegram_id,

        name=user.name,
        username=user.username,
    
        money=user.money,

        is_subscribed=user.is_subscribed,

        is_banned=user.is_banned,
        ban_reason=user.ban_reason,
        banned_until=user.banned_until,

        quiz_reset_date=user.quiz_reset_date,
        quiz_questions_left=user.quiz_questions_left,

        has_private_chat=user.has_private_chat,
        effects=user.effects or {},

        birthday_day=user.birthday_day,
        birthday_month=user.birthday_month,
        birthday_year=user.birthday_year,

        created_at=user.created_at
    )