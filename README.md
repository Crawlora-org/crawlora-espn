# ESPN clients for Crawlora

Official Crawlora client packages for the hosted ESPN API. Access 14 API endpoints covering scores, standings, schedules, rosters, player statistics, and sports news from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape ESPN locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by ESPN or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/espn`](javascript/README.md)
- Python: [`crawlora-espn`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-espn`](go.mod)
- Ruby: [`crawlora-espn`](ruby/README.md)
- Java: [`net.crawlora:crawlora-espn:0.1.0`](java/README.md)
- PHP: [`crawlora/espn`](php/README.md)
- Rust: [`crawlora-espn`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 14 selected public ESPN API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
