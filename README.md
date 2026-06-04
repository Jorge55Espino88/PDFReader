# 📄 Automated PDF Text Extractor & Word Frequency Engine

An enterprise-grade Python utility built to programmatically parse PDF documents, handle binary text extraction, and execute high-performance text analysis. Leveraging `PyPDF2` and native regular expressions (`re`), the engine sanitizes raw strings and generates structured data matrices detailing character counts, overall word density, and token frequency tracking.

---

## ⚡ Technical Highlights

### 1. 🛡️ Fault-Tolerant Binary Stream Ingestion
The utility handles file system interactions using Python's context managers (`with open`), ensuring binary streams (`'rb'`) are safely terminated post-execution. It incorporates full structural validation blocks (`try-except`) to safely intercept missing assets (`FileNotFoundError`) without causing terminal execution crashes.

### 2. 🧹 Regex-Powered Lexical Tokenization
Instead of using basic string splitting that fails against complex punctuation, the analysis module deploys a strict regular expression matrix (`re.split(r'\s+|[,;:?!.-]\s*', ...)`). This tokenizes the text while neutralizing structural delimiters, whitespace clusters, and special signs to isolate clean alphanumeric words.

### 3. 📊 Optimized Frequency Auditing
The engine utilizes a high-performance hash map structure via `collections.Counter` to catalog word occurrences across multi-page document structures. The reporting pipeline is fully isolated outside the page-traversal loops, outputting a sanitized executive metric breakdown directly to the console.

---

## 🏗️ Structural Architecture
03PDFReader/
│
├── main.py          # PDF streaming logic, regex tokenization, and metrics
└── README.md        # Technical architecture and manual

⚙️ Execution & Deployment
1. Place your target document in the working directory and reference it inside the core routine (default is sample.pdf).

2. Execute the engine from your terminal:
python main.py
3. The application will scan the file tree, process all available pages sequentially, and print the character inventory alongside a tabular list of the top 5 most common words.

Developed with 💻, ☕, and clean Python logic. Clear the logs and enjoy the metrics!