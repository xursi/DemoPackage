import os
import sys
import json

# Add paths to sys.path
current_dir = os.path.dirname(os.path.dirname(__file__))
sys.path.append(current_dir)
sys.path.append(os.path.join(current_dir, "apps", "mock_sdks"))

from src.models.PackageModel import PackageModel as Package

# Output schema to DemoPackage/data.json
output_path = os.path.join(current_dir, "data.json")

with open(output_path, "w", encoding="utf-8") as f:
    f.write(Package.schema_json(indent=2))

print("Schema generated successfully at:", output_path)
