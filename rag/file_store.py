import time

def create_store(client):
    return client.file_search_stores.create()

def upload_pdf(client, store_name, file_path):
    upload_op = client.file_search_stores.upload_to_file_search_store(
        file_search_store_name=store_name,
        file=file_path
    )

    while not upload_op.done:
        time.sleep(2)
        upload_op = client.operations.get(upload_op)

    return True
