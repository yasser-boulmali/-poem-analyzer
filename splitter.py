def split_hemistichs(verse):
    parts = verse.split("*")
    if len(parts) != 2:
        raise ValueError("ضع * واحدة فقط بين الصدر والعجز، ولا تضعها داخل الشطر")
    first, second = parts[0].strip(), parts[1].strip()
    if not first:
        raise ValueError("الصدر فارغ")
    if not second:
        raise ValueError("العجز فارغ")
    return first, second