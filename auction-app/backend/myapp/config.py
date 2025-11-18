from os import getenv

class Config():
    
    user = getenv("MY_USER")
    passwd = getenv("MY_PASSWD")
    db_host = getenv("DB_HOST")
    db_port = getenv("DB_PORT")
    db_name = getenv("DB_NAME")
    
    print('oi:', getenv("MY_USER"))