#azure_manager.py

import os
from azure.storage.blob import BlobServiceClient, generate_blob_sas, BlobSasPermissions
from datetime import datetime, timedelta
from config import AZURE_CONNECTION_STRING, CONTAINER_NAME

blob_service_client = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)
container_client = blob_service_client.get_container_client(CONTAINER_NAME)


def ensure_container_exists():
    if not container_client.exists():
        container_client.create_container()


def upload_to_blob(file_path):
    blob_client = container_client.get_blob_client(os.path.basename(file_path))
    with open(file_path, "rb") as f:
        blob_client.upload_blob(f)
    sas_url = generate_blob_sas_url(os.path.basename(file_path))
    return sas_url


def generate_blob_sas_url(blob_name, expiry_time_in_hours=1):
    conn_parts = dict(part.split("=", 1) for part in AZURE_CONNECTION_STRING.split(";"))
    account_name = conn_parts["AccountName"]
    account_key = conn_parts["AccountKey"]

    sas_token = generate_blob_sas(
        account_name=account_name,
        account_key=account_key,
        container_name=CONTAINER_NAME,
        blob_name=blob_name,
        permission=BlobSasPermissions(read=True),
        expiry=datetime.utcnow() + timedelta(hours=expiry_time_in_hours),
    )

    blob_client = blob_service_client.get_blob_client(CONTAINER_NAME, blob_name)
    sas_url = blob_client.url + "?" + sas_token
    return sas_url
