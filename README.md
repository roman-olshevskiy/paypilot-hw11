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

## Перевірені залежності

| Репозиторій | Коміт під час вимірювання | Використання |
| --- | --- | --- |
| [paypilot-stand-shared](https://github.com/sergeytkachenko/paypilot-stand-shared) | `74f1995ca8e8e64e4526e374535c2c4e71a2bde1` | Живий стенд і доменні engines. |
| [paypilot-hw10](https://github.com/roman-olshevskiy/paypilot-hw10) | `fb90dde3a4987164560ceee363ce701c5a8aa33e` | tests/manual, tests/generated та agent-prompt/base.v4.md. |

Для повторення виміру потрібні саме ці ревізії. Залежності монтуються read-only; їх оновлення означає інші умови запуску.

## Чистий клон

Історичний прогін виконано на `497b1c4`; його код збігається з поточним. Команди для перевіреної ревізії (обрати нову порожню папку):

```powershell
git clone --branch codex/hw11-eval-framework --single-branch https://github.com/roman-olshevskiy/paypilot-hw11.git D:/neoversity/paypilot-hw11-clean
cd D:/neoversity/paypilot-hw11-clean
git checkout --detach 497b1c4a730fa3f47731bc6a924f487d9be25661
$env:STAND_DIR='../paypilot-stand-shared'
$env:L11_DIR='../paypilot-hw10'
docker compose run --rm eval --dry-run
docker compose run --rm --entrypoint pytest eval tests -q
docker compose run --rm eval
# exit 1: є червоні перевірки
docker compose run --rm eval --compare reports/run-20261128T193621Z.json reports/run-20261128T193912Z.json
```

Стенд із ключем Anthropic має працювати окремо. Його початкова конфігурація та шляхи залежностей — передумови запуску; команда контуру не налаштовує облікові записи й не клонує залежності. Повний eval платний.
