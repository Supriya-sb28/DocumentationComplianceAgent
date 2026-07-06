import os

print("=" * 50)
print("Documentation Compliance Agent")
print("=" * 50)

print("\nStep 1 : Parsing PDF")
os.system("python parser/pdf_parser.py")

print("\nStep 2 : Capturing Screenshots")
os.system("python extractor/scraper.py")

print("\nStep 3 : Extracting UI")
os.system("python extractor/ui_extractor.py")

print("\nStep 4 : Building Vector DB")
os.system("python rag/embeddings.py")

print("\nStep 5 : Comparing")
os.system("python agent/comparator.py")

print("\nStep 6 : Generating Report")
os.system("python report/report_generator.py")

print("\nProject Completed Successfully!")