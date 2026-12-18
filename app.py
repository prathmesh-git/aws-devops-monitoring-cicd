from flask import Flask, jsonify, render_template
import os
import socket
import platform
from datetime import datetime, timezone

from opentelemetry import trace, metrics
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor

# OpenTelemetry resource
resource = Resource.create({
    "service.name": "devops-monitoring-app",
    "service.version": os.getenv("APP_VERSION", "1.0.0"),
    "deployment.environment": os.getenv("APP_ENV", "development"),
})

# Tracing setup
trace_provider = TracerProvider(resource=resource)
trace_provider.add_span_processor(
    BatchSpanProcessor(OTLPSpanExporter())
)
trace.set_tracer_provider(trace_provider)

# Metrics setup
metric_reader = PeriodicExportingMetricReader(
    OTLPMetricExporter(),
    export_interval_millis=10000
)
metrics.set_meter_provider(
    MeterProvider(resource=resource, metric_readers=[metric_reader])
)

tracer = trace.get_tracer(__name__)

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

STARTED_AT = datetime.now(timezone.utc)


@app.get("/")
def home():
    with tracer.start_as_current_span("homepage"):
        return render_template(
            "index.html",
            hostname=socket.gethostname(),
            environment=os.getenv("APP_ENV", "development"),
            app_version=os.getenv("APP_VERSION", "1.0.0"),
            python_version=platform.python_version(),
            flask_version=__import__("flask").__version__,
            started_at=STARTED_AT.strftime("%Y-%m-%d %H:%M:%S UTC"),
        )


@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.get("/api/info")
def api_info():
    return jsonify({
        "message": "AWS DevOps Monitoring & CI/CD project is running",
        "hostname": socket.gethostname(),
        "environment": os.getenv("APP_ENV", "development"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))