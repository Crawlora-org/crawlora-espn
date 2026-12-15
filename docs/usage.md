# ESPN API endpoint reference and client usage

This reference lists all 14 public ESPN API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/espn`, `crawlora-espn`, and `crawlora-espn` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape ESPN locally; Crawlora is independent from and not endorsed by ESPN or its owners.

The package tracks the public API contract revision `sha256:010d01119a936fe83fb2d9ae1cb416d213d77275f47f6358d7592926562204bd` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `espn`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `athlete` | `athlete` | `espn.athlete` | `GET /espn/athlete` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `athlete` (query, required) | ESPN athlete |
| `athleteGamelog` | `athlete_gamelog` | `espn.athlete_gamelog` | `GET /espn/athlete-gamelog` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `athlete` (query, required), `season` (query, optional), `category` (query, optional; values: `batting`, `pitching`) | ESPN athlete game log |
| `athleteSplits` | `athlete_splits` | `espn.athlete_splits` | `GET /espn/athlete-splits` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`), `athlete` (query, required), `season` (query, optional), `category` (query, optional; values: `batting`, `pitching`, `per_game`, `total`, `per_48`) | ESPN athlete season splits |
| `gameSummary` | `game_summary` | `espn.game_summary` | `GET /espn/game-summary` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `event` (query, required) | ESPN game summary |
| `news` | `news` | `espn.news` | `GET /espn/news` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`) | ESPN league news |
| `rankings` | `rankings` | `espn.rankings` | `GET /espn/rankings` | `sport` (query, required; values: `football`, `basketball`), `league` (query, required; values: `college-football`, `mens-college-basketball`, `womens-college-basketball`) | ESPN poll rankings |
| `scoreboard` | `scoreboard` | `espn.scoreboard` | `GET /espn/scoreboard` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `dates` (query, optional), `week` (query, optional), `seasontype` (query, optional; values: `1`, `2`, `3`, `4`) | ESPN scoreboard |
| `standings` | `standings` | `espn.standings` | `GET /espn/standings` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `season` (query, optional), `seasontype` (query, optional; values: `1`, `2`, `3`) | ESPN standings |
| `team` | `team` | `espn.team` | `GET /espn/team` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `team` (query, required) | ESPN team detail |
| `teamRoster` | `team_roster` | `espn.team_roster` | `GET /espn/team-roster` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `team` (query, required) | ESPN team roster |
| `teams` | `teams` | `espn.teams` | `GET /espn/teams` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`) | ESPN team list |
| `teamSchedule` | `team_schedule` | `espn.team_schedule` | `GET /espn/team-schedule` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `team` (query, required), `season` (query, optional), `seasontype` (query, optional; values: `1`, `2`, `3`, `4`), `fixture` (query, optional) | ESPN team schedule |
| `teamStats` | `team_stats` | `espn.team_stats` | `GET /espn/team-stats` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`), `team` (query, required), `season` (query, optional), `seasontype` (query, optional; values: `1`, `2`, `3`, `4`) | ESPN team season statistics |
| `transactions` | `transactions` | `espn.transactions` | `GET /espn/transactions` | `sport` (query, required; values: `football`, `basketball`, `baseball`, `hockey`, `soccer`), `league` (query, required; values: `nfl`, `college-football`, `nba`, `wnba`, `mens-college-basketball`, `womens-college-basketball`, `mlb`, `nhl`, `eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `usa.1`, `uefa.champions`), `team` (query, optional), `season` (query, optional), `page` (query, optional), `limit` (query, optional) | ESPN league transactions |

## Client forms

- JavaScript: import `ESPNClient` (also exported as `Client`) from `@crawlora-org/espn`; use `new ESPNClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ESPNClient` (also exported as `Client`) from `crawlora_espn`; use `with ESPNClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncESPNClient`, used with `async with` and `await`.
- Rust: add `crawlora-espn` with Cargo; import `Client` and the generated operation parameter struct, then call `client.espn.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-espn/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
