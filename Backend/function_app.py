import json
import os
import azure.functions as func
from azure.cosmos import CosmosClient, exceptions
 
app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)
 
 
def get_container():
    conn_str = os.environ["COSMOS_CONNECTION_STRING"]
    client = CosmosClient.from_connection_string(conn_str)
    return client.get_database_client("ResumeDB").get_container_client("Counter")
 
 
@app.route(route="counter", methods=["GET", "POST"])
def visitor_counter(req: func.HttpRequest) -> func.HttpResponse:
    container = get_container()
    item_id = "visitors"
    try:
        item = container.read_item(item=item_id, partition_key=item_id)
        item["count"] += 1
        container.replace_item(item=item_id, body=item)
    except exceptions.CosmosResourceNotFoundError:
        item = {"id": item_id, "count": 1}
        container.create_item(body=item)
 
    return func.HttpResponse(
        body=json.dumps({"count": item["count"]}),
        status_code=200,
        mimetype="application/json",
    )
