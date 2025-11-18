import pymysql
import ssl
import getpass
from myapp.config import Config

def get_db_user_creds():
    user_creds = dict()
    config = Config()
    
    user_creds['user'] = config.user
    user_creds['passwd'] = config.passwd

    return user_creds


def set_ssl_context():
    sslctx = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
    sslctx.check_hostname = False
    sslctx.verify_mode = ssl.CERT_NONE

    return sslctx


def db_conn(db_user, db_passwd, db_host, db_port):

    db_connection = pymysql.connect(host=db_host, port=int(
        db_port), user=str(db_user), password=str(db_passwd), ssl=set_ssl_context())

    return db_connection


def collect_dbs(cursor=pymysql.cursors.Cursor):

    sql_qry = 'SHOW DATABASES;'
    cursor.execute(sql_qry)
    cursor.fetchall
    #print(f"Executed: {sql_qry}")

    db_list = list()
    for row in cursor:
        for field in row:
            if field not in ['information_schema', 'performance_schema']:
                db_list.append(field)

    return db_list


def create_db(db_name, cursor=pymysql.cursors.Cursor):

    sql_stt = f"CREATE DATABASE {db_name};"

    # pymysql.err.ProgrammingError: (1007, "Can't create database 'vmdiscovery_test'; database exists")
    try:
        cursor.execute(sql_stt)
    except pymysql.err.ProgrammingError as err:
        if 'database exists' in str(err):
            print('Database already exists.')
        else:        
            print(err)
            return err
    else:
        print(f"Executed: {sql_stt}")

    print('db list:', collect_dbs(cursor))
    
    return True


def drop_db(db_name, cursor=pymysql.cursors.Cursor):

    sql_stt = f"DROP DATABASE {db_name};"

    # pymysql.err.OperationalError: (1049, "Unknown database 'vmdiscovery_test2'")
    try:
        cursor.execute(sql_stt)
    except pymysql.err.OperationalError as e:
        print(str(e))
        if "database doesn't exist" in str(e):
            print("database doesn't exist", sql_stt)
        else:
            print(e)
            return e
    else:
        print(f"Executed: {sql_stt}")

    print(f"db list: {collect_dbs(cursor)}")

    return True


