# @crawlora-org/espn — ESPN API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted ESPN API.
It exposes 14 API endpoints for scores, standings, schedules, rosters, player statistics, and sports news through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-homepage). It does not run a browser or scrape ESPN locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by ESPN or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-pricing)

## Install

```sh
npm install @crawlora-org/espn
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ESPNClient } from "@crawlora-org/espn";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ESPNClient({ apiKey });
const result1 = await client.scoreboard({ sport: "basketball", league: "nba" });
console.log(result1);
const result2 = await client.standings({ sport: "basketball", league: "nba" });
console.log(result2);
```

The client also exports `Client` as an alias for `ESPNClient`. Operation
methods are available directly in camelCase and through the `espn`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-espn/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-espn/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported ESPN API endpoints

This package exposes each route below as a direct method and through the `espn` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-espn/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/espn/athlete` | `espn-athlete` | ESPN athlete |
| `GET` | `/espn/athlete-gamelog` | `espn-athlete-gamelog` | ESPN athlete game log |
| `GET` | `/espn/athlete-splits` | `espn-athlete-splits` | ESPN athlete season splits |
| `GET` | `/espn/game-summary` | `espn-game-summary` | ESPN game summary |
| `GET` | `/espn/news` | `espn-news` | ESPN league news |
| `GET` | `/espn/rankings` | `espn-rankings` | ESPN poll rankings |
| `GET` | `/espn/scoreboard` | `espn-scoreboard` | ESPN scoreboard |
| `GET` | `/espn/standings` | `espn-standings` | ESPN standings |
| `GET` | `/espn/team` | `espn-team` | ESPN team detail |
| `GET` | `/espn/team-roster` | `espn-team-roster` | ESPN team roster |
| `GET` | `/espn/team-schedule` | `espn-team-schedule` | ESPN team schedule |
| `GET` | `/espn/team-stats` | `espn-team-stats` | ESPN team season statistics |
| `GET` | `/espn/teams` | `espn-teams` | ESPN team list |
| `GET` | `/espn/transactions` | `espn-transactions` | ESPN league transactions |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
