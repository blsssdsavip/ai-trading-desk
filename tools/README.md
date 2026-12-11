# 🧰 Open-source tools

84 repos, each checked with the GitHub API on 2026-12-11: it exists, it is not archived, it had a code push in the last 60 days. Stars are the real count on that day. We did not run their code; read it before you give it a key.

[Open trading bots](#open-trading-bots) <sub>13</sub> · [AI agent desks](#ai-agent-desks) <sub>12</sub> · [Prediction markets](#prediction-markets) <sub>13</sub> · [MCP servers and CLIs](#mcp-servers-and-clis) <sub>18</sub> · [Skills for Claude Code and Codex](#skills-for-claude-code-and-codex) <sub>13</sub> · [Data, models and journals](#data-models-and-journals) <sub>11</sub> · [Safety](#safety) <sub>4</sub>

## Open trading bots

<img src="../assets/icons/bots.svg" width="20" height="20" align="top" alt=""> Run them on your own machine or server. You own the keys and the code.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[freqtrade](freqtrade.md)** <sub>[repo](https://github.com/freqtrade/freqtrade)</sub> | ⭐ 57.8k | Trader | Crypto bot you run on your own machine: strategies in Python, backtests, hyperopt and a Telegram remote. |
| **[nautilus_trader](nautilus-trader.md)** <sub>[repo](https://github.com/nautechsystems/nautilus_trader)</sub> | ⭐ 32.2k | Pro | Event-driven trading engine where the backtest and the live code are the same code. |
| **[Lean](lean.md)** <sub>[repo](https://github.com/QuantConnect/Lean)</sub> | ⭐ 23k | Pro | The open engine behind QuantConnect: research, backtest and live trading for many asset classes. |
| **[hummingbot](hummingbot.md)** <sub>[repo](https://github.com/hummingbot/hummingbot)</sub> | ⭐ 21.7k | Pro | Market-making and arbitrage bot framework that connects to CEX and DEX venues. |
| **[jesse](jesse.md)** <sub>[repo](https://github.com/jesse-ai/jesse)</sub> | ⭐ 8.9k | Trader | Python framework to research, backtest and run crypto strategies with a clean API. |
| **[OctoBot](octobot.md)** <sub>[repo](https://github.com/Drakkar-Software/OctoBot)</sub> | ⭐ 7k | Beginner | Crypto bot with a web interface for AI, grid, DCA and TradingView-alert strategies on 15+ exchanges. |
| **[binance-trading-bot](binance-trading-bot.md)** <sub>[repo](https://github.com/chrisleekr/binance-trading-bot)</sub> | ⭐ 5.6k | Trader | Binance bot with pluggable strategies, backtests, a live dashboard and an MCP connection for your AI agent. |
| **[lumibot](lumibot.md)** <sub>[repo](https://github.com/Lumiwealth/lumibot)</sub> | ⭐ 2.3k | Trader | Python framework where AI agents place trades on 12 brokers, including prediction markets. |
| **[passivbot](passivbot.md)** <sub>[repo](https://github.com/enarjord/passivbot)</sub> | ⭐ 2.2k | Trader | Grid and DCA style perps bot for Bybit, Bitget, OKX, GateIO, Binance, Kucoin and Hyperliquid. |
| **[lighter-python](lighter-python.md)** <sub>[repo](https://github.com/elliottech/lighter-python)</sub> | ⭐ 341 | Trader | The official Python SDK for Lighter, the zero-fee perps DEX, covering orders, positions and market data. |
| **[market-maker-rs](market-maker-rs.md)** <sub>[repo](https://github.com/joaquinbejar/market-maker-rs)</sub> | ⭐ 117 | Trader | A Rust library for quantitative market making with Avellaneda-Stoikov and GLFT quoting, risk controls and causal backtesting. |
| **[0xarchive-quant](0xarchive-quant.md)** <sub>[repo](https://github.com/0xArchiveIO/0xarchive-quant)</sub> | ⭐ 102 | Trader | A backtesting kit for coding agents on Hyperliquid and Lighter perps that can pull any wallet's fills and test whether its edge was skill or luck. |
| **[arbitrage-with-crossex](arbitrage-with-crossex.md)** <sub>[repo](https://github.com/pendle-finance/arbitrage-with-crossex)</sub> | ⭐ 101 | Trader | Pendle's local terminal for delta-neutral funding rate arbitrage across Boros and perp venues including Hyperliquid, Lighter, Binance and Bybit. |


## AI agent desks

<img src="../assets/icons/agents.svg" width="20" height="20" align="top" alt=""> Teams of LLM agents that research, debate and size trades.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[TradingAgents](tradingagents.md)** <sub>[repo](https://github.com/TauricResearch/TradingAgents)</sub> | ⭐ 126.1k | Trader | Multi-agent LLM framework: analysts, bull and bear researchers, a trader and a risk team debate each trade. |
| **[ai-hedge-fund](ai-hedge-fund.md)** <sub>[repo](https://github.com/virattt/ai-hedge-fund)</sub> | ⭐ 65.1k | Beginner | A team of AI agents modeled on famous investors that each write a view on a stock. |
| **[Vibe-Trading](vibe-trading.md)** <sub>[repo](https://github.com/HKUDS/Vibe-Trading)</sub> | ⭐ 40k | Beginner | A personal trading agent you talk to in plain language: research, backtests and strategy code from a chat. |
| **[FinRL](finrl.md)** <sub>[repo](https://github.com/AI4Finance-Foundation/FinRL)</sub> | ⭐ 17.3k | Pro | Reinforcement learning for trading: environments, agents and tutorials. |
| **[RD-Agent](rd-agent.md)** <sub>[repo](https://github.com/microsoft/RD-Agent)</sub> | ⭐ 15.7k | Trader | Microsoft's agent that proposes quant factors and models, writes the code, backtests them and iterates on the results. |
| **[QuantDinger](quantdinger.md)** <sub>[repo](https://github.com/OpenByteInc/QuantDinger)</sub> | ⭐ 14.3k | Pro | Self-hosted agentic trading OS: AI research, Python strategies, backtests, risk controls, monitoring and MCP. |
| **[nofx](nofx.md)** <sub>[repo](https://github.com/NoFxAiOS/nofx)</sub> | ⭐ 13.4k | Trader | AI trading terminal assistant for crypto, US stocks, commodities and forex. |
| **[LangAlpha](langalpha.md)** <sub>[repo](https://github.com/ginlix-ai/LangAlpha)</sub> | ⭐ 2.4k | Trader | An agent harness for financial markets in the spirit of Claude Code. |
| **[tradememory-protocol](tradememory-protocol.md)** <sub>[repo](https://github.com/mnemox-ai/tradememory-protocol)</sub> | ⭐ 1.5k | Pro | Decision audit trail and memory for AI trading agents, exposed as 20 MCP tools. |
| **[Trading-R1](trading-r1.md)** <sub>[repo](https://github.com/TauricResearch/Trading-R1)</sub> | ⭐ 825 | Pro | Research model and code from the TradingAgents team that trains an LLM to reason about trades. |
| **[hypergrok-trading-desk](hypergrok-trading-desk.md)** <sub>[repo](https://github.com/galleonlabs/hypergrok-trading-desk)</sub> | ⭐ 691 | Trader | Hyperliquid desk for AI agents: 7 roles, 17 skills and keyless market tools. Works with Grok Bot, Claude Code, Codex, Gemini CLI. |
| **[risk-aware-trading-agents](risk-aware-trading-agents.md)** <sub>[repo](https://github.com/jackson-cmd/risk-aware-trading-agents)</sub> | ⭐ 550 | Pro | LLM trading agents tested on frozen point-in-time markets with a look-ahead check on every run. |


## Prediction markets

<img src="../assets/icons/prediction.svg" width="20" height="20" align="top" alt=""> Polymarket and Kalshi agents, data and engines.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[prediction-market-analysis](prediction-market-analysis.md)** <sub>[repo](https://github.com/Jon-Becker/prediction-market-analysis)</sub> | ⭐ 4k | Pro | Framework and the largest public dataset of Polymarket and Kalshi market and trade data. |
| **[CloddsBot](cloddsbot.md)** <sub>[repo](https://github.com/alsk1992/CloddsBot)</sub> | ⭐ 3.2k | Trader | AI trading agent across Polymarket, Kalshi, Binance, Hyperliquid and Solana DEXs. |
| **[digital-oracle](digital-oracle.md)** <sub>[repo](https://github.com/komako-workshop/digital-oracle)</sub> | ⭐ 947 | Beginner | Agent skill for Claude Code and Cursor that reads 24 live market data sources with no API key. |
| **[kalshi-ai-trading-bot](kalshi-ai-trading-bot.md)** <sub>[repo](https://github.com/ryanfrigo/kalshi-ai-trading-bot)</sub> | ⭐ 673 | Trader | Kalshi toolkit with a CLI, MCP server and Claude skill that measures whether you actually beat the book. |
| **[Polyseer](polyseer.md)** <sub>[repo](https://github.com/yorkeccak/Polyseer)</sub> | ⭐ 669 | Trader | Paste any Polymarket or Kalshi market URL and it runs a deep research pass that returns a calibrated probability versus the market price, with evidence, catalysts and risks. |
| **[oracle3-prediction-market-agent](oracle3-prediction-market-agent.md)** <sub>[repo](https://github.com/YichengYang-Ethan/oracle3-prediction-market-agent)</sub> | ⭐ 576 | Pro | Engine and MCP server that finds fee-adjusted pricing gaps across related event contracts on Kalshi, Polymarket and Solana. |
| **[phil](phil.md)** <sub>[repo](https://github.com/bennyjo/phil)</sub> | ⭐ 258 | Trader | A self-improving agent that trades short-term prediction markets and rewrites its strategy after each settled bet. |
| **[homerun](homerun.md)** <sub>[repo](https://github.com/braedonsaunders/homerun)</sub> | ⭐ 237 | Trader | Prediction market platform for Polymarket and Kalshi: Python strategies, backtests, copy trading, dashboard. |
| **[synpath](synpath.md)** <sub>[repo](https://github.com/Synpath-ai/synpath)</sub> | ⭐ 234 | Trader | One Python SDK to read and trade Kalshi, Polymarket, Polymarket US and Opinion through a single unified interface. |
| **[polymarket-insider-tracker](polymarket-insider-tracker.md)** <sub>[repo](https://github.com/pselamy/polymarket-insider-tracker)</sub> | ⭐ 214 | Trader | Watches Polymarket for wallets that look like informed money: fresh wallets, unusually large bets and suspicious timing. |
| **[pm-hftbacktest](pm-hftbacktest.md)** <sub>[repo](https://github.com/mileswangs/pm-hftbacktest)</sub> | ⭐ 134 | Trader | A Rust backtester for high-frequency and market-making strategies on Polymarket order books, installable from PyPI. |
| **[forecasting-tools](forecasting-tools.md)** <sub>[repo](https://github.com/Metaculus/forecasting-tools)</sub> | ⭐ 93 | Trader | Metaculus's framework for building AI forecasting bots, with research helpers and question tooling used in their bot tournaments. |
| **[trader](trader.md)** <sub>[repo](https://github.com/valory-xyz/trader)</sub> | ⭐ 88 | Pro | Autonomous agent that trades prediction markets on Omen and Polymarket. |


## MCP servers and CLIs

<img src="../assets/icons/mcp.svg" width="20" height="20" align="top" alt=""> Plug exchanges and market data into Claude, Codex, Gemini or any MCP client.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[tradingmcp](tradingmcp.md)** <sub>[repo](https://github.com/atilaahmettaner/tradingmcp)</sub> | ⭐ 5.4k | Beginner | MCP server for market analysis: quotes, options, smart-money analysis, walk-forward backtests and news sentiment. |
| **[hyperliquid-python-sdk](hyperliquid-python-sdk.md)** <sub>[repo](https://github.com/hyperliquid-dex/hyperliquid-python-sdk)</sub> | ⭐ 1.9k | Pro | Official Python SDK for the Hyperliquid API. |
| **[agentkit](agentkit.md)** <sub>[repo](https://github.com/coinbase/agentkit)</sub> | ⭐ 1.4k | Pro | Coinbase toolkit that gives an AI agent its own wallet and on-chain actions. |
| **[alpaca-mcp-server](alpaca-mcp-server.md)** <sub>[repo](https://github.com/alpacahq/alpaca-mcp-server)</sub> | ⭐ 1.2k | Beginner | Official Alpaca MCP server: trade stocks, ETFs, crypto and options in plain English from your AI tool. |
| **[world-intel-mcp](world-intel-mcp.md)** <sub>[repo](https://github.com/marc-shade/world-intel-mcp)</sub> | ⭐ 1.1k | Trader | A 160-tool MCP server that pulls real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflicts and more. |
| **[kraken-cli](kraken-cli.md)** <sub>[repo](https://github.com/krakenfx/kraken-cli)</sub> | ⭐ 947 | Beginner | Official Kraken CLI with a built-in MCP server for Claude, Codex and Cursor. |
| **[polymarket-mcp-server](polymarket-mcp-server.md)** <sub>[repo](https://github.com/caiovicentino/polymarket-mcp-server)</sub> | ⭐ 771 | Trader | An MCP server that gives Claude 45 tools to search, analyze and trade Polymarket markets with live WebSocket monitoring. |
| **[maverick-mcp](maverick-mcp.md)** <sub>[repo](https://github.com/wshobson/maverick-mcp)</sub> | ⭐ 744 | Beginner | Stock market MCP server: Yahoo Finance data, technical analysis, portfolio tracking and backtests. |
| **[blockrun-mcp](blockrun-mcp.md)** <sub>[repo](https://github.com/BlockRunAI/blockrun-mcp)</sub> | ⭐ 393 | Trader | An MCP server that gives agents live search, market, crypto and X data paid per call with x402 micropayments. |
| **[web3-research-mcp](web3-research-mcp.md)** <sub>[repo](https://github.com/aaronjmars/web3-research-mcp)</sub> | ⭐ 173 | Beginner | Local MCP server for deep token research across CoinGecko, DeFiLlama and web search. |
| **[nansen-cli](nansen-cli.md)** <sub>[repo](https://github.com/nansen-ai/nansen-cli)</sub> | ⭐ 153 | Trader | Official Nansen CLI for smart money and wallet labels. |
| **[octagon-mcp-server](octagon-mcp-server.md)** <sub>[repo](https://github.com/OctagonAI/octagon-mcp-server)</sub> | ⭐ 149 | Trader | MCP server for public and prediction market research with source-backed answers. |
| **[dexpaprika-mcp](dexpaprika-mcp.md)** <sub>[repo](https://github.com/coinpaprika/dexpaprika-mcp)</sub> | ⭐ 120 | Beginner | DexPaprika MCP: token prices, pools, OHLCV and DEX activity across 35 chains. |
| **[solana-mcp](solana-mcp.md)** <sub>[repo](https://github.com/solana-foundation/solana-mcp)</sub> | ⭐ 86 | Trader | Solana Foundation MCP server for Solana developer docs and tooling. |
| **[kandle](kandle.md)** <sub>[repo](https://github.com/Kernel-Hunter/kandle)</sub> | ⭐ 68 | Trader | Open-source charts your AI agent can drive: indicators, drawing, bar replay, alerts and strategy backtests. |
| **[perp-cli](perp-cli.md)** <sub>[repo](https://github.com/hypurrquant/perp-cli)</sub> | ⭐ 46 | Trader | Multi-DEX perps CLI and MCP server: Hyperliquid, Lighter, Aster, Pacifica and more. |
| **[core-ai](core-ai.md)** <sub>[repo](https://github.com/helius-labs/core-ai)</sub> | ⭐ 34 | Trader | Official Helius AI tooling: MCP and agent tools on top of Helius Solana APIs. |
| **[0xarchive-mcp](0xarchive-mcp.md)** <sub>[repo](https://github.com/0xArchiveIO/0xarchive-mcp)</sub> | ⭐ 13 | Trader | Hosted MCP for Hyperliquid and Lighter market data, connect through OAuth. |


## Skills for Claude Code and Codex

<img src="../assets/icons/skills.svg" width="20" height="20" align="top" alt=""> Drop-in SKILL.md packs that teach your coding agent a trading job.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[last30days-skill](last30days-skill.md)** <sub>[repo](https://github.com/mvanhorn/last30days-skill)</sub> | ⭐ 83.5k | Beginner | Agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN and Polymarket. |
| **[financial-services](financial-services.md)** <sub>[repo](https://github.com/anthropics/financial-services)</sub> | ⭐ 41.8k | Beginner | Anthropic's own reference agents, skills and data connectors for finance work such as comps, DCF, earnings reviews and market research, installable as Claude plugins. |
| **[day-trader-skill](day-trader-skill.md)** <sub>[repo](https://github.com/Jakeschincariol/day-trader-skill)</sub> | ⭐ 11.8k | Beginner | 11 Claude skills for day trading: chart scans, breaking news, entry timing and outcome replay. |
| **[claude-trading-skills](claude-trading-skills.md)** <sub>[repo](https://github.com/tradermonty/claude-trading-skills)</sub> | ⭐ 10.6k | Beginner | Claude Code skills for traders: market analysis, charting, economic calendars, screeners, strategy development. |
| **[OpenMobius-skill](openmobius-skill.md)** <sub>[repo](https://github.com/MobiusQuant/OpenMobius-skill)</sub> | ⭐ 749 | Trader | ICT and SMC trading knowledge as a skill for Claude Code, Codex and others. |
| **[minara-skills](minara-skills.md)** <sub>[repo](https://github.com/Minara-AI/minara-skills)</sub> | ⭐ 399 | Trader | Trading skills for agents from Minara. |
| **[finance_skills](finance-skills.md)** <sub>[repo](https://github.com/JoelLewis/finance_skills)</sub> | ⭐ 293 | Trader | 81 Claude Code skills across 7 finance plugins. |
| **[sports-skills](sports-skills.md)** <sub>[repo](https://github.com/machina-sports/sports-skills)</sub> | ⭐ 279 | Beginner | Skills for live sports data and sports prediction markets on Kalshi and Polymarket. |
| **[alpaca-skills](alpaca-skills.md)** <sub>[repo](https://github.com/alpacahq/alpaca-skills)</sub> | ⭐ 179 | Beginner | Official SKILL.md files for Alpaca's Trading and Broker APIs. |
| **[senpi-skills](senpi-skills.md)** <sub>[repo](https://github.com/Senpi-ai/senpi-skills)</sub> | ⭐ 150 | Trader | Agent skills and 140+ strategy templates for Hyperliquid perps. |
| **[skills](skills.md)** <sub>[repo](https://github.com/ml4t/skills)</sub> | ⭐ 68 | Pro | Agent skills for ML in algorithmic trading: leakage-safe ML, backtesting and validation. |
| **[skills](coingecko-skills.md)** <sub>[repo](https://github.com/coingecko/skills)</sub> | ⭐ 38 | Beginner | Official CoinGecko agent skills. |
| **[crypto-defi-skills](crypto-defi-skills.md)** <sub>[repo](https://github.com/galleonlabs/crypto-defi-skills)</sub> | ⭐ 11 | Trader | DeFi skills: Aave positions, swap quotes, vault exits, unsigned transaction plans. |


## Data, models and journals

<img src="../assets/icons/data.svg" width="20" height="20" align="top" alt=""> Feeds, forecasting models, backtest engines and your trade journal.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[qlib](qlib.md)** <sub>[repo](https://github.com/microsoft/qlib)</sub> | ⭐ 51k | Pro | Microsoft's AI-oriented quant research platform. |
| **[ccxt](ccxt.md)** <sub>[repo](https://github.com/ccxt/ccxt)</sub> | ⭐ 45.2k | Trader | One API for 100+ crypto exchanges and prediction markets in 8 languages. |
| **[timesfm](timesfm.md)** <sub>[repo](https://github.com/google-research/timesfm)</sub> | ⭐ 36.2k | Pro | Google Research's pretrained time-series forecasting model. |
| **[yfinance](yfinance.md)** <sub>[repo](https://github.com/ranaroussi/yfinance)</sub> | ⭐ 26.1k | Beginner | Download market data from Yahoo Finance. |
| **[vectorbt](vectorbt.md)** <sub>[repo](https://github.com/polakowo/vectorbt)</sub> | ⭐ 10.1k | Pro | Vectorized backtesting and research engine. |
| **[cryptofeed](cryptofeed.md)** <sub>[repo](https://github.com/bmoscon/cryptofeed)</sub> | ⭐ 3.1k | Trader | A Python handler that normalizes live websocket feeds (trades, books, funding, liquidations, open interest) from dozens of crypto exchanges. |
| **[yellowstone-grpc](yellowstone-grpc.md)** <sub>[repo](https://github.com/rpcpool/yellowstone-grpc)</sub> | ⭐ 1k | Trader | Triton's Geyser gRPC plugin and clients for streaming Solana accounts, transactions and blocks with very low latency. |
| **[trade-journal](trade-journal.md)** <sub>[repo](https://github.com/LuxAlgo/trade-journal)</sub> | ⭐ 679 | Beginner | Open-source trade journal: broker sync, P&L calendar, analytics and AI reflection. |
| **[timecopilot](timecopilot.md)** <sub>[repo](https://github.com/TimeCopilot/timecopilot)</sub> | ⭐ 644 | Trader | An agentic forecasting framework that lets an LLM pick, run and explain time series foundation models like Chronos and TimesFM on your data. |
| **[tradoor](tradoor.md)** <sub>[repo](https://github.com/tradoor-terminal/tradoor)</sub> | ⭐ 529 | Trader | A browser crypto trading terminal with order book heatmap, DOM, footprint, TPO market profile and order flow from 26 exchanges. |
| **[dexscraper](dexscraper.md)** <sub>[repo](https://github.com/vincentkoc/dexscraper)</sub> | ⭐ 122 | Trader | A Python SDK that streams DexScreener token data across chains with filters and exports OHLC candles. |


## Safety

<img src="../assets/icons/safety.svg" width="20" height="20" align="top" alt=""> Check a token or a bot before your money touches it.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| **[SkillSpector](skillspector.md)** <sub>[repo](https://github.com/NVIDIA/SkillSpector)</sub> | ⭐ 29.5k | Beginner | NVIDIA's scanner for AI agent skills that flags malicious patterns, prompt injection, data exfiltration and supply chain risks. |
| **[agent-scan](agent-scan.md)** <sub>[repo](https://github.com/snyk/agent-scan)</sub> | ⭐ 3.3k | Beginner | Scans the MCP servers and agent skills installed on your machine for prompt injection, tool poisoning and malicious behaviour. |
| **[crawl-hive](crawl-hive.md)** <sub>[repo](https://github.com/h100envy/crawl-hive)</sub> | ⭐ 155 | Beginner | Memecoin safety swarm: bundles, snipers, linked wallets, bubble map, LP locks and dev history. |
| **[steward](steward.md)** <sub>[repo](https://github.com/Steward-Fi/steward)</sub> | ⭐ 98 | Beginner | A self-hosted wallet and credential proxy for agents that encrypts keys and enforces policies and human approval before signing. |


## Websites worth a bookmark

Not repos, so no stars. Each answered on 2026-12-11.

| Site | What it is for |
|---|---|
| **[RugCheck](https://rugcheck.xyz)** | Solana token risk report: mint and freeze authority, top holders, LP lock. |
| **[Bubblemaps](https://bubblemaps.io)** | See if the top holders are secretly the same wallet cluster. |
| **[Honeypot.is](https://honeypot.is)** | Simulates a buy and a sell on EVM tokens to catch coins you cannot sell. |
| **[Revoke.cash](https://revoke.cash)** | See and cancel token approvals you gave to old contracts. |
| **[De.Fi Scanner](https://de.fi/scanner)** | Contract scanner for EVM tokens: owner powers, proxies, honeypot flags. |
| **[DEX Screener](https://dexscreener.com)** | Live charts and new pairs for every major chain. |
| **[CoinGlass](https://www.coinglass.com)** | Funding, open interest and liquidation maps across perps venues. |
| **[Hyperdash](https://hyperdash.com)** | Hyperliquid trader analytics: top wallets, positions and liquidation levels. |
| **[Polymarket Analytics](https://polymarketanalytics.com)** | Trader leaderboards and market stats for Polymarket. |
| **[Fomo](https://fomo.family/r/savipww)** | App to trade memecoins and perps from one balance. savipww trades here. |
| **[grokbots.trade](https://grokbots.trade)** | Our site with every checked Grok Bot, filters and a pick-10 prompt. |

---

**[🏠 Home](../README.md)** · **[🤖 Grok Bots](../grok-bots/README.md)** · **[🧰 Tools](../tools/README.md)** · **[📜 Prompts](../prompts/README.md)** · **[✅ Checklists](../checklists/README.md)** · **[🪜 Levels](../levels/README.md)** · **[🪦 Graveyard](../graveyard.md)**

[![Follow @savipww](https://img.shields.io/badge/Follow-@savipww-0a0a0a?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=savipww) [![Trade here](https://img.shields.io/badge/Trade_here-Fomo-0a0a0a?style=for-the-badge)](https://fomo.family/r/savipww) [![grokbots.trade](https://img.shields.io/badge/site-grokbots.trade-f3f3f1?style=for-the-badge&labelColor=0a0a0a)](https://grokbots.trade)
