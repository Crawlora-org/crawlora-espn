# Crawlora ESPN API client for Ruby (`crawlora-espn`)

This Ruby gem calls Crawlora's hosted ESPN API at `https://api.crawlora.net/api/v1`. It exposes 14 endpoints covering scores, standings, schedules, rosters, player statistics, and sports news; it does not call or scrape ESPN directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-pricing)

## Install

```ruby
gem "crawlora-espn"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/espn"

client = Crawlora::Espn::Client.new
result = client.request("espn-scoreboard", JSON.parse("{\"sport\": \"basketball\", \"league\": \"nba\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 14 API operations.

```ruby
client = Crawlora::Espn::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported ESPN API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-espn/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-espn) for account setup, the API operation reference, and release history.
