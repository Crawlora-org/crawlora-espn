package net.crawlora.espn;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the ESPN endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 14;
    public static final List<String> OPERATION_IDS = List.of(
            "espn-athlete",
            "espn-athlete-gamelog",
            "espn-athlete-splits",
            "espn-game-summary",
            "espn-news",
            "espn-rankings",
            "espn-scoreboard",
            "espn-standings",
            "espn-team",
            "espn-team-roster",
            "espn-team-schedule",
            "espn-team-stats",
            "espn-teams",
            "espn-transactions"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("espn-athlete", new Operation("espn-athlete", "GET", "/espn/athlete", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("athlete", new Param("athlete", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("espn-athlete-gamelog", new Operation("espn-athlete-gamelog", "GET", "/espn/athlete-gamelog", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("athlete", new Param("athlete", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("batting", "pitching"), "csv"))), List.of("application/json")));
        operations.put("espn-athlete-splits", new Operation("espn-athlete-splits", "GET", "/espn/athlete-splits", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"), "csv")), Map.entry("athlete", new Param("athlete", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("batting", "pitching", "per_game", "total", "per_48"), "csv"))), List.of("application/json")));
        operations.put("espn-game-summary", new Operation("espn-game-summary", "GET", "/espn/game-summary", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("event", new Param("event", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("espn-news", new Operation("espn-news", "GET", "/espn/news", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv"))), List.of("application/json")));
        operations.put("espn-rankings", new Operation("espn-rankings", "GET", "/espn/rankings", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("college-football", "mens-college-basketball", "womens-college-basketball"), "csv"))), List.of("application/json")));
        operations.put("espn-scoreboard", new Operation("espn-scoreboard", "GET", "/espn/scoreboard", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("dates", new Param("dates", "query", false, "string", List.of(), "csv")), Map.entry("week", new Param("week", "query", false, "integer", List.of(), "csv")), Map.entry("seasontype", new Param("seasontype", "query", false, "integer", List.of("1", "2", "3", "4"), "csv"))), List.of("application/json")));
        operations.put("espn-standings", new Operation("espn-standings", "GET", "/espn/standings", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("seasontype", new Param("seasontype", "query", false, "integer", List.of("1", "2", "3"), "csv"))), List.of("application/json")));
        operations.put("espn-team", new Operation("espn-team", "GET", "/espn/team", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("espn-team-roster", new Operation("espn-team-roster", "GET", "/espn/team-roster", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("espn-team-schedule", new Operation("espn-team-schedule", "GET", "/espn/team-schedule", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("seasontype", new Param("seasontype", "query", false, "integer", List.of("1", "2", "3", "4"), "csv")), Map.entry("fixture", new Param("fixture", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("espn-team-stats", new Operation("espn-team-stats", "GET", "/espn/team-stats", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("seasontype", new Param("seasontype", "query", false, "integer", List.of("1", "2", "3", "4"), "csv"))), List.of("application/json")));
        operations.put("espn-teams", new Operation("espn-teams", "GET", "/espn/teams", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv"))), List.of("application/json")));
        operations.put("espn-transactions", new Operation("espn-transactions", "GET", "/espn/transactions", Map.ofEntries(Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "basketball", "baseball", "hockey", "soccer"), "csv")), Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"), "csv")), Map.entry("team", new Param("team", "query", false, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown ESPN operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object athlete(Map<String, ?> params) { return request("espn-athlete", params); }
    public Object athleteGamelog(Map<String, ?> params) { return request("espn-athlete-gamelog", params); }
    public Object athleteSplits(Map<String, ?> params) { return request("espn-athlete-splits", params); }
    public Object gameSummary(Map<String, ?> params) { return request("espn-game-summary", params); }
    public Object news(Map<String, ?> params) { return request("espn-news", params); }
    public Object rankings(Map<String, ?> params) { return request("espn-rankings", params); }
    public Object scoreboard(Map<String, ?> params) { return request("espn-scoreboard", params); }
    public Object standings(Map<String, ?> params) { return request("espn-standings", params); }
    public Object team(Map<String, ?> params) { return request("espn-team", params); }
    public Object teamRoster(Map<String, ?> params) { return request("espn-team-roster", params); }
    public Object teamSchedule(Map<String, ?> params) { return request("espn-team-schedule", params); }
    public Object teamStats(Map<String, ?> params) { return request("espn-team-stats", params); }
    public Object teams(Map<String, ?> params) { return request("espn-teams", params); }
    public Object transactions(Map<String, ?> params) { return request("espn-transactions", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
