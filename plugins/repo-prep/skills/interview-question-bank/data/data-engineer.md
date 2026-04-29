# Interview Question Bank: Data Engineer

**Role slug:** `data-engineer`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Walk me through the tradeoffs between batch and streaming pipelines. When would you choose each for a new pipeline?
2. How do you think about data partitioning strategy for a large fact table? What are the query patterns that drive the decision?
3. What's the difference between a data warehouse and a data lake? When does the distinction matter in practice?
4. Walk me through how you'd design an idempotent pipeline — what does idempotency mean in ETL, and how do you achieve it?
5. How do you approach schema evolution in a pipeline where upstream systems change their schemas without notice?
6. What's the difference between row-based and columnar storage? When does the choice matter for query performance?
7. Walk me through how you'd implement SCD Type 2 (slowly changing dimensions) — when is it the right pattern?
8. How do you think about data quality enforcement — where in the pipeline do you validate, and what triggers an alert vs. a pipeline failure?
9. What's the difference between ELT and ETL, and how has the shift toward ELT changed how you design pipelines?
10. Walk me through how you'd design a data pipeline that needs to be auditable — where did this record come from and when was it processed?
11. How do you think about backfilling a pipeline — what are the challenges and what's your approach for large datasets?
12. What's the difference between Hive-style partitioning and Apache Iceberg's metadata-based partitioning? When does it matter?
13. Walk me through how you'd debug a pipeline that's producing incorrect aggregates — what's your investigation strategy?

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. How has the data lakehouse architecture (Delta Lake, Iceberg, Hudi) changed how you think about the warehouse vs. lake tradeoff?
2. What's your take on dbt's position in the modern data stack — what does it solve and where does it fall short?
3. How has the shift toward streaming-first architectures (Kafka, Flink, Materialize) changed the way you think about real-time vs. batch?
4. What's your opinion on data contracts — what problem do they solve and what's the overhead of implementing them?
5. How has the emergence of compute-storage separation (Snowflake, BigQuery, Databricks) changed how you think about infrastructure sizing?
6. What's your take on the rise of semantic layers (Looker, Cube, MetricFlow) — what problem do they solve at the data layer?
7. How do you think about the "reverse ETL" pattern — syncing data warehouse data back to operational systems? When does it make sense?
8. What has changed about how you approach orchestration now that tools like Dagster and Prefect have matured beyond Airflow?
9. How has the push for data observability (Monte Carlo, Bigeye) changed what you monitor in production pipelines?
10. What's your opinion on the use of LLMs for data engineering tasks — data transformation, documentation, anomaly explanation?
11. How has the "data mesh" concept changed how teams think about data ownership in larger organizations?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. Design a pipeline that ingests clickstream events from a web app and makes them available for both real-time dashboards and historical analysis.
2. Your pipeline is processing 10TB of data daily and taking 6 hours. Walk me through your optimization approach.
3. A business analyst reports that a key metric looks wrong. Walk me through how you'd investigate whether it's a data issue or a logic issue.
4. Design a data model for a multi-tenant SaaS product where each tenant has different data volumes and query patterns.
5. You need to migrate a 5-year-old data warehouse to a modern platform with minimal disruption to existing reports. What's your approach?
6. Design a pipeline that needs to join a real-time stream with a historical fact table that's updated daily.
7. A pipeline that was working fine starts failing after a data volume increase. Walk me through your investigation.
8. You need to expose a dataset to data scientists who want to run exploratory queries but shouldn't have access to PII. How do you design this?
9. Design a data quality monitoring system for a pipeline where data is supplied by a third party with variable quality.
10. Walk me through how you'd implement a pipeline that needs to process late-arriving data correctly.

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. Walk me through how fan-out joins (Cartesian products, missing join keys) cause pipeline explosions. How do you catch this in development?
2. What's the most common mistake when designing a pipeline that reads from a source with DELETE/UPDATE operations?
3. What goes wrong when you don't implement proper windowing in a streaming pipeline — what's the failure mode and how do you fix it?
4. Walk me through how silent data corruption (bad aggregates with no errors) can happen in a pipeline and what practices prevent it.
5. What's wrong with using `SELECT *` in a production pipeline transformation? What specific failures does it cause?
6. Walk me through how a missing partition filter caused a massive unexpected bill or job failure in a cloud data warehouse.
7. What are the failure modes when orchestrating many interdependent pipelines without proper dependency management?
8. What happens when you don't account for time zone handling consistently across a data pipeline? Give a specific failure scenario.
9. Walk me through what breaks when you don't implement pipeline idempotency and you need to rerun a failed job.
10. What are the signs that a data model was designed by engineers without input from the analysts who will use it?
