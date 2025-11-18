

```bash
cd ~/azure-study-case/auction-app/app-frontend
docker build -t nginx-frontend .
```

```bash
# auctionfeaci
sudo docker image tag nginx-frontend:latest auctionappacr1.azurecr.io/samples/nginx-frontend;

sudo docker push auctionappacr1.azurecr.io/samples/nginx-frontend;
```