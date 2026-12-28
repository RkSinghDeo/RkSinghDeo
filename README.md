### Ramneek Singh

I'm an AWS data engineer. I build pipelines, lakehouses and the cost controls around them with Glue, Redshift, Lambda, PySpark, Airflow, Iceberg, Kinesis and Bedrock, all deployed with CDK. Portfolio and contact: [rksinghdeo.github.io](https://rksinghdeo.github.io).

**What I do**

- [FinOps Audit](https://rksinghdeo.github.io/finops.html): find where the AWS bill goes, hand over a fix list and the monitoring that keeps it fixed.
- [Serverless ETL Pipeline](https://rksinghdeo.github.io/realtime.html): pipelines that check data before it reaches the warehouse, alert on failure and replay cleanly.
- [Lakehouse Migration](https://rksinghdeo.github.io/lakehouse.html): move to S3 and Iceberg, run old and new side by side until they reconcile.
- [AI Data Agent](https://rksinghdeo.github.io/bedrock-agent.html): plain English questions answered from your own data, with guards on what the SQL may touch.

**Projects I'd start with**

- [aws-data-lakehouse](https://github.com/RkSinghDeo/aws-data-lakehouse): bronze, silver and gold on S3 with Iceberg, Glue PySpark jobs and dbt on Redshift Serverless.
- [aws-bedrock-data-agent](https://github.com/RkSinghDeo/aws-bedrock-data-agent): a Bedrock agent that writes Athena SQL over the gold layer, with a Lambda that blocks writes and PII tables first.
- [aws-cost-optimizer](https://github.com/RkSinghDeo/aws-cost-optimizer): nightly Cost Explorer export to Athena plus Lambda and Glue right-sizing checks.

Each one has CI that runs its tests and a `cdk synth`, so you can clone it and check it without an AWS account.

**Latest notes** from [aws-data-notes](https://github.com/RkSinghDeo/aws-data-notes), where every snippet runs in CI:

<!-- notes:start -->
- [list_objects_v2 stops at 1,000 keys and does not raise](https://github.com/RkSinghDeo/aws-data-notes/blob/main/lambda/list-objects-v2-stops-at-1000-keys.md) (2026-12-28)
- [A rolling 7 row window is not a 7 day window](https://github.com/RkSinghDeo/aws-data-notes/blob/main/redshift/rolling-7-rows-is-not-7-days.md) (2026-12-27)
- [\bpii\b does not match pii_customers](https://github.com/RkSinghDeo/aws-data-notes/blob/main/bedrock/word-boundary-misses-pii-tables.md) (2026-12-27)
<!-- notes:end -->

<sub>The notes list is rewritten once a day by `.github/workflows/notes.yml` from the aws-data-notes index.</sub>
