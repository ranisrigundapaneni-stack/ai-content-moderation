# Agent Overview

This repository contains an AI Content Moderation System. The **agent** is responsible for:

- Receiving user posts as input.
- Analyzing the text using natural‑language models.
- Classifying the content into one of the predefined categories: `SAFE`, `REVIEW`, or `BLOCK`.
- Providing a short rationale for the decision.

The agent runs as a lightweight Python service that can be integrated into web or mobile front‑ends. It exposes a simple HTTP API:

```http
POST /classify
Content-Type: application/json

{"text": "Your post text here"}
```

The response includes the classification label and an optional confidence score.

---

## Future Extensions

- Add language detection.
- Support batch processing of multiple posts.
- Integrate with moderation dashboards.
