---
id: 5
date: 2026-12-06
tool: ChatGPT
model: not recorded in original exchange
stage: testing / hosted visual verification
---

## Prompt summary
testing / hosted visual verification

## Exact prompt
[Image-only user message: four screenshots of RU, KK, EN desktop and KK responsive 400 x 642 px, with DevTools.]

## Complete response
Все три языковые версии подтверждены скриншотами. Сайт действительно работает на хостинге.

| Проверка | Результат |
|---|---|
| HTTPS | ✅ |
| Русский язык | ✅ |
| Казахский язык | ✅ |
| Английский язык | ✅ |
| Мобильная версия, 400 px | ✅ Визуально |
| Атрибут `html lang="kk"` | ✅ |
| Мобильная версия, 375 px | Требуется проверка на хостинге |

Я подготовил четыре скриншота для отчёта, убрав лишние элементы рабочего стола.

[Скачать Testing Evidence — скриншоты](sandbox:/mnt/data/TSIS_hosted_evidence.zip)

## GitHub тоже обновлён

Добавил результаты проверки опубликованного сайта в документацию. Теперь в репозитории **8 коммитов**.

## Следующие действия

1. В мобильном режиме замени `400` на `375` в верхнем поле ширины экрана.
2. Сделай скриншот.
3. Открой вкладку **Консоль (Console)** и отправь скриншот — в DevTools видны предупреждения, нужно проверить их причины.
4. Переименуй [репозиторий в настройках GitHub](https://github.com/Erasylgoi06/CSCI2208/settings) в `tsis01-24B031638`.

Скриншоты подготовлены для загрузки в `docs/evidence/`, но пока не добавлены в GitHub.

После технических проверок необходимо завершить отчёт, AI Evidence, Reflection, ручное тестирование с другим человеком и финальный тег `v1.0`.

## Output used
Three language screenshots and 400 px evidence.

## Problems found
375 px and browser diagnostics still outstanding.

## Changes made
Deployment records updated; screenshots cropped.

## Verification sources
docs/evidence/hosted-*.png; commit 6b95b73789703bc4a2a6333a4b2faef52b014cf2.
