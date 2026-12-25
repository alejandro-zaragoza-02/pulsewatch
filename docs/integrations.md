# Optional Codex integrations

Configure only tools that solve a real workflow. Review each provider and grant minimum permissions. Do not expose production credentials, private code or sensitive data to unapproved services.

## Useful plugins

- **Superpowers**: additional engineering workflows, planning and TDD; compare against the included skills and avoid conflicting instructions.
- **Context7**: current library documentation.
- **GitHub**: issues, pull requests and CI investigation.
- **Figma**: design context when building frontend interfaces.
- **Vercel**: deployment workflows for compatible web projects.

Browse the [plugin directory](https://chatgpt.com/plugins). Availability depends on platform, account and policy.

## Optional MCP servers

With Node.js available, review the official package before installing; for repeatable environments, pin a reviewed version rather than using a floating package version.

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
codex mcp add playwright -- npx -y @playwright/mcp@latest
codex mcp list
```

Do not install the same capability twice if an existing plugin already provides it. Playwright may require extra browser/runtime setup; follow the provider's docs and test only authorized environments.

- [Context7](https://github.com/upstash/context7)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [GitHub MCP](https://github.com/github/github-mcp-server)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [Sentry MCP](https://docs.sentry.io/product/sentry-mcp/)
- [OpenAI Docs MCP](https://developers.openai.com/learn/docs-mcp)

## Official Codex documentation

- [Project guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Configuration](https://learn.chatgpt.com/docs/config-file/config-basic)
- [Skills](https://learn.chatgpt.com/docs/build-skills)
- [MCP](https://learn.chatgpt.com/docs/extend/mcp)
- [Hooks](https://learn.chatgpt.com/docs/hooks)
- [GitHub integration](https://learn.chatgpt.com/docs/third-party/github)

Trust project hooks only after reviewing the source and commands. The provided hooks do not install dependencies, transmit data or edit files. They require Git and Python, and use POSIX shell commands; use WSL or adapt/disable on native Windows. Inspect hook status in Codex with `/hooks` where supported.
