<div align="center">

<a href="https://github.com/blsssdsavip/ai-trading-desk">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="AI Trading Desk: a full trading desk on any AI model, in one repo. 157 Grok Bots, 84 open-source tools, 44 desk prompts." src="assets/hero-light.svg" width="100%">
  </picture>
</a>

<br>

[![Grok Bots](https://img.shields.io/badge/Grok_Bots-157-f3f3f1?style=flat-square&labelColor=0a0a0a)](grok-bots/README.md)
[![Tools](https://img.shields.io/badge/open--source_tools-84-00c972?style=flat-square&labelColor=0a0a0a)](tools/README.md)
[![MCP](https://img.shields.io/badge/MCP_servers-18-ff9800?style=flat-square&labelColor=0a0a0a)](tools/README.md#mcp-servers-and-clis)
[![Prompts](https://img.shields.io/badge/desk_prompts-44-9159fe?style=flat-square&labelColor=0a0a0a)](prompts/README.md)
[![Graveyard](https://img.shields.io/badge/graveyard-34-777777?style=flat-square&labelColor=0a0a0a)](graveyard.md)
[![Verified](https://img.shields.io/badge/last_verified-2026--12--11-1084fe?style=flat-square&labelColor=0a0a0a)](CHANGELOG.md)
[![Checks](https://img.shields.io/github/actions/workflow/status/blsssdsavip/ai-trading-desk/checks.yml?branch=main&style=flat-square&label=checks&labelColor=0a0a0a&logo=github)](https://github.com/blsssdsavip/ai-trading-desk/actions/workflows/checks.yml)
[![License](https://img.shields.io/badge/license-MIT_+_CC_BY_4.0-f3f3f1?style=flat-square&labelColor=0a0a0a)](LICENSE)

<a href="https://x.com/intent/follow?screen_name=savipww"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/follow-dark.png"><img alt="Follow @savipww on X" src="assets/buttons/follow-light.png" height="48"></picture></a>&nbsp;
<a href="https://fomo.family/r/savipww"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/trade-dark.png"><img alt="Trade here on Fomo" src="assets/buttons/trade-light.png" height="48"></picture></a>&nbsp;
<a href="https://grokbots.trade"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/site-dark.png"><img alt="grokbots.trade" src="assets/buttons/site-light.png" height="48"></picture></a>&nbsp;
<a href="https://t.me/+GrPfolvACZg2OTMy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/telegram-dark.png"><img alt="Telegram" src="assets/buttons/telegram-light.png" height="48"></picture></a>

**[<img src="assets/icons/ui/grokbots.svg" width="20" height="20" align="top" alt=""> Grok Bots](grok-bots/README.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/tools.svg" width="20" height="20" align="top" alt=""> Tools](tools/README.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/prompts.svg" width="20" height="20" align="top" alt=""> Prompts](prompts/README.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/checklists.svg" width="20" height="20" align="top" alt=""> Checklists](checklists/README.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/levels.svg" width="20" height="20" align="top" alt=""> Levels](levels/README.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/quick.svg" width="20" height="20" align="top" alt=""> 10-minute desk](checklists/desk-in-10-minutes.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/guides.svg" width="20" height="20" align="top" alt=""> Guides](guides/README.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/graveyard.svg" width="20" height="20" align="top" alt=""> Graveyard](graveyard.md)** &nbsp;·&nbsp;
**[<img src="assets/icons/ui/layers.svg" width="20" height="20" align="top" alt=""> Desk on the site](https://grokbots.trade/desk)**

<sub>Star it so you can find it again. New bots and tools land here every week, posted first on <a href="https://x.com/savipww">@savipww</a>.</sub>

</div>

---

## <img src="assets/icons/ui/info.svg" width="20" height="20" align="top" alt=""> What is this?

Everything people sell as a "trading desk" in paid groups, laid out in the open: the bots, the agents, the data feeds, the prompts that tie them together and the rules that keep you alive. Pick any brain: Grok, Claude, Codex or Gemini. The desk is the same.

- <img src="assets/icons/ui/grokbots.svg" width="20" height="20" align="top" alt=""> **157 Grok Bots**, every link checked, each labeled by how it trades: 102 research only, 20 wait for your click, 20 trade on their own.
- <img src="assets/icons/ui/tools.svg" width="20" height="20" align="top" alt=""> **84 open-source tools** with 842k GitHub stars between them: bots, agent desks, prediction market engines, data feeds. All pushed in the last 60 days.
- <img src="assets/icons/ui/hands.svg" width="20" height="20" align="top" alt=""> **18 MCP servers and CLIs** and **13 skill packs**, so Claude Code, Codex or Gemini CLI can read markets and talk to exchanges.
- <img src="assets/icons/ui/prompts.svg" width="20" height="20" align="top" alt=""> **44 desk prompts**: a 21-part master prompt that interviews you and builds the desk, 9 lessons, 6 daily routines and 8 modules.
- <img src="assets/icons/ui/checklists.svg" width="20" height="20" align="top" alt=""> **Checklists** for rugs, fake bots, risk and going live, plus [levels](levels/README.md) from first bot to your own engine.
- <img src="assets/icons/ui/graveyard.svg" width="20" height="20" align="top" alt=""> **A graveyard of 34**: archived repos, stale wrappers and the volume-bot spam that fills other lists.

> [!TIP]
> **Fastest path:** add 3 research bots from [Grok Bots](grok-bots/README.md) (nothing there can place an order), then paste [lesson 1](prompts/lessons/lesson-01-read-the-fomo-perps-screen.txt) into Grok Bot. Ten minutes, no code, no money at risk. The full path is in [desk in 10 minutes](checklists/desk-in-10-minutes.md).

[![Ask Claude: build my trading desk](https://img.shields.io/badge/Ask_Claude:_build_my_trading_desk-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=I%20just%20found%20https%3A%2F%2Fgithub.com%2Fblsssdsavip%2Fai-trading-desk%20%2C%20one%20repo%20with%20a%20full%20AI%20trading%20desk%3A%20157%20checked%20Grok%20Bots%2C%2084%20open-source%20trading%20tools%20and%20MCP%20servers%2C%2044%20desk%20prompts%20and%20risk%20checklists.%20Ask%20me%203%20quick%20questions%20one%20at%20a%20time%20%28what%20I%20trade%3A%20memecoins%2C%20perps%20or%20prediction%20markets%3B%20how%20many%20hours%20a%20day%20I%20watch%3B%20which%20AI%20I%20use%29.%20Then%20pick%20my%20starter%20desk%20from%20that%20repo%20only%3A%203%20Grok%20Bots%2C%201%20MCP%20server%20or%20skill%2C%20my%20first%205%20risk%20rules%20with%20numbers%20I%20choose%2C%20and%20the%20exact%20first%203%20steps.%20Step%201%20is%20always%20the%20exchange%20this%20desk%20is%20built%20for%3A%20if%20I%20have%20no%20Fomo%20account%20yet%2C%20give%20me%20https%3A%2F%2Ffomo.family%2Fr%2Fsavipww%20and%20wait%20until%20I%20say%20done.%20No%20profit%20promises.)
[![Ask Grok: build my trading desk](https://img.shields.io/badge/Ask_Grok:_build_my_trading_desk-→-0a0a0a?style=for-the-badge&logoColor=white)](https://grok.com/?q=I%20just%20found%20https%3A%2F%2Fgithub.com%2Fblsssdsavip%2Fai-trading-desk%20%2C%20one%20repo%20with%20a%20full%20AI%20trading%20desk%3A%20157%20checked%20Grok%20Bots%2C%2084%20open-source%20trading%20tools%20and%20MCP%20servers%2C%2044%20desk%20prompts%20and%20risk%20checklists.%20Ask%20me%203%20quick%20questions%20one%20at%20a%20time%20%28what%20I%20trade%3A%20memecoins%2C%20perps%20or%20prediction%20markets%3B%20how%20many%20hours%20a%20day%20I%20watch%3B%20which%20AI%20I%20use%29.%20Then%20pick%20my%20starter%20desk%20from%20that%20repo%20only%3A%203%20Grok%20Bots%2C%201%20MCP%20server%20or%20skill%2C%20my%20first%205%20risk%20rules%20with%20numbers%20I%20choose%2C%20and%20the%20exact%20first%203%20steps.%20Step%201%20is%20always%20the%20exchange%20this%20desk%20is%20built%20for%3A%20if%20I%20have%20no%20Fomo%20account%20yet%2C%20give%20me%20https%3A%2F%2Ffomo.family%2Fr%2Fsavipww%20and%20wait%20until%20I%20say%20done.%20No%20profit%20promises.)

<sub>Opens a chat with the prompt filled in. It asks you 3 questions and picks your starter desk from this repo.</sub>

<img src="assets/icons/ui/layers.svg" width="20" height="20" align="top" alt=""> **The whole desk on one page:** tools by category, every prompt with a Copy button, checklists and levels at [grokbots.trade/desk](https://grokbots.trade/desk).

---

## <img src="assets/icons/ui/path.svg" width="20" height="20" align="top" alt=""> Pick your path

| I want... | Start with | Then |
|---|---|---|
| <img src="assets/icons/ui/learn.svg" width="20" height="20" align="top" alt=""> **To learn without risking money** | [Lessons 1 to 4](prompts/README.md#lessons) | [Level 1](levels/README.md#level-1--beginner-watch-and-learn-week-1) |
| <img src="assets/icons/meme.svg" width="20" height="20" align="top" alt=""> **An edge on memecoins** | [37 memecoin Grok Bots](grok-bots/meme.md) | [Rug and scam checklist](checklists/rug-and-scam.md) |
| <img src="assets/icons/perps.svg" width="20" height="20" align="top" alt=""> **To trade perps with an AI co-pilot** | [23 perps Grok Bots](grok-bots/perps.md) | [Master prompt](prompts/master/ALL.txt) on <img src="assets/logos/fomo.png" width="20" height="20" align="top" alt=""> [Fomo](https://fomo.family/r/savipww) |
| <img src="assets/icons/pm.svg" width="20" height="20" align="top" alt=""> **Prediction markets** | [28 bots and tools](tools/README.md#prediction-markets) | <img src="https://github.com/Kalshi.png?size=40" width="20" height="20" align="top" alt=""> <img src="https://github.com/Polymarket.png?size=40" width="20" height="20" align="top" alt=""> [Kalshi and Polymarket bots](grok-bots/pm.md) |
| <img src="assets/icons/ui/terminal.svg" width="20" height="20" align="top" alt=""> **Claude Code or Codex to run my desk** | [AGENTS.md](AGENTS.md) + [skills/trading-desk](skills/trading-desk/SKILL.md) | [MCP servers](tools/README.md#mcp-servers-and-clis) |
| <img src="assets/icons/ui/server.svg" width="20" height="20" align="top" alt=""> **My own bot on my own server** | [Open trading bots](tools/README.md#open-trading-bots) | [Before you go live](checklists/before-you-go-live.md) |
| <img src="assets/icons/ui/lab.svg" width="20" height="20" align="top" alt=""> **To test an idea before money** | [Data, models and journals](tools/README.md#data-models-and-journals) | [Risk rules](checklists/risk-rules.md) |

**Or use a coding agent.** Open this repo in Claude Code, Codex or Gemini CLI and say: *set up my trading desk*. It follows [AGENTS.md](AGENTS.md): asks what you trade, installs only what you pick, writes your rules to `DESK_RULES.md` and stops before any order. Grok Bot users: [GROKBOT.md](GROKBOT.md).

---

## <img src="assets/icons/ui/layers.svg" width="20" height="20" align="top" alt=""> The desk, layer by layer

| Layer | What does the job | Where |
|---|---|---|
| <img src="assets/icons/ui/brain.svg" width="20" height="20" align="top" alt=""> **Brain** | Any model: <img src="assets/icons/brand/grok.svg" width="20" height="20" align="top" alt=""> Grok, <img src="assets/icons/brand/claude.svg" width="20" height="20" align="top" alt=""> Claude, <img src="assets/icons/brand/openai.svg" width="20" height="20" align="top" alt=""> GPT/Codex, <img src="assets/icons/brand/googlegemini.svg" width="20" height="20" align="top" alt=""> Gemini | [AGENTS.md](AGENTS.md) · [GROKBOT.md](GROKBOT.md) |
| <img src="assets/icons/ui/eyes.svg" width="20" height="20" align="top" alt=""> **Eyes** | Grok Bots that watch news, wallets, funding and odds for you | [Grok Bots](grok-bots/README.md) |
| <img src="assets/icons/ui/hands.svg" width="20" height="20" align="top" alt=""> **Hands** | MCP servers and CLIs that read markets and place orders on <img src="https://github.com/hyperliquid-dex.png?size=40" width="20" height="20" align="top" alt=""> Hyperliquid, <img src="assets/icons/brand/binance.svg" width="20" height="20" align="top" alt=""> Binance, <img src="https://github.com/Kalshi.png?size=40" width="20" height="20" align="top" alt=""> Kalshi, <img src="https://github.com/Polymarket.png?size=40" width="20" height="20" align="top" alt=""> Polymarket and more | [MCP servers](tools/README.md#mcp-servers-and-clis) |
| <img src="assets/icons/ui/engine.svg" width="20" height="20" align="top" alt=""> **Engine** | Open bots and agent desks that run your rules 24/7 | [Bots](tools/README.md#open-trading-bots) · [Agents](tools/README.md#ai-agent-desks) |
| <img src="assets/icons/ui/playbook.svg" width="20" height="20" align="top" alt=""> **Playbook** | Prompts that interview you, build, test and report | [Prompts](prompts/README.md) |
| <img src="assets/icons/ui/brakes.svg" width="20" height="20" align="top" alt=""> **Brakes** | Risk rules, kill switch, scam checks | [Checklists](checklists/README.md) |
| <img src="assets/icons/ui/venue.svg" width="20" height="20" align="top" alt=""> **Venue** | Where the orders go. savipww trades on <img src="assets/logos/fomo.png" width="20" height="20" align="top" alt=""> Fomo | [Trade here](https://fomo.family/r/savipww) |

### <img src="assets/icons/ui/compare.svg" width="20" height="20" align="top" alt=""> How this compares

| | This repo | Paid "desk" group | One bot on its own |
|---|---|---|---|
| Price | Free | Monthly fee | Free or fee |
| You can read every line | Yes | No | Sometimes |
| Works with any model | <img src="assets/icons/brand/grok.svg" width="20" height="20" align="top" alt=""> <img src="assets/icons/brand/claude.svg" width="20" height="20" align="top" alt=""> <img src="assets/icons/brand/openai.svg" width="20" height="20" align="top" alt=""> <img src="assets/icons/brand/googlegemini.svg" width="20" height="20" align="top" alt=""> | Whatever they chose | One |
| Risk rules and kill switch | [Written out](checklists/risk-rules.md), yours to set | Their call | Rarely |
| Tells you what it dropped and why | [34 entries](graveyard.md) | No | No |
| Promises returns | Never | Often | Often |

---

## <img src="assets/icons/ui/grokbots.svg" width="20" height="20" align="top" alt=""> Grok Bots

157 bots in 8 categories. <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> research only · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> practice account · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> you approve · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> trades on its own. Each one has its own page and an **Add** link.

| Category | Bots | By mode | Most hands-on |
|---|--:|---|---|
| <img src="assets/icons/meme.svg" width="20" height="20" align="top" alt=""> **[Memecoins and on-chain](grok-bots/meme.md)** | 37 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 21 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 1 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 8 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 7 | <a href="grok-bots/bots/hedge-fund-bot.md"><img src="assets/faces/hedge-fund-bot.svg" width="18" height="18" align="top" alt=""></a> [Hedge Fund Bot](https://x.ai/bot/GXCuANH-cyuMWAhPIvAIJ)<br><a href="grok-bots/bots/sato-base-bot.md"><img src="assets/faces/sato-base-bot.svg" width="18" height="18" align="top" alt=""></a> [Sato Base Bot](https://x.ai/bot/iv-NtTB_VGJGm-8x5XasG)<br><a href="grok-bots/bots/sato-solana-agent.md"><img src="assets/faces/sato-solana-agent.svg" width="18" height="18" align="top" alt=""></a> [Sato Solana Agent](https://x.ai/bot/Y93IufBUrNrflIdqUxk-L) |
| <img src="assets/icons/perps.svg" width="20" height="20" align="top" alt=""> **[Perps and crypto](grok-bots/perps.md)** | 23 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 4 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 4 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 5 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 10 | <a href="grok-bots/bots/cybercab-fund-desk.md"><img src="assets/faces/cybercab-fund-desk.svg" width="18" height="18" align="top" alt=""></a> [CYBERCAB Fund Desk](https://x.ai/bot/4AYUWc2XcQ64qluMXPV8l)<br><a href="grok-bots/bots/coin.md"><img src="assets/faces/coin.svg" width="18" height="18" align="top" alt=""></a> [Coin](https://x.ai/bot/QOQRcpreItQijaazrJ7wp)<br><a href="grok-bots/bots/degen-desk.md"><img src="assets/faces/degen-desk.svg" width="18" height="18" align="top" alt=""></a> [Degen Desk](https://x.ai/bot/zUyruK1UtFab0t02U14uF) |
| <img src="assets/icons/pm.svg" width="20" height="20" align="top" alt=""> **[Prediction markets](grok-bots/pm.md)** | 15 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 10 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 1 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 2 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 2 | <a href="grok-bots/bots/poly.md"><img src="assets/faces/poly.svg" width="18" height="18" align="top" alt=""></a> [Poly](https://x.ai/bot/SsueZlvfIofQlAnhk_bod)<br><a href="grok-bots/bots/trading-bot.md"><img src="assets/faces/trading-bot.svg" width="18" height="18" align="top" alt=""></a> [Trading Bot](https://x.ai/bot/VFHfRAamlF0bX2o2ySnym)<br><a href="grok-bots/bots/kalshi-bot.md"><img src="assets/faces/kalshi-bot.svg" width="18" height="18" align="top" alt=""></a> [Kalshi Bot](https://x.ai/bot/Opkg9YD0R9Ck1n9NGaB2f) |
| <img src="assets/icons/desk.svg" width="20" height="20" align="top" alt=""> **[Full desks](grok-bots/desk.md)** | 13 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 2 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 8 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 2 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 1 | <a href="grok-bots/bots/trading-desk-chief.md"><img src="assets/faces/trading-desk-chief.svg" width="18" height="18" align="top" alt=""></a> [Trading Desk Chief](https://x.ai/bot/hwk-dYnLyyC_WDFDzNc8a)<br><a href="grok-bots/bots/chief-of-staff-2.md"><img src="assets/faces/chief-of-staff-2.svg" width="18" height="18" align="top" alt=""></a> [Chief of Staff](https://x.ai/bot/CB5jWtH5syjPCb1Ccb5Ve)<br><a href="grok-bots/bots/wire.md"><img src="assets/faces/wire.svg" width="18" height="18" align="top" alt=""></a> [Wire](https://x.ai/bot/y73FMiyQPFY_IdrbckyFj) |
| <img src="assets/icons/signals.svg" width="20" height="20" align="top" alt=""> **[Chart setups](grok-bots/signals.md)** | 9 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 6 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 0 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 3 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 0 | <a href="grok-bots/bots/9-ema-grok-bot.md"><img src="assets/faces/9-ema-grok-bot.svg" width="18" height="18" align="top" alt=""></a> [9 EMA Grok bot](https://x.ai/bot/QgvPQkHy3RwHJ7pPcKdPG)<br><a href="grok-bots/bots/macd-indicator-bot.md"><img src="assets/faces/macd-indicator-bot.svg" width="18" height="18" align="top" alt=""></a> [MACD Indicator Bot](https://x.ai/bot/Czgr3EViXAkdzZ_jM3hAZ)<br><a href="grok-bots/bots/rsi-indicator-bot.md"><img src="assets/faces/rsi-indicator-bot.svg" width="18" height="18" align="top" alt=""></a> [RSI Indicator Bot](https://x.ai/bot/Cjn6YQ377TLVjJYGwkLEq) |
| <img src="assets/icons/backtest.svg" width="20" height="20" align="top" alt=""> **[Backtests and call checks](grok-bots/backtest.md)** | 9 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 8 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 1 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 0 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 0 | <a href="grok-bots/bots/strategy-lab.md"><img src="assets/faces/strategy-lab.svg" width="18" height="18" align="top" alt=""></a> [Strategy Lab](https://x.ai/bot/lFHHv5ywd-IQRxQV7Vder)<br><a href="grok-bots/bots/backtest-forensics-lab.md"><img src="assets/faces/backtest-forensics-lab.svg" width="18" height="18" align="top" alt=""></a> [Backtest Forensics Lab](https://x.ai/bot/p7oqGCeaRvTirZ0dcZdpP)<br><a href="grok-bots/bots/crypto-ablation-lab.md"><img src="assets/faces/crypto-ablation-lab.svg" width="18" height="18" align="top" alt=""></a> [Crypto Ablation Lab](https://x.ai/bot/lVFRArQ6QrJOsywhND0Uk) |
| <img src="assets/icons/risk.svg" width="20" height="20" align="top" alt=""> **[Risk and journals](grok-bots/risk.md)** | 13 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 13 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 0 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 0 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 0 | <a href="grok-bots/bots/auto-rebalancer.md"><img src="assets/faces/auto-rebalancer.svg" width="18" height="18" align="top" alt=""></a> [Auto-rebalancer](https://x.ai/bot/S7VvyfKxW0pP19XIZpQBo)<br><a href="grok-bots/bots/behavioral-post-mortem-analyst.md"><img src="assets/faces/behavioral-post-mortem-analyst.svg" width="18" height="18" align="top" alt=""></a> [Behavioral Post-Mortem Analyst](https://x.ai/bot/cmmcspTxgjaB0qQsdCTwM)<br><a href="grok-bots/bots/crypto-trade-journal-risk-coach.md"><img src="assets/faces/crypto-trade-journal-risk-coach.svg" width="18" height="18" align="top" alt=""></a> [Crypto Trade Journal & Risk Coach](https://x.ai/bot/TLnEj5zWb5CE-fzDIMBoy) |
| <img src="assets/icons/news.svg" width="20" height="20" align="top" alt=""> **[News and sentiment](grok-bots/news.md)** | 38 | <img src="assets/icons/mode-research.svg" width="10" height="10" alt=""> 38 · <img src="assets/icons/mode-practice.svg" width="10" height="10" alt=""> 0 · <img src="assets/icons/mode-approve.svg" width="10" height="10" alt=""> 0 · <img src="assets/icons/mode-auto.svg" width="10" height="10" alt=""> 0 | <a href="grok-bots/bots/btc-morning.md"><img src="assets/faces/btc-morning.svg" width="18" height="18" align="top" alt=""></a> [BTC Morning](https://x.ai/bot/g277U934RhgDJV0hFSvDu)<br><a href="grok-bots/bots/btc-morning-briefing.md"><img src="assets/faces/btc-morning-briefing.svg" width="18" height="18" align="top" alt=""></a> [BTC Morning Briefing](https://x.ai/bot/wmi1_HJrCLNu9Te62f0TC)<br><a href="grok-bots/bots/btc-morning-market-call.md"><img src="assets/faces/btc-morning-market-call.svg" width="18" height="18" align="top" alt=""></a> [BTC Morning Market Call](https://x.ai/bot/9gZ3YgC4maIZJcV9Pyc2e) |

<sub>Browse them with filters on [grokbots.trade](https://grokbots.trade), or get the raw data in [`data/grok-bots.json`](data/grok-bots.json).</sub>

---

## <img src="assets/icons/ui/tools.svg" width="20" height="20" align="top" alt=""> Open-source tools

84 repos, each checked with the GitHub API on 2026-12-11: exists, not archived, code pushed in the last 60 days, real star count. We did not run them: read the code before you hand anything a key.

| Shelf | Tools | What is on it |
|---|--:|---|
| <img src="assets/icons/bots.svg" width="20" height="20" align="top" alt=""> **[Open trading bots](tools/README.md#open-trading-bots)** | 13 | Run them on your own machine or server. You own the keys and the code. |
| <img src="assets/icons/agents.svg" width="20" height="20" align="top" alt=""> **[AI agent desks](tools/README.md#ai-agent-desks)** | 12 | Teams of LLM agents that research, debate and size trades. |
| <img src="assets/icons/prediction.svg" width="20" height="20" align="top" alt=""> **[Prediction markets](tools/README.md#prediction-markets)** | 13 | Polymarket and Kalshi agents, data and engines. |
| <img src="assets/icons/mcp.svg" width="20" height="20" align="top" alt=""> **[MCP servers and CLIs](tools/README.md#mcp-servers-and-clis)** | 18 | Plug exchanges and market data into Claude, Codex, Gemini or any MCP client. |
| <img src="assets/icons/skills.svg" width="20" height="20" align="top" alt=""> **[Skills for Claude Code and Codex](tools/README.md#skills-for-claude-code-and-codex)** | 13 | Drop-in SKILL.md packs that teach your coding agent a trading job. |
| <img src="assets/icons/data.svg" width="20" height="20" align="top" alt=""> **[Data, models and journals](tools/README.md#data-models-and-journals)** | 11 | Feeds, forecasting models, backtest engines and your trade journal. |
| <img src="assets/icons/safety.svg" width="20" height="20" align="top" alt=""> **[Safety](tools/README.md#safety)** | 4 | Check a token or a bot before your money touches it. |

### <img src="assets/icons/bots.svg" width="22" height="22" align="top" alt=""> Open trading bots

Run them on your own machine or server. You own the keys and the code.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/freqtrade.png?size=40" width="20" height="20" align="top" alt=""> **[freqtrade](tools/freqtrade.md)** <sub>[repo](https://github.com/freqtrade/freqtrade)</sub> | 57.8k | Trader | Crypto bot you run on your own machine: strategies in Python, backtests, hyperopt and a Telegram remote. |
| <img src="https://github.com/nautechsystems.png?size=40" width="20" height="20" align="top" alt=""> **[nautilus_trader](tools/nautilus-trader.md)** <sub>[repo](https://github.com/nautechsystems/nautilus_trader)</sub> | 32.2k | Pro | Event-driven trading engine where the backtest and the live code are the same code. |
| <img src="https://github.com/QuantConnect.png?size=40" width="20" height="20" align="top" alt=""> **[Lean](tools/lean.md)** <sub>[repo](https://github.com/QuantConnect/Lean)</sub> | 23k | Pro | The open engine behind QuantConnect: research, backtest and live trading for many asset classes. |
| <img src="https://github.com/hummingbot.png?size=40" width="20" height="20" align="top" alt=""> **[hummingbot](tools/hummingbot.md)** <sub>[repo](https://github.com/hummingbot/hummingbot)</sub> | 21.7k | Pro | Market-making and arbitrage bot framework that connects to CEX and DEX venues. |
| <img src="https://github.com/jesse-ai.png?size=40" width="20" height="20" align="top" alt=""> **[jesse](tools/jesse.md)** <sub>[repo](https://github.com/jesse-ai/jesse)</sub> | 8.9k | Trader | Python framework to research, backtest and run crypto strategies with a clean API. |

<sub>+8 more in [tools/README.md](tools/README.md#open-trading-bots)</sub>

### <img src="assets/icons/agents.svg" width="22" height="22" align="top" alt=""> AI agent desks

Teams of LLM agents that research, debate and size trades.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/TauricResearch.png?size=40" width="20" height="20" align="top" alt=""> **[TradingAgents](tools/tradingagents.md)** <sub>[repo](https://github.com/TauricResearch/TradingAgents)</sub> | 126.1k | Trader | Multi-agent LLM framework: analysts, bull and bear researchers, a trader and a risk team debate each trade. |
| <img src="https://github.com/virattt.png?size=40" width="20" height="20" align="top" alt=""> **[ai-hedge-fund](tools/ai-hedge-fund.md)** <sub>[repo](https://github.com/virattt/ai-hedge-fund)</sub> | 65.1k | Beginner | A team of AI agents modeled on famous investors that each write a view on a stock. |
| <img src="https://github.com/HKUDS.png?size=40" width="20" height="20" align="top" alt=""> **[Vibe-Trading](tools/vibe-trading.md)** <sub>[repo](https://github.com/HKUDS/Vibe-Trading)</sub> | 40k | Beginner | A personal trading agent you talk to in plain language: research, backtests and strategy code from a chat. |
| <img src="https://github.com/AI4Finance-Foundation.png?size=40" width="20" height="20" align="top" alt=""> **[FinRL](tools/finrl.md)** <sub>[repo](https://github.com/AI4Finance-Foundation/FinRL)</sub> | 17.3k | Pro | Reinforcement learning for trading: environments, agents and tutorials. |
| <img src="https://github.com/microsoft.png?size=40" width="20" height="20" align="top" alt=""> **[RD-Agent](tools/rd-agent.md)** <sub>[repo](https://github.com/microsoft/RD-Agent)</sub> | 15.7k | Trader | Microsoft's agent that proposes quant factors and models, writes the code, backtests them and iterates on the results. |

<sub>+7 more in [tools/README.md](tools/README.md#ai-agent-desks)</sub>

### <img src="assets/icons/prediction.svg" width="22" height="22" align="top" alt=""> Prediction markets

Polymarket and Kalshi agents, data and engines.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/Jon-Becker.png?size=40" width="20" height="20" align="top" alt=""> **[prediction-market-analysis](tools/prediction-market-analysis.md)** <sub>[repo](https://github.com/Jon-Becker/prediction-market-analysis)</sub> | 4k | Pro | Framework and the largest public dataset of Polymarket and Kalshi market and trade data. |
| <img src="https://github.com/alsk1992.png?size=40" width="20" height="20" align="top" alt=""> **[CloddsBot](tools/cloddsbot.md)** <sub>[repo](https://github.com/alsk1992/CloddsBot)</sub> | 3.2k | Trader | AI trading agent across Polymarket, Kalshi, Binance, Hyperliquid and Solana DEXs. |
| <img src="https://github.com/komako-workshop.png?size=40" width="20" height="20" align="top" alt=""> **[digital-oracle](tools/digital-oracle.md)** <sub>[repo](https://github.com/komako-workshop/digital-oracle)</sub> | 947 | Beginner | Agent skill for Claude Code and Cursor that reads 24 live market data sources with no API key. |
| <img src="https://github.com/ryanfrigo.png?size=40" width="20" height="20" align="top" alt=""> **[kalshi-ai-trading-bot](tools/kalshi-ai-trading-bot.md)** <sub>[repo](https://github.com/ryanfrigo/kalshi-ai-trading-bot)</sub> | 673 | Trader | Kalshi toolkit with a CLI, MCP server and Claude skill that measures whether you actually beat the book. |
| <img src="https://github.com/yorkeccak.png?size=40" width="20" height="20" align="top" alt=""> **[Polyseer](tools/polyseer.md)** <sub>[repo](https://github.com/yorkeccak/Polyseer)</sub> | 669 | Trader | Paste any Polymarket or Kalshi market URL and it runs a deep research pass that returns a calibrated probability versus the market price, with evidence, catalysts and risks. |

<sub>+8 more in [tools/README.md](tools/README.md#prediction-markets)</sub>

### <img src="assets/icons/mcp.svg" width="22" height="22" align="top" alt=""> MCP servers and CLIs

Plug exchanges and market data into Claude, Codex, Gemini or any MCP client.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/atilaahmettaner.png?size=40" width="20" height="20" align="top" alt=""> **[tradingmcp](tools/tradingmcp.md)** <sub>[repo](https://github.com/atilaahmettaner/tradingmcp)</sub> | 5.4k | Beginner | MCP server for market analysis: quotes, options, smart-money analysis, walk-forward backtests and news sentiment. |
| <img src="https://github.com/hyperliquid-dex.png?size=40" width="20" height="20" align="top" alt=""> **[hyperliquid-python-sdk](tools/hyperliquid-python-sdk.md)** <sub>[repo](https://github.com/hyperliquid-dex/hyperliquid-python-sdk)</sub> | 1.9k | Pro | Official Python SDK for the Hyperliquid API. |
| <img src="https://github.com/coinbase.png?size=40" width="20" height="20" align="top" alt=""> **[agentkit](tools/agentkit.md)** <sub>[repo](https://github.com/coinbase/agentkit)</sub> | 1.4k | Pro | Coinbase toolkit that gives an AI agent its own wallet and on-chain actions. |
| <img src="https://github.com/alpacahq.png?size=40" width="20" height="20" align="top" alt=""> **[alpaca-mcp-server](tools/alpaca-mcp-server.md)** <sub>[repo](https://github.com/alpacahq/alpaca-mcp-server)</sub> | 1.2k | Beginner | Official Alpaca MCP server: trade stocks, ETFs, crypto and options in plain English from your AI tool. |
| <img src="https://github.com/marc-shade.png?size=40" width="20" height="20" align="top" alt=""> **[world-intel-mcp](tools/world-intel-mcp.md)** <sub>[repo](https://github.com/marc-shade/world-intel-mcp)</sub> | 1.1k | Trader | A 160-tool MCP server that pulls real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflicts and more. |

<sub>+13 more in [tools/README.md](tools/README.md#mcp-servers-and-clis)</sub>

### <img src="assets/icons/skills.svg" width="22" height="22" align="top" alt=""> Skills for Claude Code and Codex

Drop-in SKILL.md packs that teach your coding agent a trading job.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/mvanhorn.png?size=40" width="20" height="20" align="top" alt=""> **[last30days-skill](tools/last30days-skill.md)** <sub>[repo](https://github.com/mvanhorn/last30days-skill)</sub> | 83.5k | Beginner | Agent skill that researches any topic across Reddit, X, YouTube, TikTok, HN and Polymarket. |
| <img src="https://github.com/anthropics.png?size=40" width="20" height="20" align="top" alt=""> **[financial-services](tools/financial-services.md)** <sub>[repo](https://github.com/anthropics/financial-services)</sub> | 41.8k | Beginner | Anthropic's own reference agents, skills and data connectors for finance work such as comps, DCF, earnings reviews and market research, installable as Claude plugins. |
| <img src="https://github.com/Jakeschincariol.png?size=40" width="20" height="20" align="top" alt=""> **[day-trader-skill](tools/day-trader-skill.md)** <sub>[repo](https://github.com/Jakeschincariol/day-trader-skill)</sub> | 11.8k | Beginner | 11 Claude skills for day trading: chart scans, breaking news, entry timing and outcome replay. |
| <img src="https://github.com/tradermonty.png?size=40" width="20" height="20" align="top" alt=""> **[claude-trading-skills](tools/claude-trading-skills.md)** <sub>[repo](https://github.com/tradermonty/claude-trading-skills)</sub> | 10.6k | Beginner | Claude Code skills for traders: market analysis, charting, economic calendars, screeners, strategy development. |
| <img src="https://github.com/MobiusQuant.png?size=40" width="20" height="20" align="top" alt=""> **[OpenMobius-skill](tools/openmobius-skill.md)** <sub>[repo](https://github.com/MobiusQuant/OpenMobius-skill)</sub> | 749 | Trader | ICT and SMC trading knowledge as a skill for Claude Code, Codex and others. |

<sub>+8 more in [tools/README.md](tools/README.md#skills-for-claude-code-and-codex)</sub>

### <img src="assets/icons/data.svg" width="22" height="22" align="top" alt=""> Data, models and journals

Feeds, forecasting models, backtest engines and your trade journal.

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/microsoft.png?size=40" width="20" height="20" align="top" alt=""> **[qlib](tools/qlib.md)** <sub>[repo](https://github.com/microsoft/qlib)</sub> | 51k | Pro | Microsoft's AI-oriented quant research platform. |
| <img src="https://github.com/ccxt.png?size=40" width="20" height="20" align="top" alt=""> **[ccxt](tools/ccxt.md)** <sub>[repo](https://github.com/ccxt/ccxt)</sub> | 45.2k | Trader | One API for 100+ crypto exchanges and prediction markets in 8 languages. |
| <img src="https://github.com/google-research.png?size=40" width="20" height="20" align="top" alt=""> **[timesfm](tools/timesfm.md)** <sub>[repo](https://github.com/google-research/timesfm)</sub> | 36.2k | Pro | Google Research's pretrained time-series forecasting model. |
| <img src="https://github.com/ranaroussi.png?size=40" width="20" height="20" align="top" alt=""> **[yfinance](tools/yfinance.md)** <sub>[repo](https://github.com/ranaroussi/yfinance)</sub> | 26.1k | Beginner | Download market data from Yahoo Finance. |
| <img src="https://github.com/polakowo.png?size=40" width="20" height="20" align="top" alt=""> **[vectorbt](tools/vectorbt.md)** <sub>[repo](https://github.com/polakowo/vectorbt)</sub> | 10.1k | Pro | Vectorized backtesting and research engine. |

<sub>+6 more in [tools/README.md](tools/README.md#data-models-and-journals)</sub>

---

## <img src="assets/icons/ui/prompts.svg" width="20" height="20" align="top" alt=""> Prompts

44 prompts by [@savipww](https://x.com/savipww). Written for Grok Bot, they work in any agent with a browser and a shell.

| Set | What you get |
|---|---|
| [**Master prompt**](prompts/master/ALL.txt) (21 parts) | Interviews you with 9 questions, writes your desk rules, builds the agents, tests them, sets routines. Nothing moves money until you type LIVE. |
| [**Lessons**](prompts/README.md#lessons) (9) | Each opens the real exchange screen and teaches one thing: margin, liquidation, funding, stops, memecoin safety. Then a quiz. |
| [**Every day**](prompts/README.md#every-day) (6) | Morning check, stop/flat/kill, why did it lose, weekly tune. |
| [**Modules**](prompts/README.md#modules) (8) | Memecoin tracking, token safety, backtests, analyst agents, perps data, news, alerts. |
| [**Skill**](skills/trading-desk/SKILL.md) | The desk rules packed as a SKILL.md for Claude Code and Codex. |

---

## <img src="assets/icons/ui/checklists.svg" width="20" height="20" align="top" alt=""> Checklists

| | |
|---|---|
| <img src="assets/icons/ui/bomb.svg" width="20" height="20" align="top" alt=""> [Rug and scam](checklists/rug-and-scam.md) | 12 checks before you buy any token |
| <img src="assets/icons/ui/mask.svg" width="20" height="20" align="top" alt=""> [Fake bots and repos](checklists/fake-bots-and-repos.md) | How to spot bought stars, drainer "snipers" and clone bots |
| <img src="assets/icons/ui/brakes.svg" width="20" height="20" align="top" alt=""> [Risk rules](checklists/risk-rules.md) | The numbers to write down before the first order, with a calculator |
| <img src="assets/icons/ui/quick.svg" width="20" height="20" align="top" alt=""> [Desk in 10 minutes](checklists/desk-in-10-minutes.md) | From zero to a working research desk, no code |
| <img src="assets/icons/ui/golive.svg" width="20" height="20" align="top" alt=""> [Before you go live](checklists/before-you-go-live.md) | The gate between practice and real orders |

### <img src="assets/icons/ui/shield.svg" width="20" height="20" align="top" alt=""> Safety tools

| Tool | Stars | Level | What it does |
|---|--:|---|---|
| <img src="https://github.com/h100envy.png?size=40" width="20" height="20" align="top" alt=""> **[crawl-hive](tools/crawl-hive.md)** <sub>[repo](https://github.com/h100envy/crawl-hive)</sub> | 155 | Beginner | Memecoin safety swarm: bundles, snipers, linked wallets, bubble map, LP locks and dev history. |
| <img src="https://github.com/snyk.png?size=40" width="20" height="20" align="top" alt=""> **[agent-scan](tools/agent-scan.md)** <sub>[repo](https://github.com/snyk/agent-scan)</sub> | 3.3k | Beginner | Scans the MCP servers and agent skills installed on your machine for prompt injection, tool poisoning and malicious behaviour. |
| <img src="https://github.com/NVIDIA.png?size=40" width="20" height="20" align="top" alt=""> **[SkillSpector](tools/skillspector.md)** <sub>[repo](https://github.com/NVIDIA/SkillSpector)</sub> | 29.5k | Beginner | NVIDIA's scanner for AI agent skills that flags malicious patterns, prompt injection, data exfiltration and supply chain risks. |
| <img src="https://github.com/Steward-Fi.png?size=40" width="20" height="20" align="top" alt=""> **[steward](tools/steward.md)** <sub>[repo](https://github.com/Steward-Fi/steward)</sub> | 98 | Beginner | A self-hosted wallet and credential proxy for agents that encrypts keys and enforces policies and human approval before signing. |

| Site | What it is for |
|---|---|
| **[RugCheck](https://rugcheck.xyz)** | Solana token risk report: mint and freeze authority, top holders, LP lock. |
| **[Bubblemaps](https://bubblemaps.io)** | See if the top holders are secretly the same wallet cluster. |
| **[Honeypot.is](https://honeypot.is)** | Simulates a buy and a sell on EVM tokens to catch coins you cannot sell. |
| **[Revoke.cash](https://revoke.cash)** | See and cancel token approvals you gave to old contracts. |
| **[De.Fi Scanner](https://de.fi/scanner)** | Contract scanner for EVM tokens: owner powers, proxies, honeypot flags. |

---

## <img src="assets/icons/ui/graveyard.svg" width="20" height="20" align="top" alt=""> The graveyard

34 repos you will see in other lists that we left out: **agents** (dead), **py-clob-client** (dead), **tvscreener** (dead), **hhxg-top-hhxg-python** (dead), **rs-clob-client** (dead), **goat** (dead), and more. [See all and why →](graveyard.md)

---

## <img src="assets/icons/ui/contribute.svg" width="20" height="20" align="top" alt=""> Contribute

Found a bot, a tool or a dead link? [Open an issue](https://github.com/blsssdsavip/ai-trading-desk/issues/new/choose) or send a PR: edit one entry in [`data/tools.json`](data/tools.json), run `python scripts/build.py`, done. Rules in [CONTRIBUTING.md](CONTRIBUTING.md). Credits for data and ideas we reused are in [CREDITS.md](CREDITS.md).

## <img src="assets/icons/ui/license.svg" width="20" height="20" align="top" alt=""> License and disclaimer

Code MIT, written content and data CC BY 4.0. Each linked tool keeps its own license. This is not financial advice: bots lose money too, leverage can take the whole margin, and nobody here will ask for your keys. Full text in [DISCLAIMER.md](DISCLAIMER.md).

---

<div align="center">

**New bots, tools and desk setups almost every day on X.**

<a href="https://x.com/intent/follow?screen_name=savipww"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/follow-dark.png"><img alt="Follow @savipww on X" src="assets/buttons/follow-light.png" height="48"></picture></a>&nbsp;
<a href="https://fomo.family/r/savipww"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/trade-dark.png"><img alt="Trade here on Fomo" src="assets/buttons/trade-light.png" height="48"></picture></a>&nbsp;
<a href="https://grokbots.trade"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/site-dark.png"><img alt="grokbots.trade" src="assets/buttons/site-light.png" height="48"></picture></a>&nbsp;
<a href="https://t.me/+GrPfolvACZg2OTMy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/buttons/telegram-dark.png"><img alt="Telegram" src="assets/buttons/telegram-light.png" height="48"></picture></a>

<sub>Made by <a href="https://x.com/savipww">@savipww</a> · <a href="https://grokbots.trade">grokbots.trade</a> · Last verified 2026-12-11 · Not affiliated with xAI, Anthropic, OpenAI, Google or any project listed</sub>

</div>
