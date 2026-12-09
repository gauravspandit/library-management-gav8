from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 65536

DEFAULT_BOOKS = [
    {"id": "101", "name": "Python Basics", "status": "Available"},
    {"id": "102", "name": "Learn SQL", "status": "Available"},
    {"id": "103", "name": "Linux Basics", "status": "Available"},
]

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Library Management System</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f1f5f9;color:#17243a;font:16px system-ui,sans-serif}
main{max-width:960px;margin:48px auto;padding:0 20px}header{background:#17243a;color:#fff;padding:28px;border-radius:16px}h1{margin:0 0 8px;font-size:clamp(24px,5vw,36px)}header p{margin:0;color:#cbd5e1}section{background:#fff;border:1px solid #dbe3ed;border-radius:14px;padding:24px;margin-top:20px}h2{margin:0 0 18px;font-size:21px}form{display:flex;flex-wrap:wrap;gap:12px;align-items:end}label{display:grid;gap:6px;flex:1;min-width:130px;font-weight:600}input,button{font:inherit;padding:10px 12px;border-radius:8px}input{width:100%;border:1px solid #94a3b8}button{border:1px solid #244e9a;background:#244e9a;color:white;cursor:pointer}button.secondary{background:white;color:#244e9a}button:disabled{opacity:.45;cursor:not-allowed}button:focus-visible,input:focus-visible{outline:3px solid #60a5fa;outline-offset:2px}#message{min-height:24px;font-weight:600}#message.error{color:#b91c1c}.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse;text-align:left}th,td{padding:12px 8px;border-bottom:1px solid #e2e8f0}td button{margin:3px;font-size:14px}.muted{color:#475569;font-size:14px}
</style></head>
<body><main>
<header><h1>Library Management System</h1><p>Manage your books with Python and Flask.</p></header>
<section><h2>Add a book</h2><form id="add"><label>Book ID<input id="id" required maxlength="30"></label><label>Book name<input id="name" required maxlength="120"></label><button type="submit">Add book</button></form><p id="message" role="status" aria-live="polite"></p></section>
<section><h2>Book collection</h2><label>Search by ID or title<input id="search" type="search" placeholder="Search books"></label><p id="count"></p><div class="scroll"><table><thead><tr><th scope="col">ID</th><th scope="col">Title</th><th scope="col">Status</th><th scope="col">Actions</th></tr></thead><tbody id="rows"></tbody></table></div><p class="muted">Demo: your books are saved in this browser, not a shared database.</p></section>
</main><script>
const key = 'library-management-v1';
const $ = id => document.getElementById(id);
let books = [], busy = false;
function notify(text, error=false){$('message').textContent=text;$('message').className=error?'error':'';}
function render(){
 const q=$('search').value.trim().toLowerCase();
 const shown=books.filter(b=>b.id.toLowerCase().includes(q)||b.name.toLowerCase().includes(q));
 $('count').textContent=shown.length+' of '+books.length+' books';
 $('rows').replaceChildren();
 for(const b of shown){
  const tr=document.createElement('tr');
  for(const value of [b.id,b.name,b.status]){const td=document.createElement('td');td.textContent=value;tr.append(td);}
  const td=document.createElement('td');
  for(const action of [b.status==='Available'?'issue':'return','remove']){
   const btn=document.createElement('button');btn.type='button';btn.className='secondary';btn.textContent=action[0].toUpperCase()+action.slice(1);btn.disabled=busy||(action==='remove'&&b.status==='Issued');btn.onclick=()=>change(action,b.id);td.append(btn);
  }tr.append(td);$('rows').append(tr);
 }
 $('add').querySelector('button').disabled=busy;
}
function save(){try{localStorage.setItem(key,JSON.stringify(books));return true;}catch(e){return false;}}
async function change(action,id,name=''){
 if(busy)return;busy=true;render();
 try{
  const response=await fetch('/api/books',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action,id,name,books})});
  const data=await response.json();if(!response.ok)throw new Error(data.error||'Request failed');
  books=data.books;const saved=save();notify(data.message+(saved?'':' (Browser storage unavailable.)'));if(action==='add')$('add').reset();
 }catch(e){notify(e.message,true);}finally{busy=false;render();}
}
$('add').onsubmit=e=>{e.preventDefault();change('add',$('id').value.trim(),$('name').value.trim());};
$('search').oninput=render;
(async()=>{busy=true;render();try{
 const response=await fetch('/api/books');if(!response.ok)throw new Error('Unable to load books');const data=await response.json();
 let stored=null;try{stored=JSON.parse(localStorage.getItem(key));}catch(e){}
 books=Array.isArray(stored)&&stored.every(b=>b&&typeof b.id==='string'&&typeof b.name==='string'&&['Available','Issued'].includes(b.status))?stored:data.books;
 }catch(e){notify(e.message,true);}finally{busy=false;render();}})();
</script></body></html>"""


@app.get("/")
def home():
    return PAGE


@app.get("/api/books")
def initial_books():
    return jsonify(books=DEFAULT_BOOKS)


@app.post("/api/books")
def manage_books():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Invalid request."), 400
    items = data.get("books")
    action = data.get("action")
    book_id = data.get("id")
    name = data.get("name", "")
    if not isinstance(items, list) or len(items) > 200:
        return jsonify(error="Invalid book collection."), 400
    if not isinstance(book_id, str) or not book_id.strip() or len(book_id) > 30:
        return jsonify(error="Enter a valid book ID."), 400
    book_id = book_id.strip()
    collection = {}
    for b in items:
        if (not isinstance(b, dict) or not isinstance(b.get("id"), str)
                or not b["id"].strip() or len(b["id"]) > 30
                or not isinstance(b.get("name"), str) or not b["name"].strip()
                or len(b["name"]) > 120 or b.get("status") not in ("Available", "Issued")
                or b["id"] in collection):
            return jsonify(error="Invalid book record."), 400
        collection[b["id"]] = {k: b[k] for k in ("id", "name", "status")}
    if action == "add":
        if not isinstance(name, str) or not name.strip() or len(name) > 120:
            return jsonify(error="Enter a valid book name."), 400
        if book_id in collection:
            return jsonify(error="Book ID already exists."), 409
        if len(collection) >= 200:
            return jsonify(error="The demo supports up to 200 books."), 400
        collection[book_id] = {"id": book_id, "name": name.strip(), "status": "Available"}
        message = "Book added successfully."
    elif action in ("issue", "return", "remove"):
        if book_id not in collection:
            return jsonify(error="Book not found."), 404
        book = collection[book_id]
        if action == "issue":
            if book["status"] == "Issued":
                return jsonify(error="Book already issued."), 409
            book["status"] = "Issued"
            message = "Book issued successfully."
        elif action == "return":
            if book["status"] == "Available":
                return jsonify(error="Book is already available."), 409
            book["status"] = "Available"
            message = "Book returned successfully."
        else:
            if book["status"] == "Issued":
                return jsonify(error="Return the book before removing it."), 409
            del collection[book_id]
            message = "Book removed successfully."
    else:
        return jsonify(error="Unknown action."), 400
    return jsonify(books=list(collection.values()), message=message)


# Original terminal version remains available with python main.py.
def run_cli():
    # Library Book Management System

    books = {
        "101": {"name": "Python Basics", "status": "Available"},
        "102": {"name": "Learn SQL", "status": "Available"},
        "103": {"name": "Linux Basics", "status": "Available"}
    }

    while True:

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Remove Book")
        print("7. Exit")

        choice = input("Enter your choice: ")

        # Add Book
        if choice == "1":
            book_id = input("Enter Book ID: ")

            if book_id in books:
                print("Book ID already exists!")
            else:
                name = input("Enter Book Name: ")
                books[book_id] = {
                    "name": name,
                    "status": "Available"
                }
                print("Book added successfully!")

        # Display Books
        elif choice == "2":
            print("\n--- All Books ---")

            if not books:
                print("No books available.")

            for book_id, book in books.items():
                print(f"{book_id} | {book['name']} | {book['status']}")

        # Search Book
        elif choice == "3":
            book_id = input("Enter Book ID: ")

            if book_id in books:
                print("Book Name:", books[book_id]["name"])
                print("Status:", books[book_id]["status"])
            else:
                print("Book not found!")

        # Issue Book
        elif choice == "4":
            book_id = input("Enter Book ID: ")

            if book_id not in books:
                print("Book not found!")
            elif books[book_id]["status"] == "Issued":
                print("Book already issued!")
            else:
                books[book_id]["status"] = "Issued"
                print("Book issued successfully!")

        # Return Book
        elif choice == "5":
            book_id = input("Enter Book ID: ")

            if book_id not in books:
                print("Book not found!")
            elif books[book_id]["status"] == "Available":
                print("Book is already available!")
            else:
                books[book_id]["status"] = "Available"
                print("Book returned successfully!")

        # Remove Book
        elif choice == "6":
            book_id = input("Enter Book ID: ")

            if book_id not in books:
                print("Book not found!")
            elif books[book_id]["status"] == "Issued":
                print("Return the book before removing it!")
            else:
                del books[book_id]
                print("Book removed successfully!")

        # Exit
        elif choice == "7":
            print("Thank you for using the library!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    run_cli()
