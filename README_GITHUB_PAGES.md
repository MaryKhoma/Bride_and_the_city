# Dasha in the City

Мобильная веб-версия игры «Своя игра» в стиле Sex and the City.

## Что уже готово

- Основной сайт для GitHub Pages лежит в папке `docs/`
- Главная страница: `docs/index.html`
- Резервная страница: `docs/404.html`
- Файл `.nojekyll` добавлен, чтобы GitHub Pages отдавал сайт без лишней обработки

## Как опубликовать через GitHub Pages

1. Создай пустой репозиторий на GitHub с именем `Bride_and_the_city`
2. Загрузи содержимое этой папки в репозиторий
3. Открой GitHub: `Settings -> Pages`
4. В разделе `Build and deployment` выбери:
   - `Source`: `Deploy from a branch`
   - `Branch`: `main`
   - `Folder`: `/docs`
5. Нажми `Save`
6. После публикации сайт будет доступен по адресу:
   `https://MaryKhoma.github.io/Bride_and_the_city/`

## Команды для первого пуша

```bash
git init
git add .
git commit -m "Add Jeopardy web app"
git branch -M main
git remote add origin git@github.com:MaryKhoma/Bride_and_the_city.git
git push -u origin main
```

Если используешь HTTPS вместо SSH:

```bash
git remote add origin https://github.com/MaryKhoma/Bride_and_the_city.git
git push -u origin main
```
