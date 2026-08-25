# pg-gh-3

This is a **learning and experimentation project** — not a production application.

The goal is to try out AI coding tools (Claude Code, GitHub Copilot) and GitHub
features (GitHub Actions, GitHub Agentic Workflows) on some small, disposable
sample apps. Don't expect production-grade code, architecture, or test coverage
here — favor simple, easy-to-follow changes over "correct" engineering practices.

## Layout

The subdirectories are unrelated dummy/sample apps used as playgrounds, written
in different languages:

- `app-go-gin` — Go, Gin web framework
- `app-hw-go` — Go, "hello world" style app
- `app-hw-python` — Python, "hello world" style app
- `app-java-sb` — Java, Spring Boot (multi-module: `collector-a-to-c`, `common`)
- `k8s-manifest` — Kubernetes manifests
- `.github` — GitHub Actions / Agentic Workflows used for experimentation
