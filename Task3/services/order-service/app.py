import os
import requests as http_client
from flask import Flask, jsonify

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor

PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://localhost:8081")

resource = Resource.create({"service.name": "order-service"})
provider = TracerProvider(resource=resource)
provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("order-service")

RequestsInstrumentor().instrument()

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)


@app.route("/orders")
def get_orders():
    with tracer.start_as_current_span("fetch-product-details"):
        resp = http_client.get(f"{PRODUCT_SERVICE_URL}/products/42", timeout=5)
        product = resp.json()
    return jsonify([
        {"order_id": 101, "product": product, "status": "in_production"},
        {"order_id": 102, "product_id": 99, "status": "completed"},
    ])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
