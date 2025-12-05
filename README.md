# pdf2md

## Описание

`pdf2md` - это утилита для конвертации PDF-файлов в формат Markdown. Приложение поддерживает как графический интерфейс (GUI), так и интерфейс командной строки (CLI).

## Установка

1.  Убедитесь, что у вас установлен Python 3.
2.  Установите системный пакет Tesseract OCR:
    -   Для Windows: Скачайте и установите Tesseract с [официального сайта](https://github.com/UB-Mannheim/tesseract/wiki). Убедитесь, что путь к Tesseract добавлен в переменную окружения PATH.
    -   Для macOS: `brew install tesseract tesseract-lang`
    -   Для Ubuntu/Debian: `sudo apt-get install tesseract-ocr tesseract-ocr-rus`
2.  Клонируйте репозиторий:
    ```bash
    git clone https://github.com/ваш-репозиторий/pdf2md.git
    cd pdf2md
    ```
4.  Установите необходимые зависимости (файл `requirements.txt` будет добавлен позже):
    ```bash
    pip install -r requirements.txt
    ```
5.  Установите дополнительные зависимости для улучшенного OCR:
    ```bash
    pip install ocrmypdf pytesseract
    ```
3.  Установите необходимые зависимости (файл `requirements.txt` будет добавлен позже):
    ```bash
    pip install -r requirements.txt
    ```

## Использование

### Графический интерфейс (GUI)

Для запуска приложения в режиме с графическим интерфейсом, выполните следующую команду без аргументов:

```bash
python -m pdf2md_tool.main
```

### Интерфейс командной строки (CLI)

#### Конвертация одного файла

```bash
python -m pdf2md_tool.main <путь_к_pdf_файлу>
```

Пример:
```bash
python -m pdf2md_tool.main documents/my_document.pdf
```

#### Пакетная обработка директории

Для конвертации всех PDF-файлов в указанной директории, используйте флаг `--dir`.

```bash
python -m pdf2md_tool.main <путь_к_директории> --dir
-   `--lang`: (Опционально) Код языка для OCR (например, 'eng', 'rus'). Используется только с движком 'docling'.
```

Пример:
```bash
python -m pdf2md_tool.main my_pdfs/ --dir
```

### Аргументы командной строки

-   `input_path`: (Обязательный для CLI) Путь к входному PDF-файлу или директории.
-   `-o`, `--out`: (Опционально) Путь к директории для сохранения сконвертированных Markdown файлов. По умолчанию, файлы сохраняются в текущую рабочую директорию.
-   `--engine`: (Опционально) Движок для конвертации. Доступные значения: `pymupdf` (по умолчанию) и `docling`.
-   `--dir`: (Опционально) Флаг для активации режима пакетной обработки директории.
-    c:\help1c\all_files\

-    python -m pdf2md_tool.main c:\help1c\all_files\ --dir