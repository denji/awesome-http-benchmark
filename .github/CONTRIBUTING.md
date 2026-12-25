# Contributing

This list covers tools that **generate load against, measure or debug a target system**:
web services and APIs, network protocols, message brokers, databases, storage and clusters.

## What qualifies

A tool must do at least one of these:

- generate load and report throughput, latency or errors;
- capture, replay or shape traffic, or inject network faults for a test;
- send, assert, mock or inspect requests while testing or debugging a service.

## Out of scope

- MCP servers, AI agent wrappers, agent payment tools. An MCP interface is not a reason to list a tool.
- SEO, website speed or security scanners.
- CPU, GPU or memory benchmarks of the local machine, and in-language microbenchmark libraries.
- Monitoring and observability platforms that do not generate or analyze test traffic.
- Proxy, scraping or CAPTCHA-solving services and pages with affiliate links.
- General AI products that only mention testing.

## Minimum requirements

- Public repository, at least 90 days old, with a license and a commit in the last 12 months.
  It must not be a fork or archived.
- Documentation that shows how to run the tool against its target.
- Closed-source products are only accepted in _Desktop and web_ or _Hosted services_,
  must be usable for free, and are reviewed manually.
- Self-promotion is allowed if you say so.

Meeting the requirements does not guarantee inclusion.

## How to submit

1. Search the list and closed pull requests first.
2. Add **one** tool per pull request and change only `README.md`.
3. Use this format, in alphabetical order within the section:

   ```markdown
   - [name](https://github.com/owner/repo) - What it does, in one factual sentence. `Language`
   ```

4. Keep the description under 200 characters, without marketing words or emoji.
5. Fill in the pull request template. Unfilled or generated-and-unchecked submissions are closed.

Using AI to help you write is fine. You are responsible for every claim being true.

## Choosing a section

| Section | Use it for |
| --- | --- |
| HTTP load generators | CLI tools that drive HTTP traffic at a target |
| Load testing frameworks | Scripted scenarios, distributed platforms, libraries |
| Protocol and system benchmarks | gRPC, DNS, messaging, databases, storage, clusters and other targets |
| Traffic capture and replay | Record real traffic and send it again |
| Network fault and latency simulation | Inject latency, loss or failures |
| DoS simulation | Attack simulation for authorized testing |
| HTTP and API clients | Send requests by hand (CLI, TUI, GUI) |
| API testing and mocking | Assertions, regression suites, mock servers |
| Debugging and analysis | Inspect traffic, process or track results |
| Hosted services | SaaS offerings |

## Fixes

Dead links, renames and archived projects are welcome, one pull request per fix.

## Check locally

```sh
python3 .github/scripts/check_readme.py README.md
python3 -m unittest discover -s .github/scripts
```
