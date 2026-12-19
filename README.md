# Forward-Deployed-Market-Intelligence-Project

Overview

A customer-facing market intelligence application built for a technology research team. The platform centralizes company monitoring, automates the collection of financial data and announcements, and enables researchers to query documents for answers grounded directly in underlying source evidence.

Problem Statement

Technology research teams spend significant time manually tracking target companies across fragmented financial databases, press releases, and internal reports. This project streamlines that workflow by unifying data ingestion and providing a reliable, source-cited search and Q&A interface.

The application will have five main capabilities:
1. Company workspace: users configure companies and topics they want
to monitor.
2. Data integrations: backend connectors retrieve information from ap-
proved APIs and permitted public sources.
3. Research library: normalized records and source documents are stored
and searchable.
4. AI research assistant: users ask questions and receive answers grounded
in retrieved documents, with citations.
5. Deployment and operations: the application is tested, containerized,
deployed, monitored, and documented.


Architecture & Tech Stack

(Update these placeholders with your exact tools)
• Language & Backend: Python, SQL, FastAPI
• Database & Storage: PostgreSQL (with pgvector for embeddings)
• Data Sources & APIs: yfinance
