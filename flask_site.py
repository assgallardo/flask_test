
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data
items = [
    {'idNum': 1, 'name': 'Item 1'},
    {'idNum': 2, 'name': 'Item 2'},
    {'idNum': 3, 'name': 'Item 3'}
]

@app.route('/')
def index():
    return render_template('index.html', Items=items)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        new_id = max(item['idNum'] for item in items) + 1 if items else 1
        new_item = {'idNum': new_id, 'name': request.form['name']}
        items.append(new_item)
        return redirect(url_for('index'))
    return render_template('create.html')

@app.route('/update/<int:idNum>', methods=['GET', 'POST'])
def update(idNum):
    item = next((item for item in items if item['idNum'] == idNum), None)
    if request.method == 'POST':
        if item:
            item['name'] = request.form['name']
        return redirect(url_for('index'))
    return render_template('update.html', item=item)

@app.route('/delete/<int:idNum>', methods=['POST'])
def delete(idNum):
    global items
    items = [item for item in items if item['idNum'] != idNum]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
