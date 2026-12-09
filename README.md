# Retail Intelligence Platform

The Retail Intelligence Platform is a portfolio project for a senior data engineer: a Databricks lakehouse, dbt transformations, Snowflake serving, Power BI reports, and an AI layer. It can be built using free plans, but Snowflake is available only through a 30-day trial, so it should be planned for the end of the project.

> Status as of December 2026. Check limits and offers before starting.

## Goal and Data

An analytics platform for an e-commerce or retail network, covering everything from raw transactional data to Power BI dashboards, demand forecasts, and an AI assistant that answers business questions.

- Olist, a Brazilian e-commerce dataset from Kaggle, as the historical data source; synthetic Faker data is an alternative.
- An order stream simulated with micro-batches every few minutes (Kafka or Event Hubs in the original design).
- Unstructured data: customer reviews and product descriptions.

## Architecture

### Ingestion and Lakehouse (Databricks + Delta Lake)

- Auto Loader or Structured Streaming for the Bronze layer.
- Unity Catalog for governance, permissions, and lineage.
- Databricks Asset Bundles for deployment.

### Transformations (dbt)

- Silver: cleaning, deduplication, and SCD2 for customers and products.
- Gold: star schema (sales facts and dimensions) and metrics in the dbt Semantic Layer.
- Tests (`unique`, `relationships`, `dbt_expectations`), data contracts, documentation, and incremental models.

### Serving (Snowflake)

- The Gold layer exposed in Snowflake through Iceberg tables or populated from Databricks.
- Resource monitors, separate warehouses for each workload, row-level security, and PII masking.
- Rationale: Databricks for ingestion and ML, Snowflake for BI serving and Cortex AI. This is useful for recruitment conversations about trade-offs, costs, and data duplication.

### Reporting (Power BI)

- Star-schema semantic model, DAX measures, and incremental refresh.
- Reports for sales and margin, customer cohorts, delivery quality, and forecast versus actual results.
- RLS for region or department, with DirectQuery or Import chosen deliberately.

### AI Layer

1. **Demand forecasting:** Prophet, LightGBM, or Databricks AutoML with MLflow (tracking, model registry, and batch inference). Results return to Gold and Power BI.
2. **Anomaly detection** for sales and deliveries, with alerts.
3. **NLP for reviews:** sentiment and topic classification using Snowflake Cortex or an LLM.
4. **Ask the data:** a text-to-SQL assistant (Databricks Genie or Cortex Analyst) over the semantic model, with accuracy evaluation.
5. **Data quality agent:** an LLM analyzes failed dbt tests and proposes a cause and remediation.

## Senior-Level Elements

- **CI/CD:** GitHub Actions, `dbt build --select state:modified+`, dev/test/prod environments, and Terraform for infrastructure.
- **Observability:** monitoring of freshness, volumes, and costs (FinOps dashboard).
- **Data contracts** and schema drift handling.
- **ADRs** (Architecture Decision Records): Databricks/Snowflake separation, table format, and partitioning strategy.
- **Documentation:** architecture diagram, README, and a short demo video.

## Stages and Free-Plan Impact

There are six stages, each with notes about what changes under the free plans. Snowflake is introduced only in stage 3b, once Gold is ready, so that trial days are not wasted.

| Stage | Scope | Free-plan considerations |
| --- | --- | --- |
| 1. Ingestion and Bronze/Silver | Auto Loader, Delta Lake, Unity Catalog | Databricks Free Edition: serverless only and one 2X-Small SQL warehouse. Instead of Kafka, a Python script drops JSON files into a Volume. |
| 2. dbt Gold, tests, CI | Star schema, tests, contracts, GitHub Actions | dbt Developer (3,000 models per month) or dbt locally with the dbt-databricks adapter. The Semantic Layer may require a paid plan, so verify this before starting. |
| 3a. Power BI | Semantic model, DAX, RLS | Desktop is free (Windows only). Publishing and sharing require a Pro license and a work or school account, so portfolio delivery can use a `.pbix` file, screenshots, and video. |
| 3b. Snowflake serving | Iceberg or data from Databricks, RLS, masking, resource monitors | 30-day trial with $400 credit and no credit card. Prepare scripts and a second dbt target in advance, then complete this stage in one sprint. |
| 4. Forecasting and MLflow | Prophet or LightGBM, model registry, batch inference | Works on serverless compute without a GPU, which is sufficient for tabular models. Daily limits may disable compute until the end of the day. |
| 5. LLM | Reviews, text-to-SQL, data quality agent | Genie, Agent Bricks, and some Cortex features may be unavailable or limited (Cortex without a card: approximately 10 credits per day). Alternatives include an open-source model or a low-cost external API in a notebook. |
| 6. Observability, FinOps, documentation | Cost dashboard, ADRs, README, video | Free Edition does not provide account-console or account-level API access, so collect cost metrics from Snowflake during the trial. Complete documentation and the demo before the trial ends. |

## What Is Available for Free

### Databricks (Free Edition)

- Serverless-only environment with resource limits. You cannot configure custom clusters.
- One 2X-Small SQL warehouse and one active Lakeflow Spark Declarative Pipelines pipeline per type.
- After compute limits are exceeded, compute shuts down until the end of the day (and, in extreme cases, until the end of the month), but the data remains.
- The account is intended for non-commercial use, so it suits a portfolio but not a company PoC.
- Inactive accounts may be deleted, so periodic sign-ins are advisable.
- Scala and R, Agent Bricks, and some classic legacy features are unavailable.
- Unity Catalog, Delta Lake, MLflow, and Auto Loader work, so the lakehouse core can be built completely.

### dbt

- The Developer plan is free and includes one license and 3,000 models per month. This is sufficient for the Olist project, which uses roughly a dozen models.
- dbt can also run locally, with CI in GitHub Actions.

### Power BI

- Power BI Desktop is free (Windows only). Modeling, DAX measures, and RLS can be implemented locally.
- Sharing is the main limitation: publishing to shared workspaces and report sharing require a Pro license. A work or school account is required for service registration.
- For a portfolio, a `.pbix` file in the repository, screenshots, and a short video are sufficient.

### Snowflake

- The trial lasts 30 days or until the free balance is exhausted, whichever occurs first.
- It includes $400 in credits and does not require payment details.
- Limitations: without a card, Cortex AI features are limited to approximately 10 credits per day, and some features, such as external network access and hybrid tables, are restricted.

## How to Plan It

1. **Databricks as the main engine.** dbt has the `dbt-databricks` adapter, so Silver and Gold can be built without Snowflake.
2. **Snowflake for the final sprint.** Create the account only after Gold is ready. Prepare the Terraform or SQL scripts for RLS, masking, and resource monitors, as well as a second target in the dbt profile. The 30-day period and $400 in credits should cover serving, Cortex, and a comparative test. Use short warehouse auto-suspend periods and avoid large warehouse sizes.
3. **Demo and documentation before the trial ends.** Once the trial ends, the environment disappears, so ADRs, screenshots, and video must be stored in the repository.
4. **A simpler source instead of Kafka.** A Python script drops JSON files into a Volume, and Auto Loader collects them. This preserves the same ingestion pattern.
5. **LLMs.** Genie, Agent Bricks, and some Cortex features may be unavailable or limited. An open-source model or low-cost external API in a notebook is an alternative for sentiment and topic classification; text-to-SQL can be implemented over the dbt Semantic Layer.

## Next Step

Define the implementation sequence so that Snowflake is used only in the final stage.
