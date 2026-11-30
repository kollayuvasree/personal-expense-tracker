from database import connect

def add_expense():
    try:
        amount=float(input('Amount: ')); category=input('Category: ').strip(); description=input('Description: ').strip(); date=input('Date (YYYY-MM-DD): ').strip()
        con=connect(); cur=con.cursor(); cur.execute('INSERT INTO expenses(amount,category,description,expense_date) VALUES(%s,%s,%s,%s)',(amount,category,description,date)); con.commit(); print('Expense added.')
    except Exception as e: print('Error:',e)
    finally:
        try: cur.close(); con.close()
        except: pass

def view_expenses():
    try:
        con=connect(); cur=con.cursor(); cur.execute('SELECT * FROM expenses ORDER BY expense_date DESC'); rows=cur.fetchall()
        for r in rows: print(r)
        if not rows: print('No expenses found.')
    except Exception as e: print('Error:',e)
    finally:
        try: cur.close(); con.close()
        except: pass

def update_expense():
    try:
        eid=int(input('Expense ID: ')); amount=float(input('New amount: ')); category=input('New category: '); description=input('New description: '); date=input('New date (YYYY-MM-DD): ')
        con=connect(); cur=con.cursor(); cur.execute('UPDATE expenses SET amount=%s,category=%s,description=%s,expense_date=%s WHERE id=%s',(amount,category,description,date,eid)); con.commit(); print('Updated rows:',cur.rowcount)
    except Exception as e: print('Error:',e)
    finally:
        try: cur.close(); con.close()
        except: pass

def delete_expense():
    con = cur = None
    try:
        eid = int(input('Expense ID to delete: '))

        con = connect()
        cur = con.cursor()
        cur.execute('DELETE FROM expenses WHERE id=%s', (eid,))
        con.commit()
        if cur.rowcount == 0:
            print('No expense found with that ID.')
        else:
            print('Expense deleted.')
    except Exception as e:
        print('Error:', e)
    finally:
        if cur:
            cur.close()
        if con:
            con.close()

def search_expenses():
    con = cur = None
    try:
        term = input('Search by category or date (YYYY-MM-DD): ').strip()

        con = connect()
        cur = con.cursor()
        cur.execute(
            'SELECT * FROM expenses '
            'WHERE category LIKE %s OR CAST(expense_date AS CHAR)=%s',
            ('%' + term + '%', term)
        )
        rows = cur.fetchall()
        if not rows:
            print('No matching expenses found.')
        for row in rows:
            print(row)
    except Exception as e:
        print('Error:', e)
    finally:
        if cur:
            cur.close()
        if con:
            con.close()
