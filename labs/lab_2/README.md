# Запуск и вывод
```bash
(.venv) git:(master) ✗  -> python3 -m src.main video_4k 120000
Рекомендуемый компьютер: {'name': 'ПК для монтажа 4K', 'price_rub': 110000, 'cpu': 'AMD Ryzen 7 7700', 'ram_gb': 32, 'gpu': 'NVIDIA GeForce RTX 4070', 'vram_gb': 12, 'ssd_gb': 2000}
Обоснование: Для монтажа 4K в Adobe Premiere рекомендуются от 32 ГБ ОЗУ и 8 ГБ видеопамяти.
(.venv) git:(master) ✗  -> python3 -m src.main office 40000
Рекомендуемый компьютер: {'name': 'Офисный ПК', 'price_rub': 35000, 'cpu': 'AMD Ryzen 5 5600G', 'ram_gb': 8, 'gpu': 'AMD Radeon Graphics (встроенная)', 'vram_gb': 0, 'ssd_gb': 512}
Обоснование: Для учёбы и офисной работы принимаем 8 ГБ ОЗУ как порог учебного примера. Подойдёт встроенная графика.
(.venv) git:(master) ✗  -> python3 -m src.main video_hd 80000
\Рекомендуемый компьютер: {'name': 'ПК для монтажа HD', 'price_rub': 75000, 'cpu': 'Intel Core i5-12400F', 'ram_gb': 16, 'gpu': 'NVIDIA GeForce RTX 4060', 'vram_gb': 8, 'ssd_gb': 1000}
Обоснование: Для монтажа HD в Adobe Premiere рекомендуются 16 ГБ ОЗУ и 8 ГБ видеопамяти.
(.venv) git:(master) ✗  -> python3 -m src.main video_4k 100000
Подходящий компьютер не найден.
(.venv) git:(master) ✗  -> 
```