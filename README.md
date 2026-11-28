# ДЗ11 · Відтворюваний eval-контур

[Матеріали для здачі](SUBMISSION.md). Робочий комплект: [Eval Framework + ADR](eval-framework.md). Джерело: [кіт L12](https://github.com/TarasFedorenkoFTV/paypilot-l12-eval), початковий коміт `5db4dd0`; [оригінальний README](sources/L12-README.md).

## Запуск

Потрібні Docker, запущений стенд зі справжньою моделлю та тести L11 із ДЗ10. Локальна `.env` не комітиться:

```dotenv
STAND_DIR=../paypilot-stand-shared
L11_DIR=../paypilot-hw10
```

З кореня цього репозиторію:

```powershell
docker compose run --rm eval --dry-run
docker compose run --rm --entrypoint pytest eval tests -q
docker compose run --rm eval
```

Остання команда платна: запускає щоденний набір і два каталоги unit-тестів. Ненульовий exit code означає червоні або пропущені перевірки; не маскуємо відомі падіння набору. Dry-run не викликає модель.

Модель у цій роботі: прямий Anthropic `claude-haiku-5-5`; `compose.anthropic.yml` задає її для стенду без редагування його файлів. Із папки стенду:

```powershell
docker compose -f docker-compose.yml -f ../paypilot-hw11/compose.anthropic.yml up -d stand
# Незмінний base.v4 з ДЗ10:
docker compose -f docker-compose.yml -f ../paypilot-hw11/compose.anthropic.yml -f ../paypilot-hw11/compose.v4.yml up -d stand
# Назад до base.v1, зберігаючи Anthropic:
docker compose -f docker-compose.yml -f ../paypilot-hw11/compose.anthropic.yml up -d stand
```

Оригінальні набори та промпти не редагуються. Прогони скидають дані стенду: паралельно ним не користуватися. [Читабельний звіт про тести й прогони](reports/test-report.html) · [Доказ чистого клону](reports/clean-clone-check.json). Обов’язкові прогони й білінг завершені; звіт і три ADR підготовлені для фінального рев’ю.
