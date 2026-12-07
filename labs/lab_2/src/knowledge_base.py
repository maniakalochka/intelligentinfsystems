RULES = [
    {
        "if": {"usage": "office"},
        "then": {"min_ram_gb": 8, "min_vram_gb": 0},
        "reason": (
            "Для учёбы и офисной работы принимаем 8 ГБ ОЗУ "
            "как порог учебного примера. Подойдёт встроенная графика."
        ),
    },
    {
        "if": {"usage": "video_hd"},
        "then": {"min_ram_gb": 16, "min_vram_gb": 8},
        "reason": "Для монтажа HD в Adobe Premiere рекомендуются 16 ГБ ОЗУ и 8 ГБ видеопамяти.",
    },
    {
        "if": {"usage": "video_4k"},
        "then": {"min_ram_gb": 32, "min_vram_gb": 8},
        "reason": (
            "Для монтажа 4K в Adobe Premiere рекомендуются "
            "от 32 ГБ ОЗУ и 8 ГБ видеопамяти."
        ),
    },
]
