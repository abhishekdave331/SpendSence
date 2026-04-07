![SpendSence Banner](banner.png)

# SpendSence: The AI-Powered "Silent Money Leak Killer" 💸

[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![Google Cloud](https://img.shields.io/badge/Google%20Cloud-Platform-4285F4?logo=google-cloud&logoColor=white)](https://cloud.google.com/)
[![Gemini](https://img.shields.io/badge/Powered%20by-Gemini%202.5%20Flash-orange.svg)](https://deepmind.google/technologies/gemini/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**SpendSence** is a production-ready, multi-agent AI framework designed to autonomously analyze financial transactions, detect recurring subscriptions, and surface actionable cost-saving recommendations. Built for the modern financial ecosystem, it leverages a sophisticated hub-and-spoke multi-agent architecture to identify and eliminate "silent" money leaks.

---

## ✨ Key Features

- 🧠 **Multi-Agent Orchestration**: Specialized agents for transaction analysis, pattern detection, and strategic recommendations.
- 💎 **AlloyDB Integration**: High-performance, AI-optimized relational data management on Google Cloud.
- ⚡ **Real-Time Analytics**: Instant detection of duplicate services, price hikes, and unused subscriptions.
- 🛡️ **Resilient Architecture**: Plug-and-play design with graceful mock fallbacks for zero-config local development.
- ☁️ **Cloud-Native**: Native support for Google Cloud Run, Vertex AI, and Artifact Registry.

---

## 🛡️ Resilient Plug-and-Play Architecture

**SpendSence** is designed for high availability and ease of development. It utilizes a "Resilient Plug-and-Play" model that ensures the system provides value from the moment it is cloned, even before full infrastructure provisioning.

### 🔌 Key Resilience Scenarios

1. **Zero-Config Data Layer (Mock-First)**: Tools in `tools/finance_tools.py` return synthetic data by default, allowing for immediate reasoning loop testing without a live DB.
2. **Graceful Database Fallback**: `AlloyDBClient` detects missing connections and switches to **Mock Active** mode instead of crashing.
3. **LLM-Driven Dynamic SQL**: Uses Gemini to map natural language to schema context, adapting automatically to database changes.
4. **Environment-Aware Entrypoints**: Unified logic across Terminal (`adk run`), Web GUI (`adk web`), and Production API (`uvicorn`).

---

## 🏗️ System Architecture

The architecture utilizes a **Hub-and-Spoke** model where a central Orchestrator coordinates specialized sub-agents via the **Google Agent Development Kit (ADK)**.

```mermaid
graph TD
    User((User)) -- Query --> Orchestrator[SpendSence Orchestrator]
    
    subgraph "Reasoning Layer (Google ADK)"
        Orchestrator --> TA[Transaction Analyzer Agent]
        Orchestrator --> PD[Pattern Detection Agent]
        Orchestrator --> RA[Recommendation Agent]
    end
    
    subgraph "Integration Layer (MCP)"
        Orchestrator -- Tool Call --> DB_Tool[Finance Data Tool]
        DB_Tool -- SQL --> AlloyDB[(AlloyDB PostgreSQL)]
        Orchestrator -- NL-to-SQL --> NLQL[NL Query Processor]
    end
    
    PD -- Logic --> RA
    TA -- Data --> PD
    RA -- Optimization --> User
```

---

## 📋 Prerequisites

Before you begin, ensure you have the following prepared:

### 1. Google Cloud Account & Billing
- **Active Project**: You need a Google Cloud Project with a unique Project ID.
- **Billing Enabled**: Detailed analysis with Gemini 2.5 Flash and AlloyDB provisioning **requires an active billing account**.

### 2. IAM Permissions
Ensure your account has the following roles:
- `Vertex AI User` | `AlloyDB Admin / Client` | `Cloud Run Admin` | `Artifact Registry Administrator`

### 3. Local Environment (if not using Cloud Shell)
- [gcloud CLI](https://cloud.google.com/sdk/docs/install) | [Python 3.12+](https://www.python.org/downloads/) | [uv](https://github.com/astral-sh/uv)

---

## 🏁 How to Set Up (Codelab Guide)

### 1. Project Initialization
1. Create a project named `spendsense-app` in the [Console](https://console.cloud.google.com/projectcreate).
2. Copy your **Project ID**.

### 2. Configure Cloud Shell
```bash
gcloud config set project <your-project-id>
gcloud services enable \
  aiplatform.googleapis.com \
  alloydb.googleapis.com \
  compute.googleapis.com \
  servicenetworking.googleapis.com
```

### 3. Provisioning AlloyDB
1. **Create Cluster**:
   ```bash
   gcloud alloydb clusters create spendsense-cluster --region=us-central1 --password=your-db-password
   ```
2. **Create Instance**:
   ```bash
   gcloud alloydb instances create spendsense-instance --cluster=spendsense-cluster --region=us-central1 --instance-type=PRIMARY --cpu-count=2
   ```

### 4. Database Schema Setup
1. **Create DB**:
   ```bash
   psql -h <INSTANCE_IP> -U postgres
   # Inside psql: CREATE DATABASE spendsense; \q
   ```
2. **Init Schema**:
   ```bash
   psql -h <INSTANCE_IP> -U postgres -d spendsense -f schema.sql
   ```

### 5. Environment Setup
```bash
mkdir spendsense && cd spendsense
export DB_HOST="<YOUR_ALLOYDB_IP>"
export DB_USER="postgres"
export DB_PASSWORD="your-db-password"
export DB_NAME="spendsense"

uv venv --python 3.12 && source .venv/bin/activate
uv pip install google-adk && uv pip install -r requirements.txt
```

---

## 🚀 Deploying to Cloud Run

```bash
# 1. Set Env
export PROJECT_ID=$(gcloud config get-value project)
export SERVICE_ACCOUNT="spendsense-sa@$PROJECT_ID.iam.gserviceaccount.com"

# 2. Deploy via ADK
uvx --from google-adk==1.14.0 adk deploy cloud_run \
  --project=$PROJECT_ID --region=europe-west1 --service_name=spendsense-agent \
  --with_ui . -- --labels=dev-tutorial=spendsense-codelab --service-account=$SERVICE_ACCOUNT
```

---

## 🛠️ Troubleshooting

- **Billing**: Ensure a billing account is linked in [Cloud Console](https://console.cloud.google.com/billing).
- **APIs**: Re-run `gcloud services enable aiplatform.googleapis.com`.
- **Environment**: Remember to run `source .venv/bin/activate`.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
