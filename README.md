# 🚀 End-to-End Crypto Streaming & Analytical Platform

## 📌 Project Overview
A high-performance data platform designed to process live cryptocurrency trades. The project integrates **Real-Time Streaming** using Redpanda and Flink with a **Structured Analytical Warehouse** managed by Bruin and PostgreSQL, following the Medallion Architecture.

---

## 🏗️ System Architecture

### 1️⃣ Streaming Layer (The Heartbeat)
* **Custom Producer:** Python-based producer fetching live trades from Crypto APIs.
* **Message Broker:** **Redpanda** (Kafka-compatible) for high-throughput event ingestion.
* **Stream Processing:** **Apache Flink** handles real-time transformations and sinks data into the Bronze layer.

### 2️⃣ Analytical Layer (Medallion Architecture)
Orchestrated by **Bruin**, the data flows through three stages in **PostgreSQL**:
* **🟫 Bronze:** Raw event data persisted from the Flink sink.
* **🥈 Silver:** Cleaned data, schema enforcement, and compliance filtering.
* **🥇 Gold:** Aggregated business metrics with **MD5 Hashing** (`metric_id`) for unique record tracking.

---

## 🛡️ Data Quality & Engineering Excellence
* **Automated Quality Checks:** Built-in validation in Bruin (Unique, Not Null, Positive Prices).
* **Retry Mechanism:** Resilience against transient failures with automated retries.
* **Containerized Stack:** Entire ecosystem (Redpanda, Flink, Postgres, Bruin, Metabase) managed via Docker Compose.

---

## 🛠️ Technology Stack
| Layer | Technology |
| :--- | :--- |
| **Streaming** | Redpanda, Apache Flink |
| **Orchestration** | Bruin |
| **Database** | PostgreSQL |
| **Infrastructure** | Docker, Docker Compose |
| **Analytics** | Metabase |

---

🚀 How to Run the Project

Follow these steps to initialize the infrastructure and start the real-time pipeline:
1. Start the Infrastructure

Launch all services (Redpanda, Flink, Postgres, Metabase) using Docker Compose:
Bash

docker-compose up -d

2. Start the Data Producer

Run the Python producer to fetch live market data and stream it to Redpanda:
Bash

python3 -m src.producer.app

3. Deploy the Flink Stream Job

Ingest data from Redpanda into the PostgreSQL Bronze layer:

    Enter the Flink Container:
    Bash

    docker exec -it jobmanager bash

    Run the Job:
    Bash

    flink run -py /opt/src/processing/stream_job.py

4. Run Data Transformations (Bruin)

Orchestrate the Medallion layers and populate the Gold tables for analytics:
Bash

bruin run pipelines/bronze-silver-postgres

📊 Analytics & Visualization

The final insights are served via Metabase.

    URL: http://localhost:3000

    Features: Real-time price tracking, Volume analysis, and Islamic Compliance (Halal/Haram) distribution for crypto assets.

🛡️ Data Quality & Engineering Excellence

    Automated Quality Checks: Built-in validation in Bruin (Unique, Not Null).

    Scalability: Built to handle high-frequency trade data via Flink's parallel processing.

    Portability: Fully containerized environment for consistent deployment.

👨‍💻 Author

Mohamed Hesham Elnady Data Science Graduate | Aspiring Data Engineer 