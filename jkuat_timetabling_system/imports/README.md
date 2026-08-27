# Import pipeline

Supported source types:

- XLSX/XLS/CSV: pandas/openpyxl
- DOCX: python-docx
- PDF: pypdf for text-based PDFs

Recommended workflow:

Upload -> detect format -> extract -> normalize -> validate -> preview -> admin confirmation -> create/update records -> conflict detection.

Scanned/image-only PDFs should later use OCR. Do not directly trust extracted values; always show an import preview.
