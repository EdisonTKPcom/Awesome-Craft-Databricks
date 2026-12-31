<div align="center">

# Awesome Craft Databricks [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.

<img src="assets/craft-databricks.svg" alt="Pixel-art dusk workshop with stacked data layers, a catalog ledger and a SQL terminal on a workbench, labelled CRAFT DATABRICKS" width="100%">

![Tools](https://img.shields.io/badge/tools-49-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-127.8k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Databricks?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Databricks?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks/commits/main)

</div>

The Databricks cloud platform itself is a proprietary service and is not an entry. This list covers open-source compute, storage, catalog, training, SDK, CLI, connector, infrastructure-as-code and Labs tooling in that ecosystem. Descriptions come from each project's own README, or from in-repo documentation when the README only points there. Many official CLI, extension and Labs repositories use the Databricks License, which is not an OSI licence and limits use to Databricks services; those are flagged in the entry text. Databricks Labs projects are provided for exploration only and are not formally supported with SLAs. The official databricks/dbrx repository and the official DBRX weight repositories are no longer public, so DBRX is not listed, and community re-uploads are not listed either. The legacy databricks/databricks-cli Python CLI is superseded by databricks/cli and is not listed. General lakehouse formats such as Apache Iceberg, Apache Hudi and Apache Polaris are not listed here. Related NVIDIA RAPIDS libraries are listed in Awesome Craft CUDA. Every GitHub entry below was checked on 2026-11-27.

## Contents

- [Dashboard](#dashboard)
- [Lakehouse and Spark](#lakehouse-and-spark)
- [Delta connectors and lakehouse interop](#delta-connectors-and-lakehouse-interop)
- [MLflow and Mosaic AI](#mlflow-and-mosaic-ai)
- [SDKs, CLIs and IDE tools](#sdks-clis-and-ide-tools)
- [SQL connectors](#sql-connectors)
- [Infrastructure as code and bundles](#infrastructure-as-code-and-bundles)
- [Databricks Labs](#databricks-labs)
- [Agents, apps and MCP](#agents-apps-and-mcp)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">49</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">127.8k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">47.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">36/49</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">9</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-27. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-27. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-27. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">127.8k</span>) and combined forks (<span class="ev-est">47.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (49 of 49 entries for stars, 49 of 49 for forks).
- Pushed in the last 30 days (<span class="ev-est">36/49</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-28. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Apache Spark</b></td><td>Lakehouse and Spark</td><td align="right"><span class="ev-fact">44.6k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>MLflow</b></td><td>MLflow and Mosaic AI</td><td align="right"><span class="ev-fact">29.0k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Dolly</b></td><td>MLflow and Mosaic AI</td><td align="right"><span class="ev-fact">10.8k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">4</td><td><b>Delta Lake</b></td><td>Lakehouse and Spark</td><td align="right"><span class="ev-fact">9.1k</span></td><td><code>████</code></td></tr>
<tr><td align="center">5</td><td><b>Composer</b></td><td>MLflow and Mosaic AI</td><td align="right"><span class="ev-fact">5.5k</span></td><td><code>██</code></td></tr>
<tr><td align="center">6</td><td><b>LLM Foundry</b></td><td>MLflow and Mosaic AI</td><td align="right"><span class="ev-fact">4.5k</span></td><td><code>██</code></td></tr>
<tr><td align="center">7</td><td><b>Unity Catalog</b></td><td>Lakehouse and Spark</td><td align="right"><span class="ev-fact">3.6k</span></td><td><code>██</code></td></tr>
<tr><td align="center">8</td><td><b>delta-rs</b></td><td>Delta connectors and lakehouse interop</td><td align="right"><span class="ev-fact">3.4k</span></td><td><code>██</code></td></tr>
<tr><td align="center">9</td><td><b>Koalas</b></td><td>Lakehouse and Spark</td><td align="right"><span class="ev-fact">3.4k</span></td><td><code>██</code></td></tr>
<tr><td align="center">10</td><td><b>MegaBlocks</b></td><td>MLflow and Mosaic AI</td><td align="right"><span class="ev-fact">1.6k</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Lakehouse and Spark" : 61654
    "Delta connectors and lakehouse interop" : 5317
    "MLflow and Mosaic AI" : 52941
    "SDKs, CLIs and IDE tools" : 1425
    "SQL connectors" : 411
    "Infrastructure as code and bundles" : 2213
    "Databricks Labs" : 3119
    "Agents, apps and MCP" : 735
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-25-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-24-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you depend on it. The Databricks License is not OSI-approved and restricts use to Databricks services. Mixed-licence repositories, other non-OSI licences, read-only mirrors, deprecated, archived and stale projects are flagged in the entry text.

## Lakehouse and Spark

Open compute, storage and catalog projects at the centre of a Databricks lakehouse. The Databricks cloud platform itself is not an entry. Koalas is listed only as the historical pandas API, which now ships in Apache Spark.


- [Apache Spark](https://github.com/apache/spark) - A unified analytics engine for large-scale data processing, with APIs in Scala, Java, Python and R (the R API is deprecated), plus Spark SQL, the pandas API on Spark, MLlib, GraphX and Structured Streaming. ![Stars](https://img.shields.io/github/stars/apache/spark?style=flat-square&label=%E2%AD%90)
- [Delta Lake](https://github.com/delta-io/delta) - An open-source storage framework for building a lakehouse architecture, with compute-engine support that the README lists as including Spark, PrestoDB, Flink, Trino and Hive, and APIs for Scala, Java, Rust, Ruby and Python. ![Stars](https://img.shields.io/github/stars/delta-io/delta?style=flat-square&label=%E2%AD%90)
- [Delta Sharing](https://github.com/delta-io/delta-sharing) - An open REST protocol for secure real-time exchange of large datasets, so organizations can share access to part of a cloud dataset using storage systems such as S3, ADLS or GCS. ![Stars](https://img.shields.io/github/stars/delta-io/delta-sharing?style=flat-square&label=%E2%AD%90)
- [Koalas](https://github.com/databricks/koalas) - A pandas DataFrame API on top of Apache Spark. The README says the project is deprecated and in maintenance mode, because the pandas API has been included in PySpark since Apache Spark 3.2, and that Koalas supports Spark 3.1 and below. This snapshot last saw a push on 2023-09-21. Stale: last push 2024-03-20, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/databricks/koalas?style=flat-square&label=%E2%AD%90)
- [Unity Catalog](https://github.com/unitycatalog/unitycatalog) - An open multimodal catalog for tables, files, functions and AI models, with an Apache 2.0 implementation, an OpenAPI specification, and compatibility with the Hive metastore API and Iceberg REST catalog API. It is a Linux Foundation LF AI and Data sandbox project. ![Stars](https://img.shields.io/github/stars/unitycatalog/unitycatalog?style=flat-square&label=%E2%AD%90)

## Delta connectors and lakehouse interop

Native Delta implementations, a Kafka ingest daemon, and GPU-accelerated Spark plugins. Apache Iceberg, Apache Hudi and Apache Polaris are general lakehouse projects and are not listed here. Related NVIDIA RAPIDS libraries are listed in Awesome Craft CUDA.


- [cuDF for Spark](https://github.com/NVIDIA/cudf-spark) - A plugin library that uses NVIDIA cuDF to accelerate Apache Spark on GPUs. The repository was previously published as NVIDIA/spark-rapids. The licence file dual-licenses source code under Apache-2.0 and documentation and skills under CC-BY-4.0, which is not an OSI licence. Related RAPIDS libraries are listed in Awesome Craft CUDA. ![Stars](https://img.shields.io/github/stars/NVIDIA/cudf-spark?style=flat-square&label=%E2%AD%90)
- [cuML Spark](https://github.com/NVIDIA/cuml-spark) - GPU-accelerated distributed machine learning on Apache Spark, with PySpark ML-compatible algorithms powered by cuML. The repository was previously published as NVIDIA/spark-rapids-ml. Related RAPIDS libraries are listed in Awesome Craft CUDA. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuml-spark?style=flat-square&label=%E2%AD%90)
- [Delta Kernel](https://github.com/delta-io/delta-kernel-rs) - An experimental Rust and C library for building Delta connectors that can read and write Delta tables without implementing the protocol details, described as the Rust/C equivalent of the Java Delta Kernel. It currently supports reads and experimental writes, with only blind appends on the write path. ![Stars](https://img.shields.io/github/stars/delta-io/delta-kernel-rs?style=flat-square&label=%E2%AD%90)
- [delta-rs](https://github.com/delta-io/delta-rs) - A native Rust library for Delta Lake, with bindings to Python. ![Stars](https://img.shields.io/github/stars/delta-io/delta-rs?style=flat-square&label=%E2%AD%90)
- [Kafka Delta Ingest](https://github.com/delta-io/kafka-delta-ingest) - A daemon for streaming data through Apache Kafka into Delta Lake. ![Stars](https://img.shields.io/github/stars/delta-io/kafka-delta-ingest?style=flat-square&label=%E2%AD%90)

## MLflow and Mosaic AI

MLflow and the MosaicML training libraries now maintained around Databricks. Archived repositories and model-licence notes are flagged. The official databricks/dbrx repository is no longer public, so DBRX is not listed.


- [Composer](https://github.com/mosaicml/composer) - An open-source deep learning training library by MosaicML, built on PyTorch, for implementing distributed training workflows on large-scale clusters. This repository is archived on GitHub. This snapshot last saw a push on 2026-04-29. ![Stars](https://img.shields.io/github/stars/mosaicml/composer?style=flat-square&label=%E2%AD%90)
- [Dolly](https://github.com/databrickslabs/dolly) - An instruction-following language model based on Pythia-12B and fine-tuned on the databricks-dolly-15k corpus generated by Databricks employees. The repository is Apache-2.0, the instruction corpus is released under CC-BY-SA, and the README says the model is licensed for commercial use. Weights are published on Hugging Face as databricks/dolly-v2-12b. This snapshot last saw a push on 2023-06-30. Stale: last push 2023-06-30, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/databrickslabs/dolly?style=flat-square&label=%E2%AD%90)
- [LLM Foundry](https://github.com/mosaicml/llm-foundry) - Code for training, fine-tuning, evaluating and deploying LLMs for inference with Composer and the MosaicML platform. This repository is archived on GitHub. This snapshot last saw a push on 2026-03-25. ![Stars](https://img.shields.io/github/stars/mosaicml/llm-foundry?style=flat-square&label=%E2%AD%90)
- [MegaBlocks](https://github.com/databricks/megablocks) - A lightweight library for mixture-of-experts training, with dropless-MoE and standard MoE layers, and integration with Megatron-LM. This repository is archived on GitHub. This snapshot last saw a push on 2026-03-25. ![Stars](https://img.shields.io/github/stars/databricks/megablocks?style=flat-square&label=%E2%AD%90)
- [MLflow](https://github.com/mlflow/mlflow) - An open-source platform for debugging, evaluating, monitoring and optimizing AI applications, covering agents, LLMs and ML models. ![Stars](https://img.shields.io/github/stars/mlflow/mlflow?style=flat-square&label=%E2%AD%90)
- [NeoMundi MLflow integration](https://github.com/neomundi-io/neomundi-integrations/tree/main/integrations/mlflow) - Attaches AI behavior measurements to model calls traced by MLflow. ![Stars](https://img.shields.io/github/stars/neomundi-io/neomundi-integrations?style=flat-square)
- [Streaming](https://github.com/mosaicml/streaming) - A StreamingDataset library for training on large datasets from cloud storage, designed for multi-node distributed training and usable as a drop-in replacement for a PyTorch IterableDataset, with support for images, text, video and multimodal data. ![Stars](https://img.shields.io/github/stars/mosaicml/streaming?style=flat-square&label=%E2%AD%90)

## SDKs, CLIs and IDE tools

Official SDKs, the current Databricks CLI, the VS Code extension, and an R toolkit. Several GitHub trees are read-only mirrors of an internal monorepo, flagged below. The legacy databricks/databricks-cli Python CLI is not listed.


- [Brickster](https://github.com/databrickslabs/brickster) - An R toolkit for Databricks, including wrappers for Databricks APIs. ![Stars](https://img.shields.io/github/stars/databrickslabs/brickster?style=flat-square&label=%E2%AD%90)
- [Databricks CLI](https://github.com/databricks/cli) - The current Databricks command-line interface, packaged as a dependency-free binary. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databricks/cli?style=flat-square&label=%E2%AD%90)
- [Databricks SDK for Go](https://github.com/databricks/databricks-sdk-go) - A Go SDK that covers the public Databricks REST API. The README marks it Beta and says the GitHub repository is a read-only mirror maintained from Databricks' internal monorepo. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sdk-go?style=flat-square&label=%E2%AD%90)
- [Databricks SDK for Java](https://github.com/databricks/databricks-sdk-java) - A Java SDK that covers the public Databricks REST API. The README marks it Beta. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sdk-java?style=flat-square&label=%E2%AD%90)
- [Databricks SDK for Python](https://github.com/databricks/databricks-sdk-py) - A Python SDK that covers the public Databricks REST API. The README marks it Beta and says the GitHub repository is a read-only mirror published from Databricks' internal repository with each release. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sdk-py?style=flat-square&label=%E2%AD%90)
- [Databricks VS Code extension](https://github.com/databricks/databricks-vscode) - Source code for the Databricks extension for Visual Studio Code, including the marketplace extension and its public type definitions. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databricks/databricks-vscode?style=flat-square&label=%E2%AD%90)

## SQL connectors

Official drivers and a CLI for Databricks SQL warehouses and clusters.


- [Databricks JDBC Driver](https://github.com/databricks/databricks-jdbc) - A JDBC driver that provides connectivity to a Databricks SQL warehouse, compatible with Java 11 and higher. ![Stars](https://img.shields.io/github/stars/databricks/databricks-jdbc?style=flat-square&label=%E2%AD%90)
- [Databricks SQL CLI](https://github.com/databricks/databricks-sql-cli) - A command-line interface for Databricks SQL, with auto-completion and syntax highlighting, in the dbcli family. The licence file restricts use to the Databricks platform services under a customer agreement, and is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sql-cli?style=flat-square&label=%E2%AD%90)
- [Databricks SQL Connector for Go](https://github.com/databricks/databricks-sql-go) - A database/sql driver for Databricks SQL that connects to SQL warehouses and clusters and runs queries through Go's standard database/sql interface. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sql-go?style=flat-square&label=%E2%AD%90)
- [Databricks SQL Connector for Node.js](https://github.com/databricks/databricks-sql-nodejs) - A JavaScript driver for applications that connect to Databricks clusters and SQL warehouses. The README says the project is a fork of Hive Driver and connects via the Thrift API. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sql-nodejs?style=flat-square&label=%E2%AD%90)
- [Databricks SQL Connector for Python](https://github.com/databricks/databricks-sql-python) - A Thrift-based Python connector for Databricks clusters and SQL warehouses, with no ODBC or JDBC dependency, conforming to the Python DB API 2.0 specification and using Arrow as the data-exchange format. ![Stars](https://img.shields.io/github/stars/databricks/databricks-sql-python?style=flat-square&label=%E2%AD%90)

## Infrastructure as code and bundles

Terraform and Pulumi providers, a dbt adapter, bundle examples, and the deprecated dbx CLI.


- [Bundle examples](https://github.com/databricks/bundle-examples) - Examples of Declarative Automation Bundles, formerly discussed as Databricks Asset Bundles. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2026-10-26. ![Stars](https://img.shields.io/github/stars/databricks/bundle-examples?style=flat-square&label=%E2%AD%90)
- [dbt-databricks](https://github.com/databricks/dbt-databricks) - A dbt adapter that enables dbt to work with Databricks, based on dbt-spark. ![Stars](https://img.shields.io/github/stars/databricks/dbt-databricks?style=flat-square&label=%E2%AD%90)
- [dbx](https://github.com/databrickslabs/dbx) - A CLI for development and advanced Databricks workflows, also called Databricks CLI eXtensions. The README says the project is no longer actively maintained and recommends Databricks Asset Bundles for CI/CD. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2025-04-22. ![Stars](https://img.shields.io/github/stars/databrickslabs/dbx?style=flat-square&label=%E2%AD%90)
- [Pulumi Databricks](https://github.com/pulumi/pulumi-databricks) - A Pulumi resource provider for managing Databricks resources, published in the standard Pulumi packaging formats. ![Stars](https://img.shields.io/github/stars/pulumi/pulumi-databricks?style=flat-square&label=%E2%AD%90)
- [Terraform Databricks examples](https://github.com/databricks/terraform-databricks-examples) - Examples of deploying Databricks workspaces and resources on Azure, AWS and GCP with the Databricks Terraform provider, plus CI/CD pipeline examples for Azure DevOps and GitHub Actions. The licence file is Apache-2.0. This snapshot last saw a push on 2026-08-12. ![Stars](https://img.shields.io/github/stars/databricks/terraform-databricks-examples?style=flat-square&label=%E2%AD%90)
- [Terraform Provider for Databricks](https://github.com/databricks/terraform-provider-databricks) - A Terraform provider for Databricks, for Terraform 1.1.5 or newer. The README says the GitHub repository is a read-only mirror of the provider's source, published from Databricks' internal monorepo, and does not accept pull requests. The licence file is Apache-2.0. ![Stars](https://img.shields.io/github/stars/databricks/terraform-provider-databricks?style=flat-square&label=%E2%AD%90)

## Databricks Labs

Experimental Labs tools for migration, data quality, testing, geospatial work and Unity Catalog enablement. Labs projects are provided for exploration only and are not formally supported with SLAs. Many use the Databricks License, which is not OSI-approved, flagged below.


- [Blueprint](https://github.com/databrickslabs/blueprint) - A Python baseline for Databricks Labs projects, with sources validated by mypy and pylint, including pathlib-like workspace interfaces and helpers for app installation. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/blueprint?style=flat-square&label=%E2%AD%90)
- [dbldatagen](https://github.com/databrickslabs/dbldatagen) - A Python library for generating synthetic data in a Databricks environment using Spark, for testing, benchmarking, demos and other uses. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2026-10-26. ![Stars](https://img.shields.io/github/stars/databrickslabs/dbldatagen?style=flat-square&label=%E2%AD%90)
- [DiscoverX](https://github.com/databrickslabs/discoverx) - A toolkit for Lakehouse administration that automates tasks which require inspecting or applying operations to a large number of Lakehouse assets. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2025-04-30. ![Stars](https://img.shields.io/github/stars/databrickslabs/discoverx?style=flat-square&label=%E2%AD%90)
- [DQX](https://github.com/databrickslabs/dqx) - A data-quality framework for validating PySpark DataFrames and tables, including streaming and standard DataFrames. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/dqx?style=flat-square&label=%E2%AD%90)
- [GeoBrix](https://github.com/databrickslabs/geobrix) - A Databricks Labs spatial library for raster, discrete global grid and vector format I/O, callable from SQL, Python, Unity Catalog SQL or Scala, and described as the modern successor to Databricks Labs Mosaic. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/geobrix?style=flat-square&label=%E2%AD%90)
- [Lakebridge](https://github.com/databrickslabs/lakebridge) - A toolkit for SQL migrations to Databricks, covering landscape assessment, SQL and ETL translation, and post-migration data reconciliation. The product summary is from the project's in-repo documentation, which the README links to. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/lakebridge?style=flat-square&label=%E2%AD%90)
- [lsql](https://github.com/databrickslabs/lsql) - A lightweight SQL execution wrapper on top of the Databricks SDK for Python. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/lsql?style=flat-square&label=%E2%AD%90)
- [Mosaic](https://github.com/databrickslabs/mosaic) - An extension to Apache Spark for processing large-scale geospatial data. The README says Databricks Labs Mosaic reaches end of support with Databricks Runtime 13.3 in August 2026 and points existing and new users to GeoBrix. This repository is archived on GitHub. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2026-04-27. ![Stars](https://img.shields.io/github/stars/databrickslabs/mosaic?style=flat-square&label=%E2%AD%90)
- [Ontos](https://github.com/databrickslabs/ontos) - A data governance and management platform built for Unity Catalog, with tools for data products, data contracts and datasets following Data Mesh principles and the Open Data Contract and Open Data Product standards. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/ontos?style=flat-square&label=%E2%AD%90)
- [pytester](https://github.com/databrickslabs/pytester) - A library of PyTest fixtures for writing integration tests against a Databricks workspace, built on the Databricks SDK for Python and incubated in the UCX project. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/pytester?style=flat-square&label=%E2%AD%90)
- [SDP Meta](https://github.com/databrickslabs/sdp-meta) - A metadata-driven framework for Lakeflow Spark Declarative Pipelines, where Bronze and Silver pipelines are defined in a JSON or YAML onboarding file and a generic Declarative Pipeline builds the processing graph at runtime. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/sdp-meta?style=flat-square&label=%E2%AD%90)
- [Tempo](https://github.com/databrickslabs/tempo) - A suite of abstractions and functions on top of PySpark for manipulating timeseries data. The README says the Scala version of Tempo is deprecated and no longer in development. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2026-07-06. ![Stars](https://img.shields.io/github/stars/databrickslabs/tempo?style=flat-square&label=%E2%AD%90)
- [UCX](https://github.com/databrickslabs/ucx) - A toolkit for enabling Unity Catalog in a Databricks workspace, with commands and workflows to migrate tables and views and to rewrite dashboards, jobs and notebooks to use the migrated assets. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databrickslabs/ucx?style=flat-square&label=%E2%AD%90)

## Agents, apps and MCP

Official agent skills, Databricks Apps templates, and the experimental Labs MCP servers. Managed MCP endpoints hosted in the Databricks product are not open-source entries.


- [Databricks Agent Skills](https://github.com/databricks/databricks-agent-skills) - Skills and agent plugins for Databricks AI Tools, giving coding agents guidance for apps, jobs, data pipelines, Lakebase, Model Serving and Declarative Automation Bundles. The README says they can be installed with the Databricks CLI via databricks aitools install. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databricks/databricks-agent-skills?style=flat-square&label=%E2%AD%90)
- [Databricks App Templates](https://github.com/databricks/app-templates) - Pre-built templates for creating Databricks Apps, including hello-world apps and agent templates. The licence file is the Databricks License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/databricks/app-templates?style=flat-square&label=%E2%AD%90)
- [Databricks Labs MCP](https://github.com/databrickslabs/mcp) - An experimental collection of Model Context Protocol servers for fetching enterprise data and automating developer actions on Databricks. The README marks the Unity Catalog server as deprecated in favour of managed MCP servers, and says the developer-tools server is under construction and not yet usable. The licence file is the Databricks License, which is not an OSI licence. This snapshot last saw a push on 2026-10-26. ![Stars](https://img.shields.io/github/stars/databrickslabs/mcp?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware. Neuralink device firmware is not open source.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software. This list does not claim that unidentified sightings are extraterrestrial.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Databricks&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Databricks&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
