
import os, time, json
from configs.settings import settings
try:
    from openai import OpenAI
    client = OpenAI(api_key=settings.OPENAI_API_KEY, base_url=settings.OPENAI_BASE_URL or None)
    use_responses = True
except Exception:
    client = None
    use_responses = False

def ask(prompt: str):
    if client is None:
        raise RuntimeError("OpenAI client not initialized")
    t0 = time.time()
    if use_responses:
        resp = client.responses.create(model=settings.OPENAI_MODEL, input=[{"role":"user","content":prompt}])
        text = resp.output_text
    else:
        from openai import OpenAI as _C
        _client = _C(api_key=settings.OPENAI_API_KEY, base_url=settings.OPENAI_BASE_URL or None)
        c = _client.chat.completions.create(model=settings.OPENAI_MODEL, messages=[{"role":"user","content":prompt}])
        text = c.choices[0].message.content
    return text.strip(), time.time() - t0

if __name__ == "__main__":
    out, dt = ask("Reply with a single sentence: say hello and state today is a smoke test.")
    print(json.dumps({"model": settings.OPENAI_MODEL, "latency_sec": round(dt,3), "output": out[:200]}, ensure_ascii=False, indent=2))
