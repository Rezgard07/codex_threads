# Codex Threads

Комплексное практическое задание

## Возможности

- Инкапсуляция через Thread
- Наследование через Spell и Artifact
- Полиморфизм через cast()
- Абстракция через ABC и Protocol
- Unit-тесты
- Coverage
- Mock
- GitHub Actions CI/CD

## Запуск

python src/main.py

## Тестирование

pytest tests/

coverage run -m pytest tests/
coverage report -m

## HTML отчет

pytest --html=report.html --self-contained-html