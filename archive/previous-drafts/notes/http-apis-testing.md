# HTTP, APIs, Debugging & Testing Notes (Developer Essentials - P1)

> Status: Hosted on Study Hub. Pair with **MDN HTTP Guide**, **Postman Learning Center**, **pytest Docs**, and **VS Code Docs**.

## Overview
- **Covers**: HTTP request/response basics, status codes, REST & JSON, inspecting APIs, structured debugging, and unit testing with `pytest`.
- **Why it matters**: Virtually every modern app talks over HTTP/JSON, and good tests/debugging cut bug-fixing time drastically.
- **Prerequisites**: Basic Python (or C++) programming and terminal usage.
- **Outcomes**: Read HTTP responses fluently, test endpoints with `curl`/Postman, isolate bugs systematically, and write clean unit tests.

## 1. HTTP Request & Response Anatomy
- **Request**: Method (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) + URL/path + Headers (`Content-Type`, `Authorization`) + optional Body (often JSON).
- **Response**: Status code + Headers + Body.
- **Idempotency**: Repeating `GET`, `PUT`, or `DELETE` leaves the same state; `POST` typically creates a new resource each call.

## 2. Must-Know Status Codes

| Code | Meaning | Typical Cause |
| :--- | :--- | :--- |
| `200 OK` | Request succeeded | Normal GET/PUT response |
| `201 Created` | New resource created | Successful POST |
| `204 No Content` | Success, empty body | Successful DELETE |
| `301 / 302` | Redirect | Moved URL (permanent / temporary) |
| `400 Bad Request` | Invalid client payload | Missing/malformed JSON field |
| `401 Unauthorized` | Not authenticated | Missing or expired token |
| `403 Forbidden` | Authenticated, not allowed | Permission/role or WAF block |
| `404 Not Found` | Resource does not exist | Wrong URL or ID |
| `429 Too Many Requests` | Rate limited | Slow down / backoff |
| `500 / 502 / 503` | Server-side failure | Bug, bad gateway, downtime |

## 3. JSON Rules
- Keys **must** be double-quoted strings (`{"name": "Ada"}`).
- No trailing commas and no comments allowed in strict JSON.
- Types: string, number, boolean (`true`/`false`), `null`, array, object.

## 4. Inspecting APIs Quickly (`curl`)
```bash
# Check response headers only
curl -sI https://example.com

# Send JSON POST request
curl -X POST https://api.example.com/items \
  -H "Content-Type: application/json" \
  -d '{"name":"notebook"}'
```
Use Postman when you want saved collections, environment variables, and visual JSON inspection.

## 5. Systematic Debugging Loop
1. **Reproduce** with the smallest failing input.
2. **Read the exact error** and stack trace bottom-up (line number + type).
3. **Form a hypothesis** and inspect values (debugger breakpoints or targeted logs).
4. **Change one thing at a time**, re-run the reproducer.
5. **Add a regression test** so the bug cannot return silently.

## 6. Unit Testing with `pytest`
```python
import pytest

def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b

@pytest.mark.parametrize("a,b,expected", [(6, 3, 2.0), (-4, 2, -2.0)])
def test_divide_valid(a, b, expected):
    assert divide(a, b) == expected

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)
```
Run with `pytest -v`. Always test **normal**, **empty/zero**, **boundary**, and **invalid** inputs.

## 7. Quick Self-Check Questions
1. Difference between `401` and `403`?
   - Answer: `401` means identity is missing/invalid; `403` means you are recognized (or blocked) without permission.
2. Why is `{"a": 1,}` invalid JSON?
   - Answer: Strict JSON forbids trailing commas.
3. Why write regression tests after fixing a bug?
   - Answer: To prove the fix works and catch the same failure if future edits reintroduce it.

## External Resources
- MDN HTTP Guide: https://developer.mozilla.org/en-US/docs/Web/HTTP
- Postman Learning Center: https://learning.postman.com/
- pytest Documentation: https://docs.pytest.org/en/stable/
- VS Code Documentation: https://code.visualstudio.com/docs
