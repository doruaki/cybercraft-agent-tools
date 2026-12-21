# CyberCraft Agent Tools

Tools and agent skills extracted from a working one-person web studio, not written for a demo.

I run CyberCraft, a small Japanese web production practice. Websites, e-commerce, and AI workflow automation are built and operated with AI agents running on a Mac mini at home: jobs go into a folder queue, run unattended one at a time, and come back as dated reports that get verified against the real files before anything is called done.

This repository collects the reusable parts of that setup. Client work, credentials, tuned prompts, and corpora stay private; what is here is the frame.

## Tools

| Tool | What it does | Status |
| --- | --- | --- |
| [mini-agent-harness](tools/mini-agent-harness/) | Build prompt that turns a Mac mini or mini PC into an unattended AI agent hub (Japanese) | Extracted from a running setup |
| [web-copy-improvement-loop](tools/web-copy-improvement-loop/) | Website copy rounds with pre-registered hypotheses, blind anchor scoring, stop conditions | In use |
| [implementation-prompt-handoff](tools/implementation-prompt-handoff/) | Verify premises, hand work to another agent, read back the artifact | In use |
| [viral-post-fact-check](tools/viral-post-fact-check/) | Check viral claims against primary sources; evidence, accuracy, fit scored apart | In use |
| [case-state-checker](tools/case-state-checker/) | Validate Markdown case state so AI judgments never masquerade as facts | In use |
| [agent-report-hook](tools/agent-report-hook/) | Extract the final report from an agent transcript into dated files | In use |
| [ledger-cross-check](tools/ledger-cross-check/) | Cross-check a canonical run ledger against the dated artifact folders on disk, in both directions | In use |
| [token-efficient-monitoring](tools/token-efficient-monitoring/) | Audit and redesign recurring AI checks so small mechanical detectors wake the model only when something changed | In use |
| [video-director-prompt](tools/video-director-prompt/) | Turn a one-line video idea into a production-ready video-generation prompt with a director's checklist | In use |
| [copy-ready-handoff](tools/copy-ready-handoff/) | Hand work back as one complete copyable block, merging every unsent point, in the exact final form requested | In use |
| [canonical-profile-drafting](tools/canonical-profile-drafting/) | Draft a resume or professional profile from one canonical career record, with coverage checks | In use |

Planned work is listed as planned in [ROADMAP.md](ROADMAP.md), nothing more.

## Why this exists

The recurring failure in agent operations is not model quality. It is stale premises, success signals nobody read back, and past AI judgments quietly becoming facts. Most of these tools are countermeasures to failures that actually happened in production work.

## Next: Grok Build

The queue runner is deliberately agent-agnostic. The plan is to swap the current coding agent for Grok Build on the same job files, run the same workloads, and publish the comparison: completion rate, report quality, time, and where each agent stops. That work is planned, not done; see the roadmap.

## License

MIT. See [LICENSE](LICENSE).
