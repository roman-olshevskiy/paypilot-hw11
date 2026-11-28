# Початкова перевірка L12

28.11.2026. Кіт: `5db4dd0`. Гілка: `codex/hw11-eval-framework`.

Образ `paypilot-hw11-eval` зібрано з Dockerfile кіта: Python 3.12.15, pytest 9.2.0.

Команда з кореня репозиторію:

```powershell
docker compose run --rm --entrypoint pytest eval tests -q --tb=short --junitxml=/course/solutions/evals/reports/initial-step-tests.xml
```

Результат: **19 failed / 1 passed**, exit code **1**, pytest elapsed **1.60 s**. Це очікуваний стан каркаса до реалізації кроків, а не результат перевірки якості агента. Первинний [JUnit](initial-step-tests.xml).

Локальна ігнорована `.env` задає шляхи до `paypilot-stand-shared` та `paypilot-hw10`; API-ключів у ній немає. Тести кроків не звертаються до стенду або моделі. Комітів, push і платних викликів не було.
