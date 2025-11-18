import db_setup
import db_setup.db
import db_setup.tables
from myapp.config import Config

if __name__ == "__main__":
    
    config = Config()
    db_host = config.db_host
    db_port = config.db_port
    db_name = config.db_name
    creds = db_setup.db.get_db_user_creds()
    print(creds)
    
    db_conn = db_setup.db.db_conn(creds['user'], creds['passwd'], db_host, db_port)
    #db_conn = db_setup.db_conn(config.user, config.passwd, db_host, db_port)
    cursor = db_conn.cursor()
    
    db_setup.db.create_db(db_name, cursor)
    #db.drop_db(db_name, cursor)
    
    #db_setup.tables.drop_auction_table(db_name, cursor)
    db_setup.tables.create_product_table(db_name, cursor)
    db_setup.tables.create_bid_table(db_name, cursor)
    
    #tables.describe_tables(cursor)