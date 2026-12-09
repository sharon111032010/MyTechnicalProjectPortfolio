#import mariadb as mdb
import mysql.connector as mdb
import sys

try:
    conn = mdb.connect(
            user="sharon",
            password="********",
            host="10.25.1.159",
            port=3306,
            database="userdb"
    )
    cur = conn.cursor()
except mdb.Error as e :
    print(f"Error connecting to MariaDB Platform: {e}")
    sys.exit(1)


if __name__ == "__main__":
    cur.execute("select user_account, user_password from usertable;")
    for (acc, pwd) in cur:
        print(acc, pwd)
    #for (_id, acc, pwd, s) in cur:
    #    print(_id, acc, pwd, s)

    cur.close()
    conn.close()
