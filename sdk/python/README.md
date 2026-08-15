# reviewgate Python SDK

Minimal stdlib-only HTTP client for the reviewgate control plane.

```python
from reviewgate_client import ReviewgateClient

client = ReviewgateClient(base_url="http://localhost:8000")
print(client.health())
result = client.review(diff_text, target="my-pr")
print(result.verdict, result.score, len(result.findings))
```
