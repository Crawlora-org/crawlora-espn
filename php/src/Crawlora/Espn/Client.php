<?php

declare(strict_types=1);

namespace Crawlora\Espn;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'espn';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 14;
    public const OPERATION_IDS = ["espn-athlete", "espn-athlete-gamelog", "espn-athlete-splits", "espn-game-summary", "espn-news", "espn-rankings", "espn-scoreboard", "espn-standings", "espn-team", "espn-team-roster", "espn-team-schedule", "espn-team-stats", "espn-teams", "espn-transactions"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"espn-athlete": {"bodyParam": null, "bodyRequired": false, "id": "espn-athlete", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric ESPN athlete (player) id", "in": "query", "name": "athlete", "required": true, "type": "string", "x-example": "3139477"}], "path": "/espn/athlete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "athlete", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-athlete-gamelog": {"bodyParam": null, "bodyRequired": false, "id": "espn-athlete-gamelog", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric ESPN athlete (player) id", "in": "query", "name": "athlete", "required": true, "type": "string", "x-example": "3139477"}, {"description": "Four-digit ESPN season year from available_seasons; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Stat view (baseball only)", "enum": ["batting", "pitching"], "in": "query", "name": "category", "type": "string"}], "path": "/espn/athlete-gamelog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "athlete", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["batting", "pitching"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-athlete-splits": {"bodyParam": null, "bodyRequired": false, "id": "espn-athlete-splits", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric ESPN athlete (player) id", "in": "query", "name": "athlete", "required": true, "type": "string", "x-example": "3139477"}, {"description": "Four-digit ESPN season year from available_seasons; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Stat view: batting or pitching (baseball); per_game, total or per_48 (basketball)", "enum": ["batting", "pitching", "per_game", "total", "per_48"], "in": "query", "name": "category", "type": "string"}], "path": "/espn/athlete-splits", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "athlete", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["batting", "pitching", "per_game", "total", "per_48"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-game-summary": {"bodyParam": null, "bodyRequired": false, "id": "espn-game-summary", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "baseball"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "mlb"}, {"description": "Numeric ESPN event (game) id", "in": "query", "name": "event", "required": true, "type": "string", "x-example": "401816033"}], "path": "/espn/game-summary", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "event", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-news": {"bodyParam": null, "bodyRequired": false, "id": "espn-news", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "basketball"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}], "path": "/espn/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-rankings": {"bodyParam": null, "bodyRequired": false, "id": "espn-rankings", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "College league key", "enum": ["college-football", "mens-college-basketball", "womens-college-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "college-football"}], "path": "/espn/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["college-football", "mens-college-basketball", "womens-college-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "espn-scoreboard", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Date or range as YYYYMMDD, YYYYMMDD-YYYYMMDD, or YYYY; defaults to the current scoreboard", "in": "query", "name": "dates", "type": "string", "x-example": "20260910"}, {"description": "Week number (football leagues)", "in": "query", "name": "week", "type": "integer", "x-example": 1}, {"description": "Season type", "enum": [1, 2, 3, 4], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}], "path": "/espn/scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "dates", "type": "string"}, {"in": "query", "name": "week", "type": "integer"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "seasontype", "type": "integer"}], "security": ["ApiKeyAuth"]}, "espn-standings": {"bodyParam": null, "bodyRequired": false, "id": "espn-standings", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Four-digit season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2024}, {"description": "Season type", "enum": [1, 2, 3], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}], "path": "/espn/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["1", "2", "3"], "in": "query", "name": "seasontype", "type": "integer"}], "security": ["ApiKeyAuth"]}, "espn-team": {"bodyParam": null, "bodyRequired": false, "id": "espn-team", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}], "path": "/espn/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-team-roster": {"bodyParam": null, "bodyRequired": false, "id": "espn-team-roster", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}], "path": "/espn/team-roster", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-team-schedule": {"bodyParam": null, "bodyRequired": false, "id": "espn-team-schedule", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}, {"description": "Four-digit ESPN season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Season type", "enum": [1, 2, 3, 4], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}, {"description": "Soccer only: return upcoming fixtures instead of played results", "in": "query", "name": "fixture", "type": "boolean", "x-example": true}], "path": "/espn/team-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "seasontype", "type": "integer"}, {"in": "query", "name": "fixture", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "espn-team-stats": {"bodyParam": null, "bodyRequired": false, "id": "espn-team-stats", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}, {"description": "Four-digit ESPN season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Season type", "enum": [1, 2, 3, 4], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}], "path": "/espn/team-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "seasontype", "type": "integer"}], "security": ["ApiKeyAuth"]}, "espn-teams": {"bodyParam": null, "bodyRequired": false, "id": "espn-teams", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "basketball"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}], "path": "/espn/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-transactions": {"bodyParam": null, "bodyRequired": false, "id": "espn-transactions", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation to filter to one team", "in": "query", "name": "team", "type": "string", "x-example": "KC"}, {"description": "Four-digit ESPN season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Transactions per page (1-100, default 25)", "in": "query", "name": "limit", "type": "integer", "x-example": 25}], "path": "/espn/transactions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-espn-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function athlete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-athlete", $params, $responseType);
    }
    public function athlete_gamelog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-athlete-gamelog", $params, $responseType);
    }
    public function athlete_splits(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-athlete-splits", $params, $responseType);
    }
    public function game_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-game-summary", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-news", $params, $responseType);
    }
    public function rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-rankings", $params, $responseType);
    }
    public function scoreboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-scoreboard", $params, $responseType);
    }
    public function standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-standings", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-team", $params, $responseType);
    }
    public function team_roster(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-team-roster", $params, $responseType);
    }
    public function team_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-team-schedule", $params, $responseType);
    }
    public function team_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-team-stats", $params, $responseType);
    }
    public function teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-teams", $params, $responseType);
    }
    public function transactions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("espn-transactions", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
