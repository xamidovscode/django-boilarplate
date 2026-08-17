def user_authentication_rule(user) -> bool:
    """JWT token bilan kirayotgan xodim faol va o'chirilmagan bo'lishi shart.

    SimpleJWT'ning standart qoidasi faqat `is_active`ni tekshiradi, `is_deleted`
    esa bizning maydonimiz - shuning uchun uni shu yerda qo'shamiz. Bu tekshiruv
    har bir so'rovda ishlaydi, ya'ni allaqachon berilgan token ham darhol kuchini
    yo'qotadi.
    """
    return bool(user and user.is_active and not user.is_deleted)
