# Crawlora ESPN API client for PHP (`crawlora/espn`)

This PHP package calls Crawlora's hosted ESPN API at `https://api.crawlora.net/api/v1`. It exposes 14 endpoints covering scores, standings, schedules, rosters, player statistics, and sports news. It does not call or scrape ESPN directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-pricing)

## Install

```sh
composer require crawlora/espn
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Espn\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("espn-scoreboard", ['sport' => 'basketball', 'league' => 'nba']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 14 API operations.

## Supported ESPN API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-espn/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-espn). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-espn/blob/main/docs/usage.md).
