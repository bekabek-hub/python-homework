from abc import ABC, abstractmethod


class File(ABC):
    """Абстрактный класс файла."""

    @abstractmethod
    def open(self):
        """Открыть файл."""

    @abstractmethod
    def get_file_info(self):
        """Вывести информацию о файле."""


class TextFile(File):
    def open(self):
        print("Содержимое текста: Привет, это текстовый файл!")

    def get_file_info(self):
        print("Тип: текстовый файл (.txt)")


class ImageFile(File):
    def open(self):
        print("  /\\_/\\")
        print(" ( o.o )")
        print("  > ^ <")

    def get_file_info(self):
        print("Тип: изображение (.png)")


class AudioFile(File):
    def open(self):
        print("Воспроизведение аудио: ♪ ♫ ♪")

    def get_file_info(self):
        print("Тип: аудиофайл (.mp3)")


class VideoFile(File):
    def open(self):
        print("Воспроизведение видео: ▶ 00:00 / 03:25")

    def get_file_info(self):
        print("Тип: видеофайл (.mp4)")


files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile()
]

for file in files:
    file.open()
    file.get_file_info()
    print()

# попытка создать объект абстрактного класса File
try:
    file = File()
except TypeError as error:
    print(f"Ошибка: {error}")


# ArchiveFile реализует только open(), поэтому остаётся абстрактным
class ArchiveFile(File):
    def open(self):
        print("Открытие архива")


try:
    archive = ArchiveFile()
except TypeError as error:
    print(f"Ошибка: {error}")

# Почему Python не позволяет создать объект:
# в классе File есть абстрактные методы open() и get_file_info().
# Пока наследник не реализует ВСЕ абстрактные методы, он тоже считается
# абстрактным, и создать его объект нельзя.
