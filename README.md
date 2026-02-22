# Derived Adaptive Process Learning

Derived project from `adaptive-process-governor`.

Adds learning from user close/keep decisions to adjust close threshold automatically.

## Usage

```bash
python main.py \
  --processes '[{"name":"chrome.exe","rss_mb":1500,"cpu_pct":5}]' \
  --decisions '[{"score":5,"decision":"close"},{"score":2,"decision":"keep"}]'
```
