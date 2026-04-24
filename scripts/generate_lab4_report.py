from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / "report"
RTF_PATH = REPORT_DIR / "lab4_report.rtf"
DOC_PATH = REPORT_DIR / "lab4_report.doc"


def rtf_escape(text: str) -> str:
    """Escapes plain Unicode text for safe insertion into an RTF document."""
    escaped: list[str] = []
    for char in text:
        if char in {"\\", "{", "}"}:
            escaped.append("\\" + char)
        elif char == "\n":
            escaped.append("\\line ")
        elif ord(char) > 127:
            code = ord(char)
            if code > 32767:
                code -= 65536
            escaped.append(f"\\u{code}?")
        else:
            escaped.append(char)
    return "".join(escaped)


def paragraph(
    text: str = "",
    *,
    align: str = "ql",
    font: int = 0,
    size: int = 28,
    bold: bool = False,
    italic: bool = False,
    before: int = 0,
    after: int = 160,
    left: int = 0,
    right: int = 0,
    first_line: int = 0,
    boxed: bool = False,
) -> str:
    """Builds one formatted paragraph."""
    prefix = [
        "\\pard",
        f"\\{align}",
        f"\\sb{before}",
        f"\\sa{after}",
        f"\\li{left}",
        f"\\ri{right}",
        f"\\fi{first_line}",
        f"\\f{font}",
        f"\\fs{size}",
    ]
    if boxed:
        prefix.extend(["\\box", "\\brdrs", "\\brdrw15", "\\brsp30"])
    if bold:
        prefix.append("\\b")
    if italic:
        prefix.append("\\i")

    suffix = []
    if italic:
        suffix.append("\\i0")
    if bold:
        suffix.append("\\b0")

    return "".join(prefix) + " " + rtf_escape(text) + "".join(suffix) + "\\par\n"


def code_block(title: str, code: str) -> str:
    """Builds a titled monospace code block."""
    block = []
    block.append(paragraph(title, bold=True, size=24, after=120))
    block.append(
        paragraph(
            code.rstrip(),
            font=1,
            size=18,
            left=420,
            right=240,
            after=180,
            boxed=True,
        )
    )
    return "".join(block)


def page_break() -> str:
    """Returns an explicit page break."""
    return "\\page\n"


def build_report() -> str:
    """Builds the full report text in RTF format."""
    comic_plugin_code = """public final class ComicBookPlugin implements MediaPlugin {
    @Override
    public String pluginId() {
        return "comic-book-plugin";
    }

    @Override
    public String pluginName() {
        return "Comic Book Plugin";
    }

    @Override
    public void register(MediaCatalog.Builder builder) {
        builder.addDescriptor(
                new ItemDescriptor(
                        "comicBook",
                        "Comic Book",
                        ComicBook::new,
                        MediaCatalog.mergeProperties(
                                MediaCatalog.printedProperties(),
                                List.of(
                                        PropertyDefinition.of("series", "Series", ValueCodecs.STRING,
                                                ComicBook::getSeries, ComicBook::setSeries),
                                        PropertyDefinition.of("illustrator", "Illustrator", ValueCodecs.STRING,
                                                ComicBook::getIllustrator, ComicBook::setIllustrator),
                                        PropertyDefinition.of("collectorEdition", "Collector edition", ValueCodecs.BOOLEAN,
                                                ComicBook::isCollectorEdition, ComicBook::setCollectorEdition)
                                )
                        )
                )
        );
    }
}"""

    comic_book_code = """public final class ComicBook extends PrintedItem {
    private String series = "";
    private String illustrator = "";
    private boolean collectorEdition;

    public String getSeries() {
        return series;
    }

    public void setSeries(String series) {
        this.series = Objects.requireNonNull(series);
    }

    public String getIllustrator() {
        return illustrator;
    }

    public void setIllustrator(String illustrator) {
        this.illustrator = Objects.requireNonNull(illustrator);
    }

    public boolean isCollectorEdition() {
        return collectorEdition;
    }

    public void setCollectorEdition(boolean collectorEdition) {
        this.collectorEdition = collectorEdition;
    }

    @Override
    public String typeId() {
        return "comicBook";
    }
}"""

    parts = [
        r"{\rtf1\ansi\ansicpg1251\deff0",
        r"{\fonttbl{\f0 Times New Roman;}{\f1 Courier New;}}",
        r"\paperw11907\paperh16840\margl1700\margr1134\margt1134\margb1134",
        "\n",
        paragraph(
            "УО «Белорусский государственный университет информатики и радиоэлектроники»\nКафедра ПОИТ",
            align="qc",
            size=28,
            after=220,
        ),
        paragraph("", after=520),
        paragraph("", after=520),
        paragraph(
            "Отчет по лабораторной работе №4",
            align="qc",
            size=30,
            bold=True,
            after=120,
        ),
        paragraph(
            "по предмету\n«Объектно-ориентированные технологии программирования и стандарты проектирования»",
            align="qc",
            size=28,
            after=120,
        ),
        paragraph(
            "Тема: «Плагины - иерархия»",
            align="qc",
            size=28,
            bold=True,
            after=240,
        ),
        paragraph("", after=1600),
        paragraph("", after=1600),
        paragraph("", after=1600),
        paragraph(
            "Выполнил:\nЕпанчинцев А. А.\nгр. 451003\n\nПроверил:\nТерешкова К.Д.",
            align="ql",
            size=28,
            left=5200,
            after=0,
        ),
        paragraph("", after=1600),
        paragraph("", after=1600),
        paragraph("Минск 2026", align="qc", size=28, after=0),
        page_break(),
        paragraph("1. Цель работы", bold=True, size=28, after=120),
        paragraph(
            "Изучить расширение объектной иерархии приложения с помощью динамической загрузки модулей и "
            "реализовать подключение нового класса без изменения логики пользовательского интерфейса и сериализации.",
            first_line=420,
        ),
        paragraph("2. Постановка задачи", bold=True, size=28, after=120),
        paragraph(
            "На основе лабораторной работы №3 необходимо расширить приложение Media Library внешним плагином, "
            "который добавляет новый класс в иерархию предметной области, функции работы с ним и элементы "
            "интерфейса для его создания, редактирования и сохранения. В данной работе выполнен вариант на 8 баллов: "
            "реализована загрузка плагина из отдельной папки без цифровой подписи модуля.",
            first_line=420,
        ),
        paragraph("3. Краткая характеристика разработанного приложения", bold=True, size=28, after=120),
        paragraph(
            "Базовая программа представляет собой настольное Swing-приложение для ведения медиатеки. "
            "В исходной версии были реализованы классы MediaItem, PrintedItem, DigitalItem, Book, Magazine, "
            "EBook и AudioBook, а также сохранение коллекции в BSON-файл.",
            first_line=420,
        ),
        paragraph(
            "Для лабораторной работы №4 создан отдельный модуль plugins/comic-book-plugin. Он добавляет новый "
            "тип ComicBook, который наследуется от PrintedItem и имеет три дополнительных свойства: series, "
            "illustrator и collectorEdition.",
            first_line=420,
        ),
        paragraph(
            "После сборки плагин помещается в каталог plugins в виде JAR-файла comic-book-plugin.jar. "
            "При запуске основное приложение автоматически загружает этот файл, регистрирует новый тип и "
            "делает его доступным в интерфейсе без ручного изменения окон, таблиц и логики сериализации.",
            first_line=420,
        ),
        paragraph("4. Организация механизма плагинов", bold=True, size=28, before=120, after=120),
        paragraph(
            "1. В главном классе Main задан константный путь Path.of(\"plugins\"), указывающий каталог с внешними модулями.",
            first_line=420,
        ),
        paragraph(
            "2. Базовые типы регистрируются через MediaCatalog.Builder, после чего к ним могут добавляться дескрипторы из плагинов.",
            first_line=420,
        ),
        paragraph(
            "3. Класс PluginLoader рекурсивно ищет в папке plugins все JAR-файлы, создает URLClassLoader и "
            "через ServiceLoader находит реализации интерфейса MediaPlugin.",
            first_line=420,
        ),
        paragraph(
            "4. Каждый найденный плагин передает в MediaCatalog.Builder новый ItemDescriptor. "
            "В дескрипторе указываются typeId, отображаемое имя, фабрика создания объекта и список дополнительных свойств.",
            first_line=420,
        ),
        paragraph(
            "5. Так как интерфейс Swing и сериализатор BSON построены на дескрипторах, новый класс сразу "
            "становится доступным в форме добавления, форме редактирования, таблице деталей и механизме сохранения.",
            first_line=420,
        ),
        paragraph(
            "В загрузчике предусмотрена базовая защита от ошибок: при дублировании typeId или некорректной регистрации "
            "плагин не добавляется в каталог, а приложение продолжает работу с уже доступными типами.",
            first_line=420,
        ),
        page_break(),
        paragraph("5. Основной фрагмент кода плагина: регистрация нового типа", bold=True, size=28, after=120),
        paragraph(
            "Наиболее важная часть плагина — реализация интерфейса MediaPlugin. В методе register создается "
            "дескриптор нового типа и описываются все свойства, которые должны автоматически появиться в интерфейсе и BSON-представлении.",
            first_line=420,
        ),
        code_block("Листинг 1 — регистрация класса ComicBook в плагине", comic_plugin_code),
        paragraph(
            "Таким образом, базовое приложение не знает заранее о существовании класса ComicBook. "
            "Оно получает всю необходимую информацию из дескриптора, зарегистрированного плагином во время запуска.",
            first_line=420,
        ),
        page_break(),
        paragraph("6. Новый класс иерархии, добавляемый плагином", bold=True, size=28, after=120),
        paragraph(
            "Плагин содержит и собственный доменный класс. Он наследует общие свойства печатного издания "
            "из базовой иерархии и добавляет специализированные поля комикса.",
            first_line=420,
        ),
        code_block("Листинг 2 — класс ComicBook, расширяющий иерархию", comic_book_code),
        paragraph(
            "Наличие метода typeId обеспечивает соответствие между объектом, зарегистрированным дескриптором, "
            "и фактическим экземпляром класса во время создания, отображения и чтения из BSON-файла.",
            first_line=420,
        ),
        page_break(),
        paragraph("7. Результат работы программы", bold=True, size=28, after=120),
        paragraph(
            "После сборки основного проекта и выполнения скрипта plugins/build-plugins.sh приложение находит "
            "собранный JAR-файл, загружает плагин Comic Book Plugin и добавляет новый тип Comic Book в список доступных элементов.",
            first_line=420,
        ),
        paragraph(
            "В окне программы пользователь может создать объект Comic Book, заполнить как общие поля PrintedItem, "
            "так и новые поля плагина, после чего сохранить коллекцию в BSON и затем снова загрузить ее без потери данных.",
            first_line=420,
        ),
        paragraph(
            "Ниже оставлено место для вставки скриншота главного окна программы с загруженным плагином.",
            first_line=420,
        ),
        paragraph(
            "[ Место для скриншота интерфейса приложения\n  с добавленным типом Comic Book ]",
            align="qc",
            size=28,
            before=120,
            after=3400,
            left=700,
            right=700,
            boxed=True,
        ),
        paragraph("Рисунок 1 — Главное окно приложения после загрузки плагина", align="qc", italic=True, size=24, after=0),
        page_break(),
        paragraph("8. Ответы на контрольные вопросы", bold=True, size=28, after=120),
        paragraph(
            "1. Динамическая загрузка модулей нужна для расширения иерархии приложения без перекомпиляции и "
            "без изменения исходного кода базовой программы.",
            first_line=420,
        ),
        paragraph(
            "2. Поиск и загрузка плагинов выполняются сканированием папки plugins, созданием URLClassLoader "
            "и использованием ServiceLoader для поиска реализаций MediaPlugin.",
            first_line=420,
        ),
        paragraph(
            "3. Базовая программа понимает, что был добавлен новый класс, когда плагин регистрирует новый "
            "ItemDescriptor. Именно дескриптор описывает тип, фабрику создания объекта и список свойств для интерфейса.",
            first_line=420,
        ),
        paragraph(
            "4. Если класс, расширяющий иерархию, не реализует обязательные абстрактные методы базового класса, "
            "то плагин не скомпилируется. Если ошибка возникнет уже при регистрации, загрузчик должен отклонить такой плагин и сообщить о проблеме.",
            first_line=420,
        ),
        paragraph(
            "5. Без динамической загрузки пришлось бы изменять код базового приложения: регистрировать новый тип в каталоге, "
            "пересобирать проект и часто править пользовательский интерфейс вручную.",
            first_line=420,
        ),
        paragraph(
            "6. Для проверки подлинности модуля приложение может использовать электронную подпись, проверку хеша и "
            "даты активации до подключения JAR-файла. В варианте на 8 баллов этот механизм не реализовывался.",
            first_line=420,
        ),
        paragraph(
            "7. Корректный плагин должен содержать новый класс предметной области, класс-расширение, реализующий "
            "MediaPlugin, код регистрации ItemDescriptor, файл META-INF/services/app.plugin.MediaPlugin и собранный JAR-файл.",
            first_line=420,
        ),
        paragraph("9. Заключение", bold=True, size=28, before=120, after=120),
        paragraph(
            "В ходе лабораторной работы была реализована поддержка плагинов для расширения иерархии классов "
            "в приложении Media Library. Создан внешний модуль comic-book-plugin, который добавляет новый тип "
            "ComicBook и автоматически встраивается в интерфейс и механизм сериализации. Цель работы достигнута: "
            "расширение функциональности выполняется путем динамической загрузки плагина из отдельной папки проекта.",
            first_line=420,
            after=0,
        ),
        "}",
    ]
    return "".join(parts)


def main() -> None:
    """Generates the RTF report and converts it to DOC format."""
    REPORT_DIR.mkdir(exist_ok=True)
    RTF_PATH.write_text(build_report(), encoding="utf-8")
    subprocess.run(
        ["textutil", "-convert", "doc", str(RTF_PATH), "-output", str(DOC_PATH)],
        check=True,
    )


if __name__ == "__main__":
    main()
