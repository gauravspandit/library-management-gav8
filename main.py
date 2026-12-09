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
<meta name="description" content="A Python Flask library management demo. Organize, search, issue and return books.">
<title>LibraryDesk | Library Management System</title>
<style>
:root{color-scheme:light;--bg:#f5f7fb;--surface:#fff;--ink:#18243c;--muted:#59677b;--line:#dce3ed;--primary:#2459b8;--soft:#edf3ff;--green:#176b48;--green-bg:#e5f6ec;--amber:#92500b;--amber-bg:#fff1d9;--red:#a52c38;--shadow:0 8px 28px #162b4b08}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}button,input,select{font:inherit}button{cursor:pointer}button:disabled{opacity:.48;cursor:not-allowed}button:focus-visible,input:focus-visible,select:focus-visible,a:focus-visible{outline:3px solid #6899ed;outline-offset:3px}a{color:var(--primary)}.wrap{max-width:1160px;margin:auto;padding:0 24px}.top{background:var(--surface);border-bottom:1px solid var(--line)}.top .wrap{height:74px;display:flex;align-items:center;justify-content:space-between;gap:12px}.brand{display:flex;align-items:center;gap:12px;font-weight:750;letter-spacing:-.4px;font-size:20px}.logo{width:39px;height:39px;border-radius:11px;display:grid;place-items:center;background:#2459b8;color:white}.logo svg{width:23px;height:23px}.tag{color:var(--muted);font-size:12px;font-weight:600}.theme{background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:9px;padding:9px 12px}.hero{margin:32px 0 22px;background:linear-gradient(115deg,#162d56,#2459a7);color:white;border-radius:20px;padding:32px;position:relative;overflow:hidden}.hero:after{content:"";position:absolute;right:-65px;top:-115px;width:330px;height:330px;border:35px solid #ffffff0b;border-radius:50%;pointer-events:none}.eyebrow{text-transform:uppercase;letter-spacing:1.8px;font-size:11px;font-weight:750;color:#c3dafd;margin:0 0 9px}.hero h1{font-size:clamp(27px,4vw,40px);line-height:1.16;letter-spacing:-1.3px;margin:0 0 12px}.hero p:last-child{margin:0;color:#e1eafa;max-width:620px}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:22px}.stat{background:var(--surface);padding:20px;border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow)}.stat span{display:block;color:var(--muted);font-weight:600;font-size:13px}.stat strong{display:block;font-size:32px;letter-spacing:-1px;margin:4px 0 0;font-variant-numeric:tabular-nums}.stat:nth-child(2) strong{color:var(--green)}.stat:nth-child(3) strong{color:var(--amber)}.panel{background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:24px;margin:0 0 20px}h2{font-size:20px;letter-spacing:-.35px;margin:0 0 5px}.hint{color:var(--muted);margin:0 0 20px;font-size:13px}form,.filters{display:flex;flex-wrap:wrap;gap:14px;align-items:end}label{display:grid;gap:7px;flex:1;min-width:145px;font-weight:650;font-size:13px}input,select{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:9px;padding:11px 12px;min-width:0;width:100%;height:44px}input::placeholder{color:var(--muted)}#name-label{flex:2}.primary,.secondary,.danger{border-radius:9px;padding:10px 15px;font-weight:650;border:1px solid transparent;transition:background .15s,transform .15s}.primary{background:var(--primary);color:white;height:44px}.secondary{background:var(--soft);color:var(--primary)}.danger{background:var(--surface);border-color:var(--line);color:var(--red)}button:hover:not(:disabled){filter:brightness(.96)}#message{margin:12px 0 0;font-size:13px;font-weight:650;color:var(--green);min-height:20px;overflow-wrap:anywhere}#message.error{color:var(--red)}.panel-head{display:flex;align-items:start;justify-content:space-between;gap:16px}.panel-head .hint{margin-bottom:18px}.filters label:first-child{flex:3}.filters label:last-child{flex:1}.count{font-size:13px;color:var(--muted);margin:16px 0 10px}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:560px;text-align:left}th{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.7px;background:var(--bg);padding:12px}td{padding:13px 12px;border-bottom:1px solid var(--line);vertical-align:middle;overflow-wrap:anywhere}td:first-child{font-variant-numeric:tabular-nums;color:var(--muted);max-width:110px}td:nth-child(2){font-weight:650;max-width:300px}.actions{display:flex;gap:6px;flex-wrap:wrap}.actions button{font-size:12px;padding:7px 10px}.status{display:inline-block;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap}.available{background:var(--green-bg);color:var(--green)}.issued{background:var(--amber-bg);color:var(--amber)}.empty{text-align:center;color:var(--muted);padding:32px!important}.foot{font-size:12px;color:var(--muted);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:4px 0 30px}.dark{color-scheme:dark;--bg:#0d1422;--surface:#172235;--ink:#e7eef9;--muted:#a5b4cb;--line:#34435a;--primary:#84afff;--soft:#233654;--green:#83dfad;--green-bg:#203e33;--amber:#ffd08a;--amber-bg:#4b3620;--red:#ffa6ad;--shadow:none}.dark .primary{color:#101a2b}.dark .hero{background:linear-gradient(115deg,#1d355c,#254d83)}@media(max-width:620px){.wrap{padding:0 14px}.hero{padding:23px;margin-top:20px}.stats{gap:8px}.stat{padding:12px}.stat span{font-size:11px}.stat strong{font-size:25px}.panel{padding:16px}.tag{display:none}.primary{width:100%}form label,.filters label{min-width:100%}.brand{font-size:18px}.theme{font-size:12px}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head>
<body>
<nav class="top" aria-label="Application"><div class="wrap"><div class="brand"><span class="logo" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M12 5C9 3 5 3 2 4v15c3-1 7-1 10 1 3-2 7-2 10-1V4c-3-1-7-1-10 1Zm0 0v15"/></svg></span>LibraryDesk <span class="tag">/ Management</span></div><button type="button" id="theme" class="theme" aria-pressed="false">Dark mode</button></div></nav>
<main class="wrap">
<header class="hero"><p class="eyebrow">Library workspace</p><h1>Library Management System</h1><p>Manage your collection, track issued books and find titles instantly in one place.</p></header>
<div class="stats" aria-label="Collection summary"><div class="stat"><span>Total books</span><strong id="total">0</strong></div><div class="stat"><span>Available</span><strong id="available">0</strong></div><div class="stat"><span>Issued</span><strong id="issued">0</strong></div></div>
<section class="panel" aria-labelledby="add-title"><h2 id="add-title">Add a book</h2><p class="hint">Enter a unique book ID and title to expand your collection.</p><form id="add"><label>Book ID<input id="id" required maxlength="30" placeholder="e.g. 104"></label><label id="name-label">Book title<input id="name" required maxlength="120" placeholder="e.g. Introduction to Python"></label><button type="submit" class="primary">+ Add book</button></form><p id="message" role="status" aria-live="polite"></p></section>
<section class="panel" aria-labelledby="collection-title"><div class="panel-head"><div><h2 id="collection-title">Book collection</h2><p class="hint">Search, filter, issue, return and remove books.</p></div></div><div class="filters"><label>Search by ID or title<input id="search" type="search" placeholder="Search your collection"></label><label>Availability<select id="filter"><option value="all">All statuses</option><option value="Available">Available</option><option value="Issued">Issued</option></select></label></div><p id="count" class="count" aria-live="polite"></p><div class="scroll" tabindex="0" role="region" aria-label="Book collection table"><table><thead><tr><th scope="col">Book ID</th><th scope="col">Book title</th><th scope="col">Status</th><th scope="col">Actions</th></tr></thead><tbody id="rows"></tbody></table></div></section>
<footer class="foot"><span>Python · Flask · HTML · CSS · JavaScript</span><span>Demo storage: records are saved in this browser only.</span></footer>
</main><script>
const key='library-management-v1';
const $=id=>document.getElementById(id);
let books=[],busy=true,loaded=false;
function setTheme(dark){
 document.documentElement.classList.toggle('dark',dark);
 $('theme').textContent=dark?'Light mode':'Dark mode';
 $('theme').setAttribute('aria-pressed',String(dark));
}
try{setTheme(localStorage.getItem('library-theme')==='dark');}catch(e){}
$('theme').onclick=()=>{const dark=!document.documentElement.classList.contains('dark');setTheme(dark);try{localStorage.setItem('library-theme',dark?'dark':'light');}catch(e){}};
function notify(text,error=false){$('message').textContent=text;$('message').className=error?'error':'';}
function render(){
 const q=$('search').value.trim().toLowerCase(),filter=$('filter').value;
 const shown=books.filter(b=>(b.id.toLowerCase().includes(q)||b.name.toLowerCase().includes(q))&&(filter==='all'||b.status===filter));
 $('total').textContent=books.length;
 $('available').textContent=books.filter(b=>b.status==='Available').length;
 $('issued').textContent=books.filter(b=>b.status==='Issued').length;
 $('count').textContent=shown.length+' of '+books.length+' books';
 $('rows').replaceChildren();
 if(!shown.length){const tr=document.createElement('tr'),td=document.createElement('td');td.colSpan=4;td.className='empty';td.textContent=!loaded?(busy?'Loading collection...':'Unable to load collection. Refresh to retry.'):books.length?'No matching books. Try another search or filter.':'No books yet. Add your first book above.';tr.append(td);$('rows').append(tr);}
 for(const b of shown){
  const tr=document.createElement('tr');
  for(const value of [b.id,b.name]){const td=document.createElement('td');td.textContent=value;tr.append(td);}
  const status=document.createElement('td'),badge=document.createElement('span');badge.className='status '+b.status.toLowerCase();badge.textContent=b.status;status.append(badge);tr.append(status);
  const td=document.createElement('td'),group=document.createElement('div');group.className='actions';
  for(const action of [b.status==='Available'?'issue':'return','remove']){
   const btn=document.createElement('button');btn.type='button';btn.className=action==='remove'?'danger':'secondary';btn.textContent=action[0].toUpperCase()+action.slice(1);btn.setAttribute('aria-label',btn.textContent+' '+b.name);btn.disabled=busy||!loaded||(action==='remove'&&b.status==='Issued');if(action==='remove'&&b.status==='Issued')btn.title='Return this book before removing it';btn.onclick=()=>{if(action==='remove'&&!confirm('Remove "'+b.name+'" from your collection?'))return;change(action,b.id);};group.append(btn);
  }td.append(group);tr.append(td);$('rows').append(tr);
 }
 $('add').querySelector('button').disabled=busy||!loaded;
}
function save(){try{localStorage.setItem(key,JSON.stringify(books));return true;}catch(e){return false;}}
async function change(action,id,name=''){
 if(busy||!loaded)return;busy=true;render();
 try{
  const response=await fetch('/api/books',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action,id,name,books})});
  const data=await response.json();if(!response.ok)throw new Error(data.error||'Request failed');
  books=data.books;const saved=save();notify(data.message+(saved?'':' (Browser storage unavailable.)'));if(action==='add')$('add').reset();
 }catch(e){notify(e.message,true);}finally{busy=false;render();}
}
$('add').onsubmit=e=>{e.preventDefault();change('add',$('id').value.trim(),$('name').value.trim());};
$('search').oninput=render;$('filter').onchange=render;
(async()=>{render();try{
 const response=await fetch('/api/books');if(!response.ok)throw new Error('Unable to load books');const data=await response.json();
 let stored=null;try{stored=JSON.parse(localStorage.getItem(key));}catch(e){}
 books=Array.isArray(stored)&&stored.every(b=>b&&typeof b.id==='string'&&typeof b.name==='string'&&['Available','Issued'].includes(b.status))?stored:data.books;loaded=true;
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
