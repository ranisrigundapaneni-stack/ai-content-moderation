# Agent Skills

The AI moderation agent provides the following core skills:

1. **Content Classification**
   - Analyzes a single piece of text and categorizes it as `SAFE`, `REVIEW`, or `BLOCK`.
2. **Rationale Generation**
   - Supplies a brief explanation for the classification decision, helping human moderators understand the reasoning.
3. **Confidence Scoring**
   - Returns a confidence score (0‑1) indicating how certain the model is about its prediction.
4. **Batch Processing** *(planned)*
   - Ability to handle multiple posts in a single request for efficient moderation of high‑volume streams.
5. **Language Detection** *(planned)*
   - Detects the language of the input text to route it to appropriate language‑specific models.
6. **Integration Hooks**
   - Simple HTTP API endpoints that can be invoked from web apps, mobile apps, or server‑side pipelines.

---

## Extensible Skill Set

Future extensions may include:
- **User‑specific moderation thresholds**
- **Real‑time moderation alerts**
- **Dashboard analytics**
- **Custom rule engine** for organization‑specific policies.
