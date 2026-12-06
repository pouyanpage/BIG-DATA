# Big Data E-Commerce Project

A Big Data e-commerce project built with Python, MongoDB, and Apache Spark.

## Project Overview

This project aims to build a scalable e-commerce data processing and analytics system.

The project is developed in multiple phases, including:

- Project architecture and infrastructure
- Data ingestion
- Data processing with Apache Spark
- Data cleaning and validation
- Data analysis and feature engineering
- Machine learning and demand forecasting

## Technologies

- Python
- PySpark
- Apache Spark
- MongoDB
- PyMongo
- python-dotenv
- Git

## Prerequisites

Install the following software before running the project:

1. Python (3.10 or newer recommended)
2. Git
3. Java JDK 17 or newer (for Spark 4.x)
4. MongoDB Community Server
5. MongoDB running locally

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/pouyanpage/BIG-DATA.git
cd BIG-DATA
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Copy the contents of `.env.example` into `.env` and adjust the settings if necessary.

### 5. Start MongoDB

Make sure MongoDB Community Server is installed and running.

The default connection string is:

```text
mongodb://localhost:27017
```

## Project Structure

```text
BIG-DATA/
│
├── configs/
│   └── settings.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── models/
│
├── src/
│   ├── application/
│   ├── domain/
│   ├── infrastructure/
│   │   └── repositories/
│   ├── shared/
│   └── ingestion/
│
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

Some directories and modules will be added as development progresses.

## Running the Project

Activate the virtual environment and run project scripts from the repository root.

Example:

```powershell
python -c "from src.infrastructure.spark_session import get_spark_session; spark=get_spark_session(); print(spark.version); spark.stop()"
```

## Configuration

The project uses environment variables stored in `.env`.

Do not commit `.env` or other files containing secrets to GitHub.

## Development Status

The project is under active development.

Completed work includes the initial architecture, MongoDB infrastructure, repository pattern, application services, and integration tests.

Data ingestion and subsequent Big Data processing phases are being developed.

## License

This project is currently intended for educational and development purposes.
