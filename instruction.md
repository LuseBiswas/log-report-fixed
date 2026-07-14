An Apache-style access log is available at `/app/access.log`. Analyze the traffic and
write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these keys:

- `total_requests` (integer): the total number of requests in the log (one per non-empty line).
- `unique_ips` (integer): the number of distinct client IP addresses (the first field of each line).
- `top_path` (string): the most frequently requested path (the path from the request line, e.g. `/index.html`).

Success criteria:

1. The file `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the number of requests in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` is the single most-requested path.
