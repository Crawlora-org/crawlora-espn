# Crawlora ESPN API client for Java

The official Java client for Crawlora's hosted ESPN API. It exposes 14 endpoints covering scores, standings, schedules, rosters, player statistics, and sports news. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-espn</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-console) to get an API key.

```java
import net.crawlora.espn.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.scoreboard(Map.ofEntries(Map.entry("sport", "basketball"), Map.entry("league", "nba")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported ESPN API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-espn/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-espn)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=espn-java-api-docs)
