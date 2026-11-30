from database import connect

def total_expenses():
    try:
        con = connect()
        cur = con.cursor()
        cur.execute("SELECT SUM(amount) FROM expenses")
        result = cur.fetchone()
        print("Total expenses:", result[0] if result[0] is not None else 0)
    except Exception as e:
        print("Error:", e)
    finally:
        try:
            cur.close()
            con.close()
        except:
            pass


def monthly_report():
    try:
        year = int(input("Enter year: "))
        month = int(input("Enter month (1-12): "))

        con = connect()
        cur = con.cursor()
        cur.execute(
            "SELECT SUM(amount) FROM expenses WHERE YEAR(expense_date)=%s AND MONTH(expense_date)=%s",
            (year, month)
        )
        result = cur.fetchone()
        print("Monthly expenses:", result[0] if result[0] is not None else 0)
    except Exception as e:
        print("Error:", e)
    finally:
        try:
            cur.close()
            con.close()
        except:
            pass


def category_report():
    try:
        con = connect()
        cur = con.cursor()
        cur.execute(
            "SELECT category, SUM(amount) FROM expenses GROUP BY category"
        )
        rows = cur.fetchall()

        print("\nCategory-wise expenses:")
        for row in rows:
            print(row[0], ":", row[1])

        if not rows:
            print("No expenses found.")
    except Exception as e:
        print("Error:", e)
    finally:
        try:
            cur.close()
            con.close()
        except:
            pass
