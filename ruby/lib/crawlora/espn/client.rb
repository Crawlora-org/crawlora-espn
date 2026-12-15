require "json"
require "net/http"
require "uri"

module Crawlora
  module Espn
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"espn-athlete": {"bodyParam": null, "bodyRequired": false, "id": "espn-athlete", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric ESPN athlete (player) id", "in": "query", "name": "athlete", "required": true, "type": "string", "x-example": "3139477"}], "path": "/espn/athlete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "athlete", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-athlete-gamelog": {"bodyParam": null, "bodyRequired": false, "id": "espn-athlete-gamelog", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric ESPN athlete (player) id", "in": "query", "name": "athlete", "required": true, "type": "string", "x-example": "3139477"}, {"description": "Four-digit ESPN season year from available_seasons; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Stat view (baseball only)", "enum": ["batting", "pitching"], "in": "query", "name": "category", "type": "string"}], "path": "/espn/athlete-gamelog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "athlete", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["batting", "pitching"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-athlete-splits": {"bodyParam": null, "bodyRequired": false, "id": "espn-athlete-splits", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric ESPN athlete (player) id", "in": "query", "name": "athlete", "required": true, "type": "string", "x-example": "3139477"}, {"description": "Four-digit ESPN season year from available_seasons; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Stat view: batting or pitching (baseball); per_game, total or per_48 (basketball)", "enum": ["batting", "pitching", "per_game", "total", "per_48"], "in": "query", "name": "category", "type": "string"}], "path": "/espn/athlete-splits", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "athlete", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["batting", "pitching", "per_game", "total", "per_48"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-game-summary": {"bodyParam": null, "bodyRequired": false, "id": "espn-game-summary", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "baseball"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "mlb"}, {"description": "Numeric ESPN event (game) id", "in": "query", "name": "event", "required": true, "type": "string", "x-example": "401816033"}], "path": "/espn/game-summary", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "event", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-news": {"bodyParam": null, "bodyRequired": false, "id": "espn-news", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "basketball"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}], "path": "/espn/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-rankings": {"bodyParam": null, "bodyRequired": false, "id": "espn-rankings", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "College league key", "enum": ["college-football", "mens-college-basketball", "womens-college-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "college-football"}], "path": "/espn/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["college-football", "mens-college-basketball", "womens-college-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "espn-scoreboard", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Date or range as YYYYMMDD, YYYYMMDD-YYYYMMDD, or YYYY; defaults to the current scoreboard", "in": "query", "name": "dates", "type": "string", "x-example": "20260910"}, {"description": "Week number (football leagues)", "in": "query", "name": "week", "type": "integer", "x-example": 1}, {"description": "Season type", "enum": [1, 2, 3, 4], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}], "path": "/espn/scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "dates", "type": "string"}, {"in": "query", "name": "week", "type": "integer"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "seasontype", "type": "integer"}], "security": ["ApiKeyAuth"]}, "espn-standings": {"bodyParam": null, "bodyRequired": false, "id": "espn-standings", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Four-digit season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2024}, {"description": "Season type", "enum": [1, 2, 3], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}], "path": "/espn/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["1", "2", "3"], "in": "query", "name": "seasontype", "type": "integer"}], "security": ["ApiKeyAuth"]}, "espn-team": {"bodyParam": null, "bodyRequired": false, "id": "espn-team", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}], "path": "/espn/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-team-roster": {"bodyParam": null, "bodyRequired": false, "id": "espn-team-roster", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}], "path": "/espn/team-roster", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-team-schedule": {"bodyParam": null, "bodyRequired": false, "id": "espn-team-schedule", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}, {"description": "Four-digit ESPN season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Season type", "enum": [1, 2, 3, 4], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}, {"description": "Soccer only: return upcoming fixtures instead of played results", "in": "query", "name": "fixture", "type": "boolean", "x-example": true}], "path": "/espn/team-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "seasontype", "type": "integer"}, {"in": "query", "name": "fixture", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "espn-team-stats": {"bodyParam": null, "bodyRequired": false, "id": "espn-team-stats", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "KC"}, {"description": "Four-digit ESPN season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "Season type", "enum": [1, 2, 3, 4], "in": "query", "name": "seasontype", "type": "integer", "x-example": 2}], "path": "/espn/team-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "seasontype", "type": "integer"}], "security": ["ApiKeyAuth"]}, "espn-teams": {"bodyParam": null, "bodyRequired": false, "id": "espn-teams", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "basketball"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}], "path": "/espn/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "espn-transactions": {"bodyParam": null, "bodyRequired": false, "id": "espn-transactions", "method": "GET", "params": [{"description": "Sport key", "enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "League key (must be valid for the sport)", "enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Team id (numeric) or abbreviation to filter to one team", "in": "query", "name": "team", "type": "string", "x-example": "KC"}, {"description": "Four-digit ESPN season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Transactions per page (1-100, default 25)", "in": "query", "name": "limit", "type": "integer", "x-example": 25}], "path": "/espn/transactions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["football", "basketball", "baseball", "hockey", "soccer"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"enum": ["nfl", "college-football", "nba", "wnba", "mens-college-basketball", "womens-college-basketball", "mlb", "nhl", "eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "usa.1", "uefa.champions"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["espn-athlete", "espn-athlete-gamelog", "espn-athlete-splits", "espn-game-summary", "espn-news", "espn-rankings", "espn-scoreboard", "espn-standings", "espn-team", "espn-team-roster", "espn-team-schedule", "espn-team-stats", "espn-teams", "espn-transactions"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-espn-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('athlete') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-athlete', params, response_type: response_type)
      end
      define_method('athlete_gamelog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-athlete-gamelog', params, response_type: response_type)
      end
      define_method('athlete_splits') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-athlete-splits', params, response_type: response_type)
      end
      define_method('game_summary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-game-summary', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-news', params, response_type: response_type)
      end
      define_method('rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-rankings', params, response_type: response_type)
      end
      define_method('scoreboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-scoreboard', params, response_type: response_type)
      end
      define_method('standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-standings', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-team', params, response_type: response_type)
      end
      define_method('team_roster') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-team-roster', params, response_type: response_type)
      end
      define_method('team_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-team-schedule', params, response_type: response_type)
      end
      define_method('team_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-team-stats', params, response_type: response_type)
      end
      define_method('teams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-teams', params, response_type: response_type)
      end
      define_method('transactions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('espn-transactions', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
