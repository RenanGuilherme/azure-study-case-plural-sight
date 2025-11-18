import pymysql
from .db import collect_dbs


def collect_tables(cursor=pymysql.cursors.Cursor):
    
    db_list = collect_dbs(cursor)
    
    table_dict = dict()
    
    for db in db_list: 
        sql_qry = f'SHOW TABLES FROM {db};'
        table_list = []
        try:
            cursor.execute(sql_qry)
            result = cursor.fetchall()
            for row in result:
                table_list.append(row[0])
            table_dict.update({db:table_list})
        except:
            print(f'Not possible to retrieve tables from {db}.')
        
    return table_dict


def describe_tables(cursor=pymysql.cursors.Cursor):
    
    tables_dict = collect_tables(cursor)
    
    for db in tables_dict:
        for table in tables_dict[db]:
            sql_qry = f"DESCRIBE {db}.{table};"
            print(sql_qry)
            cursor.execute(sql_qry)
            result = cursor.fetchall()
            result_str = ''
            
            for row in result:
                result_str += f"{row[0]},{row[1]};"
            print(result_str)
    

def create_table(sql_stt, cursor):
    
    # pymysql.err.OperationalError: (1050, "Table 'VM_DISCOVERY' already exists")
    try:
        cursor.execute(sql_stt)
    except pymysql.err.OperationalError as e:
        if str(e) in 'already exists':
            print('Table already exists', sql_stt)
        else:
            print(e)
            return e
    else:
        print(f"Executed: {sql_stt}")
                
    return True


def create_product_table(db, cursor=pymysql.cursors.Cursor):
  
    sql_stt = f"CREATE TABLE {db}.product (id INTEGER PRIMARY KEY AUTO_INCREMENT, name VARCHAR(80) NOT NULL, description TEXT);"
    
    return create_table(sql_stt, cursor)


def create_bid_table(db, cursor=pymysql.cursors.Cursor):
  
    sql_stt = f"CREATE TABLE {db}.bids (id INTEGER PRIMARY KEY AUTO_INCREMENT, product_id INTEGER NOT NULL, user_id INTEGER NOT NULL, amount INTEGER NOT NULL, FOREIGN KEY (product_id) REFERENCES product(id));"
    
    return create_table(sql_stt, cursor)


def drop_table(sql_stt, cursor):
    
    try:
        cursor.execute(sql_stt)
    except pymysql.err.OperationalError as e:
        if 'Unknown table' in str(e):
            print(f"Table doesn't exist. {sql_stt}")
            return True
        print(e)
        return e
    else:
        print(f"Executed: {sql_stt}")
    
    print(f"Table list: {collect_tables(cursor)}")        
    
    return True


def drop_auction_table(db, cursor=pymysql.cursors.Cursor):

    sql_stt = f"DROP TABLE {db}.product, {db}.bids;"
    
    return drop_table(sql_stt, cursor)

