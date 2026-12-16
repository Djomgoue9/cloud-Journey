import json
import yaml

with open("config.yaml", encoding="utf-8") as f:
  data = yaml.safe_load(f)
with open("config_converti.json", "w", encoding="utf-8") as f:
  json.dump(data, f, indent=2, ensure_ascii=False)
print("Conversion OK") 
