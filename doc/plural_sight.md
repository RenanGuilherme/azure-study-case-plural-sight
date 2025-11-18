# Azure Hands-on

- [Azure Hands-on](#azure-hands-on)
  - [1. Generate an Azure Sandbox.](#1-generate-an-azure-sandbox)
  - [1.1. Deploy APIM and add HTTP endpoint](#11-deploy-apim-and-add-http-endpoint)
  - [2. Create Azure Database for MySQL](#2-create-azure-database-for-mysql)
    - [2.1 Create tables and add sample data](#21-create-tables-and-add-sample-data)
  - [3. Container Registries](#3-container-registries)
  - [3.1 Enable admin](#31-enable-admin)
  - [3.2 Upload Container Image](#32-upload-container-image)
    - [3.3 Prevent Image overwiritting](#33-prevent-image-overwiritting)
  - [4. Deploy Azure LAW](#4-deploy-azure-law)
  - [5. Deploy Azure Container Instance](#5-deploy-azure-container-instance)
  - [5.1 Allow MySQL DB access to ACI](#51-allow-mysql-db-access-to-aci)
  - [6. Deploy VMSS and LBs](#6-deploy-vmss-and-lbs)
    - [6.1 Configure nginx web server](#61-configure-nginx-web-server)


## 1. Generate an Azure Sandbox.

> [!NOTE] Auto-shutdown
> Hands-on cloud environment are valid for 4 hours. It's possible to extend it for another 4 hours.

The hands-on environment provides following login information:

- Username
- Password
- App client id - programmatically access your sandbox
- Secret - programmatically access your sandbox

Setup environment variables with authentication details.

```bash
export APP_ID="753eaffa-c57f-4138-8b3b-xxxxxxx";
export CLIENT_SECRET="uqZ8Q~Nv~73X3JrjsigOBwFYeDh-xxxxxxx";
export TENANT_ID="84f1e4ea-8554-43e1-8709-xxxxxxx";
```
<br />

Login to Azure.

```bash
sudo az login --service-principal --username "${APP_ID}" --password "${CLIENT_SECRET}" --tenant "${TENANT_ID}"
```
<br />

Capture Automatically generated Resource Group for later usage.

```bash
RG=$(sudo az group list --query [].name --output table | grep playground); echo $RG
```
<br />


## 1.1. Deploy APIM and add HTTP endpoint

>[!NOTE]
> The endpoint needs to be updated everytime the environment redeploy happens.
> Apparently, deleting the resources when the hands-on env expires isn't completely removing the APIM resource, as the name is not available for re-creation on new hands-on env.

> [!IMPORTANT]
> Require to set a LB in front of the Container instances to allow use a single URI configuration for multiple endpoints, but ACI doesn't support it.

- name: auctionappapim
- Default path: api/
- Navigate through APIs menu and add a new HTTP API endpoint.
  - Point it to Container Instance endpoint URI.
  - Make sure to disable subscription requirement.
- Add a get operation "showProducts" to list products.
- Add a second operation "showBids" featuring a template to gather the productId from URL for bids listing.


![auctionappapim-api](./images/auctionappapim-api.png)

![auctionappapim-showproduct](./images/auctionappapim-showproduct.png)

![auctionappapim-showbids](./images/auctionappapim-showbids.png)

![auctionappapim-access](./images/auctionappapim-access.png)


Deploy APIM using azure CLI and ARM Templates.

```bash
sudo az deployment group create --resource-group $RG --template-file arm-templates/auctionappapim/template.json --parameters arm-templates/auctionappapim/parameters.json
```
<br />


## 2. Create Azure Database for MySQL

- Name: auctiondbserver
- Create `auctionuser` admin.
- Password: replace-by-your-pwd
- Public IP access (optional).
- auctiondbserver.mysql.database.azure.com


```bash
sudo az deployment group create --resource-group $RG --template-file arm-templates/auctiondbserver/template.json --parameters arm-templates/auctiondbserver/parameters.json
```
<br />

> [!NOTE]
> *Might want to create vNet to restrict access in future*. Create a service endpoint and attach it to a common vnet.

### 2.1 Create tables and add sample data

- Update local environmetn variable `DB_HOST` to point to Azure DB for MySQL instance.
- Run `python3 auction-app/backend/db_config.py` to setup database and tables.
- Create a DBeaver connection to run `sample.sql` script and add sample data to the tables.


```bash
export MY_USER="auctionuser";
export DB_HOST="auctiondbserver.mysql.database.azure.com";
```
<br />

```bash
python3 ~/azure-study-case/auction-app/backend/db_config.py
```
<br />

>[!NOTE]
> For DBeaver connection, you'll need to enforce SSL requirement or disable SSL requirement on Azure Service configuration. 
> You can also use Azure Portal built-in connect feature.


```sql
INSERT INTO auctiondb.product (name, description) VALUES
('Smartphone', 'Latest model smartphone with advanced features');

SET @smartphone_id = LAST_INSERT_ID();

INSERT INTO auctiondb.product (name, description) VALUES
('Laptop', 'High-performance laptop suitable for gaming and professional work');

SET @laptop_id = LAST_INSERT_ID();

INSERT INTO auctiondb.product (name, description) VALUES
('Tablet', 'Portable tablet for media consumption and light work');

SET @tablet_id = LAST_INSERT_ID();

INSERT INTO auctiondb.bids (product_id, user_id, amount) VALUES
(@smartphone_id, 1, 500),
(@smartphone_id, 2, 550),
(@smartphone_id, 3, 560),
(@laptop_id, 1, 1200),
(@laptop_id, 2, 1300),
(@laptop_id, 3, 2000),
(@tablet_id, 2, 200),
(@tablet_id, 1, 350),
(@tablet_id, 2, 400);
```
<br />

```sql
select * from auctiondb.product;
select * from auctiondb.bids;
```
<br />

## 3. Container Registries

- name: auctionappacr1
- enable admin account

Deploy Container Registry using Azure CLI and ARM template.

```bash
sudo az deployment group create --resource-group $RG --template-file arm-templates/auctionappacr1/template.json #--parameters arm-templates/auctionappacr1/parameters.json
```
<br />

>[!NOTE]
> Admin account and access keys are required when deploying ACI instance.

## 3.1 Enable admin

![acr1auctionapp-enable-admin](./images/acr1auctionapp-enable-admin.png)

## 3.2 Upload Container Image

Login to ACR.

```bash
# Login to ACR
sudo az acr login --name auctionappacr1
```
<br />

Set image tag and push it to remote repository.

```bash
# Set image tag - only on first tagging
sudo docker image tag auction-app auctionappacr1.azurecr.io/samples/auction-app

# Push image to ACR
sudo docker push auctionappacr1.azurecr.io/samples/auction-app
```
<br />


### 3.3 Prevent Image overwiritting 

> [!NOTE]
> By default, a tagged image in Azure Container Registry is mutable, so with appropriate permissions you can repeatedly update and push an image with the same tag to a registry. 

```bash
# Disable overwriting on image.
sudo az acr repository update \
--name myregistry --image myrepo/myimage:tag \
--write-enabled false
```
<br />

>[!IMPORTANT]
> **Below step fullfil requirement 5: Configure ACR to prevent over writing of image.**

```bash
# Disable overwirting on image repository.
sudo az acr repository update \
--name auctionappacr1 --repository samples/auction-app \
--write-enabled false

{
  "changeableAttributes": {
    "deleteEnabled": true,
    "listEnabled": true,
    "readEnabled": true,
    "writeEnabled": false
  },
  "createdTime": "2025-04-30T18:57:50.3313859Z",
  "imageName": "samples/auction-app",
  "lastUpdateTime": "2025-04-30T18:57:50.4254893Z",
  "manifestCount": 1,
  "registry": "auctionappacr1.azurecr.io",
  "tagCount": 1
}
```
<br />

## 4. Deploy Azure LAW

We need a LAW (Operational Insights) for requirement 4. Later, it should gather data of resources, such as: container instances, vmss, LBs.

- name: auctionapplaw

Deploy LAW using Azure CLI and ARM template.

```bash
sudo az deployment group create --resource-group $RG --template-file arm-templates/law-workspace/template.json --parameters arm-templates/law-workspace/parameters.json
```
<br />

## 5. Deploy Azure Container Instance

>[!IMPORTANT]
> Completing steps 3, 5 and 5.1 fulfills requirement 2: Containarize this requirement on Azure Containers.

- container name: auctionappaci
- registry: auctionappacr1
- image: samples/auction-app
- DNS label: auctionappaci
- Port: 5000/TCP
- Create LAW space: auctionapplaw

Deploy Azure Container Instance using using Azure CLI and ARM template.

```bash
sudo az monitor log-analytics workspace show --name auctionapplaw --resource-group $RG 

# UPDATE IMAGE PASSWORD AND LAW INFORMATION BEFORE
sudo az deployment group create --resource-group $RG --template-file arm-templates/auctionappaci/template.json --parameters arm-templates/auctionappaci/parameters.json
```
<br />

![aci-auction-app-network](./images/aci-auction-app-network.png)


- Environment variables:

```bash
MY_USER=auctionuser
MY_PASSWD=replace-by-your-pwd
DB_HOST=auctiondbserver.mysql.database.azure.com
DB_PORT=3306
DB_NAME=auctiondb
```
<br />

![aci-auction-app-env-var](./images/aci-auction-app-env-var.png)

```bash
sudo az container show --name auctionappaci --resource-group $RG | grep "fqdn\":\|ip\":"
```
<br />

## 5.1 Allow MySQL DB access to ACI

- Make sure that following option is enabled on Azure MySQL DB: `Allow public access from any Azure service within Azure to this server`. That's required when there isn't a common vnet deployed to attach all services to.

![az-db-allow-service-access](./images/az-db-allow-service-access.png)

- Disable SSL requirement, as no SSL cert is configured. Otherwise, configure your app to use this CA [SSL certificate](https://cacerts.digicert.com/DigiCertGlobalRootG2.crt.pem) on mysql connection string.

![az-mysql-disable-ssl](./images/az-mysql-disable-ssl.png)


## 6. Deploy VMSS and LBs

We'll have the java script frontend running on VMSS + HTTP servers.


- auctionappvmss
- auctionuser
- replace-by-your-pwd
- auctionapplb
- vnet-westus-nic01

Deploy Azure VMSS using Azure CLI and ARM template.

```bash
sudo az deployment group create --resource-group $RG --template-file arm-templates/auctionappvmss/template.json --parameters arm-templates/auctionappvmss/parameters.json
```
<br />

- Make sure to create LB inbound NAT Rule for SSH.
- Create Loadbalancer Outbound rule to enable access to internet through LB front public IP.
- Allow inbound SSH traffic in VMSS NSG.


### 6.1 Configure nginx web server

Install ngix. 

```bash
sudo apt update && sudo apt install nginx -y;
sudo touch /var/www/html/app.js /var/www/html/index.html
```
<br />

Paste code into nginx www public dir.

```bash
sudo vi /var/www/html/app.js
sudo vi /var/www/html/index.html
```
<br />

Replicate same to other VM using local SSH.

![auctionappvmssavailable](./images/auctionappvmssavailable.png)


<!--
## 7. Create LB for ACIs

- auctionappbelb
- internal
- auctionappbelb-ip
- 172.16.0.10

-->