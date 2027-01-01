# SIEM decisions

## Do we need one at all?

Up to about 100 people, everything in the cloud: EDR + login protection + alarms of the cloud, looked at by a service with people. Plus cheap storage for logs, 12 months. That is mostly better than a SIEM that nobody opens.

## Products

State of 2027-01-01. Look at the pages, and try with your own logs for two weeks.

| | Good if | Look at |
|---|---|---|
| Microsoft Sentinel | Much Microsoft | Price by GB, some sources are free. After 31 March 2027 only in the Defender portal: move before |
| Splunk | Large, experienced team | Price |
| Elastic Security | Own people, flexible, also by yourself | Care for the cluster |
| Google SecOps | Very much volume, long keeping | |
| CrowdStrike, Palo Alto and other makers of EDR | You already have their EDR | How well does it take foreign sources? |
| Wazuh | Little money, own people | Work. Good for compliance and machines |
| Own lake (object storage, OCSF, ClickHouse, Databricks, Snowflake) | Very much data, engineers | You build rules, alarms, surface |

## Price models

| By | Good | Bad |
|---|---|---|
| GB arriving | Simple | One debug setting costs thousands. People leave out logs to save |
| Computing for searching | Cheap to store | Rules each minute cost |
| Machines, people | Can be planned | Look at what counts |

Ask for: limit with an alarm, price for cheap storage, price for **getting your data out**.

## Service provider (MDR, SOC as a service)

Questions that separate good ones from others:

1. Who looks at night? People, where, how many customers each?
2. What **do** you do? Isolate a machine by yourselves, or send a mail?
3. Within what time, in the contract?
4. Whose are the rules and data at the end?
5. Show us three real cases, without names
6. May we play an attack, unannounced?
7. What do you not see?

And inside: one person who knows the house, and can be reached. Without them, each provider is blind.

## Moving to another SIEM

1. Don't move rules. Take the **sentences** of those that rang rightly in the last year. Mostly 15%
2. Both in parallel for 4 to 8 weeks, same sources
3. Old logs stay readable until their time is over. Or export them in an open form
4. Each rule triggered on purpose in the new one
5. Switch off, with a date

## Collector between

A layer (Vector, Cribl, OpenTelemetry Collector, Fluent Bit) that shortens, translates and sends to two places. Worth it from about 50 GB a day, or before a move. It also saves you from being bound.

## Checked

Checked on 2027-01-01: [Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/overview), [its move to the Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal), [Wazuh](https://documentation.wazuh.com/current/getting-started/index.html), [OCSF](https://ocsf.io/), [Elastic Common Schema](https://www.elastic.co/docs/reference/ecs).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
