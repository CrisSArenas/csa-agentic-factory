# Framework decisions

## Which one?

State of 2027-01-01. All of them change quickly. Look at the page, and at the date of the last release.

| | Strong | Look at |
|---|---|---|
| **Own code** with the SDK of the model | You understand everything | State, waiting, traces are your work |
| LangGraph | Flow as a graph, state is saved after each step, waiting for people, going back. Python and JavaScript | You must learn to think in graphs. The library LangChain around it is not needed |
| OpenAI Agents SDK | Small, handing over between agents, guardrails, traces | Best with OpenAI. Saving state for long is partly your work |
| Claude Agent SDK | The engine of Claude Code: files, shell, subagents, rights, hooks | For work on files and code. Claude only |
| Managed agents of the makers and clouds | They run loop and closed room | Bound to them. Where are data and history? |
| Google ADK | Several languages, flows and agents, evaluation | Nearest to Google Cloud |
| Microsoft Agent Framework | .NET and Python, graph flows. Follows AutoGen and Semantic Kernel | New things here, and not in the two older ones |
| Pydantic AI | Types everywhere, easy to test, many makers. Python | |
| Mastra, Vercel AI SDK | TypeScript, near to the web | |
| Temporal and similar | No agent framework: **lasting flows**. Very reliable | More to run. Good with own code for the loop |

## Questions before you say yes

1. Can I read the prompt that really goes to the model?
2. Can I do without one part of it?
3. What happens when the process dies in step 7 of 12?
4. Where is the state, and can I look at it?
5. Who stands behind it, and what was broken in the last three releases?
6. How do I get out again?

## One agent, or several?

One, as long as possible. Several only if:

| Reason | Example |
|---|---|
| Different **rights** | Who reads foreign mails may not send anything |
| Work at the same time on separate things | 40 documents |
| The room for text gets too full | Somebody searches, and brings back ten lines |
| Somebody must check without having built | Reviewer |

Not because of: "like in a company, with a boss and a designer". Each handing over loses information, and costs tokens: several times more than one agent.

If several: one leads, results as files or fixed forms, and not as a chat between them.

## MCP

A common plug between agents and tools. Good if several programs need the same tool, or if it comes from others. For one tool in one program: a function is enough.

Be careful: each server of others brings its own descriptions into your prompt. That is foreign text. Few servers, known makers, fixed versions, only the tools you need. See `mcp-audit`.

## A2A

For agents of **different companies or teams** that should talk to each other without knowing the inside. Inside of one program: no.

## Checked

Checked on 2027-01-01: [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview), [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/), [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), [Google ADK](https://google.github.io/adk-docs/), [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/agent-framework-overview), [Pydantic AI](https://ai.pydantic.dev/), [MCP](https://modelcontextprotocol.io/specification/latest), [A2A](https://a2a-protocol.org/latest/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
