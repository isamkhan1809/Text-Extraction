# test.py
# Runs domain_data_pipeline.py locally (no Docker)
# Outputs JSON file visible in VS Code File Explorer

from text_extractor import generate_domain_training_data
import os

# Base directory = where this script is located
base_dir = os.path.dirname(__file__)

# Input folder (put your documents here)
input_dir = os.path.join(base_dir, "input")

# Output folder (JSON will be saved here)
output_dir = os.path.join(base_dir, "output")

# Make sure the output folder exists
os.makedirs(output_dir, exist_ok=True)

# Automatically detect all supported files
SUPPORTED_EXTS = (".pdf", ".docx", ".pptx", ".xlsx", ".txt", ".md", ".html", ".htm")
sources = []

if os.path.exists(input_dir):
    for file_name in os.listdir(input_dir):
        if file_name.lower().endswith(SUPPORTED_EXTS):
            full_path = os.path.join(input_dir, file_name)
            sources.append((full_path, "Local_Documents"))

# Add paths to downloaded files
# Optionally add a URL source too
sources.append(("paths or URL", "source e.g FCA"))

# Output JSON file (saved inside project so VS Code can see it)
output_file = os.path.join(output_dir, "fca_data.json")

# Run the pipeline
print("Extracting text and generating training data...")
generate_domain_training_data(sources, output_file)
print(f"Output saved: {output_file}")

# Automatically open the file in VS Code if available
try:
    os.system(f"{output_file}")
except Exception:
    pass
