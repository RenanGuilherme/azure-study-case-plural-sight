# Azure Study Case
________________________
<br />


## Setup Python virtual environment
________________________

```bash
python3 -m venv .
source bin/activate
pip install flask flask_cors pymysql cryptography flask_sqlalchemy
```
<br />


## Build container image
________________________

```bash
cd /home/br012418/azure-study-case/auction-app/backend;
docker build -t auction-app /home/br012418/azure-study-case/auction-app/backend
docker run -p 5000:5000 --env-file "/home/br012418/azure-study-case/auction-app/backend/env.vars" --name auction-app auction-app:latest
```
<br />


```bash
# env.vars example
MY_USER=auctionuser
MY_PASSWD=your-password
DB_HOST=172.17.0.2
DB_PORT=3306
DB_NAME=auctiondb
```


## Setup Local Database
________________________

```sql
use auctiondb;
CREATE USER 'auctionuser'@'%' IDENTIFIED BY '' FAILED_LOGIN_ATTEMPTS 5 PASSWORD_LOCK_TIME 1 PASSWORD EXPIRE INTERVAL 365 DAY;

GRANT ALL PRIVILEGES ON auctiondb.* TO 'auctionuser'@'%';
GRANT ALL PRIVILEGES ON auctiondb TO 'auctionuser'@'%';
```
