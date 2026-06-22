from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine('sqlite:///library.db', echo=True)
print(engine)

Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    birth_year = Column(Integer)

class Book(Base):
    __tablename__ = 'books'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    year = Column(Integer)
    author_id = Column(Integer, ForeignKey('authors.id'))

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

author1 = Author(name="Федор Достоевский", birth_year=1821)
author2 = Author(name="Лев Толстой", birth_year=1828)
author3 = Author(name="Рэй Брэдбери", birth_year=1920)

session.add_all([author1, author2, author3])
session.commit()

book1 = Book(title="Преступление и наказание", year=1866, author_id=author1.id)
book2 = Book(title="Братья Карамазовы", year=1880, author_id=author1.id)
book3 = Book(title="Война и мир", year=1869, author_id=author2.id)
book4 = Book(title="Анна Каренина", year=1877, author_id=author2.id)
book5 = Book(title="451 градус по Фаренгейту", year=1953, author_id=author3.id)

session.add_all([book1, book2, book3, book4, book5])
session.commit()

print("\nВсе авторы")
authors = session.query(Author).all()
for author in authors:
    print(author.name)

author_to_update = session.query(Author).filter(Author.name == "Федор Достоевский").first()
if author_to_update:
    author_to_update.name = "Федор Михайлович Достоевский"
    session.commit()
    print(f"\nАвтор переименован: {author_to_update.name}")

book_to_delete = session.query(Book).filter(Book.title == "Братья Карамазовы").first()
if book_to_delete:
    session.delete(book_to_delete)
    session.commit()
    print(f"Книга удалена: {book_to_delete.title}")

print("\nКниги от новых к старым")
books_sorted = session.query(Book).order_by(Book.year.desc()).all()
for book in books_sorted:
    print(f"{book.title} - {book.year}")

print("\nКниги после 1950 года")
books_after_1950 = session.query(Book).filter(Book.year > 1950).all()
if books_after_1950:
    for book in books_after_1950:
        print(f"{book.title} - {book.year}")
else:
    print("Книг, изданных после 1950 года, не найдено")

print("\nПоиск автора")
author_search = session.query(Author).filter(Author.name == "Лев Толстой").first()
if author_search:
    print(f"Найден: {author_search.name}, год рождения: {author_search.birth_year}")
else:
    print("Автор не найден")

print("\nКоличество книг")
books_count = session.query(func.count(Book.id)).scalar()
print(f"Всего книг в библиотеке: {books_count}")

print("\nПервые 3 книги по алфавиту")
first_three_books = session.query(Book).order_by(Book.title).limit(3).all()
for book in first_three_books:
    print(book.title)

session.close()