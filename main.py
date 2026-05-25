from storage import load_books, add_book, delete_book
from stats import average_rating, stats_by_author
from models import Book

def main():
    while True:
        print("\n1.Добавить книгу")
        print("2.Показать все книги")
        print("3.Показать среднюю оценку")
        print("4.Статистика по авторам")
        print("5.Удалить книгу")
        print("6.Выход")
        choice = input("выберите действие: ")

        if choice == "1":
            author = input("автор: ")
            title = input("название: ")
            rating = int(input("оценка (1-5): "))
            date_read = input("дата прочтения (ГГГГ-ММ-ДД): ")
            book = Book(author, title, rating, date_read)
            if add_book(book):
                print("книга добавлена")
            else:
                print("такая книга уже есть")

        elif choice == "2":
            books = load_books()
            for i, b in enumerate(books):
                print(f"{i}. {b.author} — {b.title} (оценка {b.rating})")

        elif choice == "3":
            books = load_books()
            print(f"средняя оценка: {average_rating(books):.2f}")

        elif choice == "4":
            books = load_books()
            for author, avg in stats_by_author(books).items():
                print(f"{author}: {avg:.2f}")

        elif choice == "5":
            books = load_books()
            for i, b in enumerate(books):
                print(f"{i}. {b.author} — {b.title}")
            idx = int(input("номер книги для удаления: "))
            deleted = delete_book(idx)
            if deleted:
                print(f"удалена: {deleted.author} — {deleted.title}")

        elif choice == "6":
            break

if __name__ == "__main__":
    main()