from fastapi import FastAPI, Body
import uvicorn

app = FastAPI()

books_list= [
    {"title": "title One", 'author': 'author One', 'category': 'science'},
    {"title": "title Two", 'author': 'author Two', 'category': 'maths'},
    {"title": "title Three", 'author': 'author Three', 'category': 'science'},
    {"title": "title Four", 'author': 'author One', 'category': 'maths'},
    {"title": "title Five", 'author': 'author Five', 'category': 'history'},
    {"title": "title Six", 'author': 'author Six', 'category': 'science'},
]

@app.get("/books")
async def read_all_books():
    return books_list

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in books_list:
        if book.get('title').casefold() == book_title.casefold():
            return book
        
@app.get("/books/")
async def read_category_by_query(category: str):
    books_by_category = []
    for book in books_list:
        if book.get('category').casefold() == category.casefold():
            books_by_category.append(book)
    return books_by_category

@app.get("/books/byauthor/")
async def get_book_by_author_query(author_name: str):
    books_by_author = []
    for book in books_list:
        if book.get("author").casefold() == author_name.casefold():
            books_by_author.append(book)
    return books_by_author

@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    books_by_author_category = []
    for book in books_list:
        if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
            books_by_author_category.append(book)
    return books_by_author_category

@app.get("/books/byauthor/{author}/")
async def read_author_by_path(author_name: str):
    books_by_author = []
    for book in books_list:
        if book.get('author').casefold() == author_name.casefold():
            books_by_author.append(book)
    return books_by_author

@app.post("/books/create_book")
async def create_book(new_book= Body()):
    books_list.append(new_book)

@app.put("/books/update_book")
async def update_book(updated_book= Body()):
    for idx in range(len(books_list)):
        if books_list[idx].get("title").casefold() == updated_book.get("title").casefold():
            books_list[idx] = updated_book

@app.delete("/books/delete_book/{delete_book}")
async def delete_book(book_title: str):
    for idx in range(len(books_list)):
        if books_list[idx].get("title").casefold() == book_title.casefold():
            books_list.pop(idx)
            break

if __name__ == "__main__":
    uvicorn.run("books:app", host="127.0.0.1", port=8000, reload=True)
   