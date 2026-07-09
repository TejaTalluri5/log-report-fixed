A web-server access log in Apache combined format is at /app/access.log. Parse it and write a summary to /app/report.json. Do not modify /app/access.log.

/app/report.json must be a single JSON object with exactly these three keys:

1. "total_requests": integer — the number of non-empty lines (log entries) in /app/access.log.
2. "unique_ips": integer — the count of distinct client IP addresses, where the client IP is the first whitespace-separated field of each line.
3. "top_path": string — the request path (the path token from the HTTP request line, e.g. "/index.html") that appears in the most log entries. If two or more paths are tied for the most requests, use the lexicographically smallest path.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
