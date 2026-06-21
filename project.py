from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func
from sqlalchemy.orm import declarative_base, sessionmaker, relationship


engine = create_engine("sqlite:///library.db", echo=True)


print(engine)

Base = declarative_base()



class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    birth_year = Column(Integer)

    books = relationship("Book", back_populates="author")

    def __repr__(self):
        return f"Author(id={self.id}, name='{self.name}', birth_year={self.birth_year})"



class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    year = Column(Integer)
    author_id = Column(Integer, ForeignKey("authors.id"))

    author = relationship("Author", back_populates="books")

    def __repr__(self):
        return f"Book(id={self.id}, title='{self.title}', year={self.year}, author_id={self.author_id})"



Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


session.query(Book).delete()
session.query(Author).delete()
session.commit()


author1 = Author(name="Лев Толстой", birth_year=1828)
author2 = Author(name="Фёдор Достоевский", birth_year=1821)
author3 = Author(name="Джордж Оруэлл", birth_year=1903)

session.add_all([author1, author2, author3])
session.commit()


book1 = Book(title="Война и мир", year=1869, author_id=author1.id)
book2 = Book(title="Анна Каренина", year=1877, author_id=author1.id)
book3 = Book(title="Преступление и наказание", year=1866, author_id=author2.id)
book4 = Book(title="1984", year=1949, author_id=author3.id)
book5 = Book(title="451 градус по Фаренгейту", year=1953, author_id=author3.id)

session.add_all([book1, book2, book3, book4, book5])
session.commit()


print("\nИмена всех авторов:")
authors = session.query(Author).all()
for author in authors:
    print(author.name)


print("\nИзменение имени автора:")
author_to_update = session.query(Author).filter_by(name="Джордж Оруэлл").first()
if author_to_update:
    author_to_update.name = "George Orwell"
    session.commit()
    print("Имя автора изменено на George Orwell")


print("\nУдаление одной книги:")
book_to_delete = session.query(Book).filter_by(title="1984").first()
if book_to_delete:
    session.delete(book_to_delete)
    session.commit()
    print(f"Книга '{book_to_delete.title}' удалена")


print("\nВсе книги, отсортированные по году от новых к старым:")
books_by_year = session.query(Book).order_by(Book.year.desc()).all()
for book in books_by_year:
    print(f"{book.title} — {book.year}")


print("\nКниги, изданные после 1950 года:")
books_after_1950 = session.query(Book).filter(Book.year > 1950).all()
if books_after_1950:
    for book in books_after_1950:
        print(f"{book.title} — {book.year}")
else:
    print("Книг после 1950 года не найдено")


print("\nАвтор по конкретному имени:")
found_author = session.query(Author).filter_by(name="Лев Толстой").first()
if found_author:
    print(found_author)
else:
    print("Автор не найден")


print("\nКоличество книг:")
book_count = session.query(func.count(Book.id)).scalar()
print(book_count)


print("\nПервые 3 книги в алфавитном порядке:")
first_three_books = session.query(Book).order_by(Book.title.asc()).limit(3).all()
for book in first_three_books:
    print(f"{book.title} — {book.year}")

session.close()
