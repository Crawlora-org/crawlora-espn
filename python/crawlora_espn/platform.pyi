from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelEspnTransactionsResponseDoc = TypedDict('ModelEspnTransactionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnTransactionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnTransactionsResponse = TypedDict('ModelEspnTransactionsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'page': NotRequired[int],
    'page_count': NotRequired[int],
    'page_size': NotRequired[int],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
    'total': NotRequired[int],
    'transactions': NotRequired[list[ModelEspnTransaction]],
}, total=False)

ModelEspnTransaction = TypedDict('ModelEspnTransaction', {
    'date': NotRequired[str],
    'description': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
}, total=False)

ModelEspnTeamRef = TypedDict('ModelEspnTeamRef', {
    'abbreviation': NotRequired[str],
    'alternate_color': NotRequired[str],
    'color': NotRequired[str],
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'short_display_name': NotRequired[str],
    'uid': NotRequired[str],
}, total=False)

ModelEspnTeamsResponseDoc = TypedDict('ModelEspnTeamsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnTeamsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnTeamsResponse = TypedDict('ModelEspnTeamsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'teams': NotRequired[list[ModelEspnTeamRef]],
}, total=False)

ModelEspnTeamStatsResponseDoc = TypedDict('ModelEspnTeamStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnTeamStatsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnTeamStatsResponse = TypedDict('ModelEspnTeamStatsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'opponent': NotRequired[list[ModelEspnTeamStatCategory]],
    'season': NotRequired[ModelEspnSeason],
    'source_url': NotRequired[str],
    'splits': NotRequired[list[ModelEspnTeamStatSplit]],
    'sport': NotRequired[str],
    'team': NotRequired[ModelEspnTeamDetail],
    'totals': NotRequired[ModelEspnTeamStatSplit],
}, total=False)

ModelEspnTeamStatSplit = TypedDict('ModelEspnTeamStatSplit', {
    'abbreviation': NotRequired[str],
    'categories': NotRequired[list[ModelEspnTeamStatCategory]],
    'name': NotRequired[str],
}, total=False)

ModelEspnTeamStatCategory = TypedDict('ModelEspnTeamStatCategory', {
    'display_name': NotRequired[str],
    'name': NotRequired[str],
    'stats': NotRequired[list[ModelEspnTeamStat]],
}, total=False)

ModelEspnTeamStat = TypedDict('ModelEspnTeamStat', {
    'abbreviation': NotRequired[str],
    'description': NotRequired[str],
    'display_name': NotRequired[str],
    'display_value': NotRequired[str],
    'name': NotRequired[str],
    'per_game_display_value': NotRequired[str],
    'per_game_value': NotRequired[float],
    'rank': NotRequired[int],
    'rank_display_value': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelEspnTeamDetail = TypedDict('ModelEspnTeamDetail', {
    'abbreviation': NotRequired[str],
    'alternate_color': NotRequired[str],
    'color': NotRequired[str],
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'record': NotRequired[str],
    'short_display_name': NotRequired[str],
    'standing_summary': NotRequired[str],
    'uid': NotRequired[str],
}, total=False)

ModelEspnSeason = TypedDict('ModelEspnSeason', {
    'name': NotRequired[str],
    'type': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelEspnTeamScheduleResponseDoc = TypedDict('ModelEspnTeamScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnTeamScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnTeamScheduleResponse = TypedDict('ModelEspnTeamScheduleResponse', {
    'bye_week': NotRequired[int],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelEspnScheduleGame]],
    'league': NotRequired[str],
    'season': NotRequired[ModelEspnSeason],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'team': NotRequired[ModelEspnTeamDetail],
}, total=False)

ModelEspnScheduleGame = TypedDict('ModelEspnScheduleGame', {
    'broadcasts': NotRequired[list[str]],
    'competitors': NotRequired[list[ModelEspnScheduleCompetitor]],
    'date': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'neutral_site': NotRequired[bool],
    'season_type': NotRequired[int],
    'short_name': NotRequired[str],
    'status': NotRequired[ModelEspnGameStatus],
    'venue': NotRequired[str],
    'week': NotRequired[str],
}, total=False)

ModelEspnGameStatus = TypedDict('ModelEspnGameStatus', {
    'clock': NotRequired[str],
    'completed': NotRequired[bool],
    'detail': NotRequired[str],
    'period': NotRequired[int],
    'short_detail': NotRequired[str],
    'state': NotRequired[str],
}, total=False)

ModelEspnScheduleCompetitor = TypedDict('ModelEspnScheduleCompetitor', {
    'home_away': NotRequired[str],
    'record': NotRequired[str],
    'score': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
    'winner': NotRequired[bool],
}, total=False)

ModelEspnRosterResponseDoc = TypedDict('ModelEspnRosterResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnRosterResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnRosterResponse = TypedDict('ModelEspnRosterResponse', {
    'athletes': NotRequired[list[ModelEspnRosterAthlete]],
    'coach': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
}, total=False)

ModelEspnRosterAthlete = TypedDict('ModelEspnRosterAthlete', {
    'age': NotRequired[int],
    'display_height': NotRequired[str],
    'display_weight': NotRequired[str],
    'experience_years': NotRequired[int],
    'full_name': NotRequired[str],
    'id': NotRequired[str],
    'jersey': NotRequired[str],
    'position': NotRequired[str],
}, total=False)

ModelEspnTeamResponseDoc = TypedDict('ModelEspnTeamResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnTeamResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnTeamResponse = TypedDict('ModelEspnTeamResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'team': NotRequired[ModelEspnTeamDetail],
}, total=False)

ModelEspnStandingsResponseDoc = TypedDict('ModelEspnStandingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnStandingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnStandingsResponse = TypedDict('ModelEspnStandingsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelEspnStandingsGroup]],
    'league': NotRequired[str],
    'league_name': NotRequired[str],
    'season': NotRequired[ModelEspnSeason],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnStandingsGroup = TypedDict('ModelEspnStandingsGroup', {
    'abbreviation': NotRequired[str],
    'entries': NotRequired[list[ModelEspnStandingsEntry]],
    'name': NotRequired[str],
}, total=False)

ModelEspnStandingsEntry = TypedDict('ModelEspnStandingsEntry', {
    'note': NotRequired[str],
    'stats': NotRequired[dict[str, str]],
    'team': NotRequired[ModelEspnTeamRef],
}, total=False)

ModelEspnScoreboardResponseDoc = TypedDict('ModelEspnScoreboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnScoreboardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnScoreboardResponse = TypedDict('ModelEspnScoreboardResponse', {
    'count': NotRequired[int],
    'day': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelEspnGame]],
    'league': NotRequired[str],
    'league_name': NotRequired[str],
    'season': NotRequired[ModelEspnSeason],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnGame = TypedDict('ModelEspnGame', {
    'competitors': NotRequired[list[ModelEspnCompetitor]],
    'date': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'odds': NotRequired[list[ModelEspnGameOdds]],
    'short_name': NotRequired[str],
    'status': NotRequired[ModelEspnGameStatus],
    'venue': NotRequired[str],
}, total=False)

ModelEspnGameOdds = TypedDict('ModelEspnGameOdds', {
    'details': NotRequired[str],
    'over_under': NotRequired[float],
    'provider': NotRequired[str],
    'spread': NotRequired[float],
}, total=False)

ModelEspnCompetitor = TypedDict('ModelEspnCompetitor', {
    'home_away': NotRequired[str],
    'record': NotRequired[str],
    'score': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
    'winner': NotRequired[bool],
}, total=False)

ModelEspnRankingsResponseDoc = TypedDict('ModelEspnRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnRankingsResponse = TypedDict('ModelEspnRankingsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'polls': NotRequired[list[ModelEspnRankingPoll]],
    'season': NotRequired[ModelEspnSeason],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnRankingPoll = TypedDict('ModelEspnRankingPoll', {
    'name': NotRequired[str],
    'ranks': NotRequired[list[ModelEspnRankEntry]],
    'short_name': NotRequired[str],
}, total=False)

ModelEspnRankEntry = TypedDict('ModelEspnRankEntry', {
    'current': NotRequired[int],
    'points': NotRequired[float],
    'previous': NotRequired[int],
    'record': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
    'trend': NotRequired[str],
}, total=False)

ModelEspnNewsResponseDoc = TypedDict('ModelEspnNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnNewsResponse = TypedDict('ModelEspnNewsResponse', {
    'articles': NotRequired[list[ModelEspnNewsArticle]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnNewsArticle = TypedDict('ModelEspnNewsArticle', {
    'byline': NotRequired[str],
    'description': NotRequired[str],
    'headline': NotRequired[str],
    'link': NotRequired[str],
    'published': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelEspnGameSummaryResponseDoc = TypedDict('ModelEspnGameSummaryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnGameSummaryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnGameSummaryResponse = TypedDict('ModelEspnGameSummaryResponse', {
    'boxscore_teams': NotRequired[list[ModelEspnBoxscoreTeam]],
    'event': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'game': NotRequired[ModelEspnGame],
    'league': NotRequired[str],
    'odds': NotRequired[list[ModelEspnGameOdds]],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnBoxscoreTeam = TypedDict('ModelEspnBoxscoreTeam', {
    'home_away': NotRequired[str],
    'stats': NotRequired[dict[str, str]],
    'team': NotRequired[ModelEspnTeamRef],
}, total=False)

ModelEspnAthleteSplitsResponseDoc = TypedDict('ModelEspnAthleteSplitsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnAthleteSplitsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnAthleteSplitsResponse = TypedDict('ModelEspnAthleteSplitsResponse', {
    'athlete': NotRequired[str],
    'available_categories': NotRequired[list[str]],
    'available_seasons': NotRequired[list[str]],
    'category': NotRequired[str],
    'column_groups': NotRequired[list[ModelEspnStatColumnGroup]],
    'columns': NotRequired[list[ModelEspnStatColumn]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelEspnAthleteSplitGroup]],
    'league': NotRequired[str],
    'season': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelEspnAthleteSplitGroup = TypedDict('ModelEspnAthleteSplitGroup', {
    'display_name': NotRequired[str],
    'name': NotRequired[str],
    'splits': NotRequired[list[ModelEspnAthleteSplitRow]],
}, total=False)

ModelEspnAthleteSplitRow = TypedDict('ModelEspnAthleteSplitRow', {
    'abbreviation': NotRequired[str],
    'display_name': NotRequired[str],
    'stats': NotRequired[dict[str, str]],
}, total=False)

ModelEspnStatColumn = TypedDict('ModelEspnStatColumn', {
    'description': NotRequired[str],
    'display_name': NotRequired[str],
    'label': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelEspnStatColumnGroup = TypedDict('ModelEspnStatColumnGroup', {
    'count': NotRequired[int],
    'display_name': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelEspnAthleteGamelogResponseDoc = TypedDict('ModelEspnAthleteGamelogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnAthleteGamelogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnAthleteGamelogResponse = TypedDict('ModelEspnAthleteGamelogResponse', {
    'athlete': NotRequired[str],
    'available_categories': NotRequired[list[str]],
    'available_seasons': NotRequired[list[str]],
    'category': NotRequired[str],
    'column_groups': NotRequired[list[ModelEspnStatColumnGroup]],
    'columns': NotRequired[list[ModelEspnStatColumn]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'season': NotRequired[str],
    'season_types': NotRequired[list[ModelEspnGamelogSeasonType]],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnGamelogSeasonType = TypedDict('ModelEspnGamelogSeasonType', {
    'display_name': NotRequired[str],
    'groups': NotRequired[list[ModelEspnGamelogGroup]],
    'summary': NotRequired[list[ModelEspnGamelogSummaryLine]],
}, total=False)

ModelEspnGamelogSummaryLine = TypedDict('ModelEspnGamelogSummaryLine', {
    'display_name': NotRequired[str],
    'stats': NotRequired[dict[str, str]],
    'type': NotRequired[str],
}, total=False)

ModelEspnGamelogGroup = TypedDict('ModelEspnGamelogGroup', {
    'display_name': NotRequired[str],
    'games': NotRequired[list[ModelEspnGamelogGame]],
    'totals': NotRequired[dict[str, str]],
}, total=False)

ModelEspnGamelogGame = TypedDict('ModelEspnGamelogGame', {
    'at_vs': NotRequired[str],
    'away_team_id': NotRequired[str],
    'away_team_score': NotRequired[str],
    'event_id': NotRequired[str],
    'game_date': NotRequired[str],
    'home_team_id': NotRequired[str],
    'home_team_score': NotRequired[str],
    'league': NotRequired[str],
    'note': NotRequired[str],
    'opponent': NotRequired[ModelEspnGamelogTeam],
    'result': NotRequired[str],
    'score': NotRequired[str],
    'stats': NotRequired[dict[str, str]],
    'team': NotRequired[ModelEspnGamelogTeam],
    'week': NotRequired[int],
}, total=False)

ModelEspnGamelogTeam = TypedDict('ModelEspnGamelogTeam', {
    'abbreviation': NotRequired[str],
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'logo': NotRequired[str],
}, total=False)

ModelEspnAthleteResponseDoc = TypedDict('ModelEspnAthleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEspnAthleteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEspnAthleteResponse = TypedDict('ModelEspnAthleteResponse', {
    'athlete': NotRequired[ModelEspnAthlete],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'sport': NotRequired[str],
}, total=False)

ModelEspnAthlete = TypedDict('ModelEspnAthlete', {
    'age': NotRequired[int],
    'display_height': NotRequired[str],
    'display_name': NotRequired[str],
    'display_weight': NotRequired[str],
    'full_name': NotRequired[str],
    'headshot': NotRequired[str],
    'id': NotRequired[str],
    'jersey': NotRequired[str],
    'position': NotRequired[str],
    'team': NotRequired[ModelEspnTeamRef],
}, total=False)

EspnAthleteResponse = ModelEspnAthleteResponseDoc
EspnAthleteParams = TypedDict('EspnAthleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
}, total=False)

EspnAthleteGamelogResponse = ModelEspnAthleteGamelogResponseDoc
EspnAthleteGamelogParams = TypedDict('EspnAthleteGamelogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching']],
}, total=False)

EspnAthleteSplitsResponse = ModelEspnAthleteSplitsResponseDoc
EspnAthleteSplitsParams = TypedDict('EspnAthleteSplitsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching', 'per_game', 'total', 'per_48']],
}, total=False)

EspnGameSummaryResponse = ModelEspnGameSummaryResponseDoc
EspnGameSummaryParams = TypedDict('EspnGameSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'event': Required[str],
}, total=False)

EspnNewsResponse = ModelEspnNewsResponseDoc
EspnNewsParams = TypedDict('EspnNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnRankingsResponse = ModelEspnRankingsResponseDoc
EspnRankingsParams = TypedDict('EspnRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball']],
    'league': Required[Literal['college-football', 'mens-college-basketball', 'womens-college-basketball']],
}, total=False)

EspnScoreboardResponse = ModelEspnScoreboardResponseDoc
EspnScoreboardParams = TypedDict('EspnScoreboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'dates': NotRequired[str],
    'week': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnStandingsResponse = ModelEspnStandingsResponseDoc
EspnStandingsParams = TypedDict('EspnStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3]],
}, total=False)

EspnTeamResponse = ModelEspnTeamResponseDoc
EspnTeamParams = TypedDict('EspnTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamRosterResponse = ModelEspnRosterResponseDoc
EspnTeamRosterParams = TypedDict('EspnTeamRosterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamScheduleResponse = ModelEspnTeamScheduleResponseDoc
EspnTeamScheduleParams = TypedDict('EspnTeamScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
    'fixture': NotRequired[bool],
}, total=False)

EspnTeamStatsResponse = ModelEspnTeamStatsResponseDoc
EspnTeamStatsParams = TypedDict('EspnTeamStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnTeamsResponse = ModelEspnTeamsResponseDoc
EspnTeamsParams = TypedDict('EspnTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnTransactionsResponse = ModelEspnTransactionsResponseDoc
EspnTransactionsParams = TypedDict('EspnTransactionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': NotRequired[str],
    'season': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

class EspnGroup:
    @overload
    def athlete(self, **params: Unpack[EspnAthleteStreamParams]) -> BinaryIO: ...
    @overload
    def athlete(self, **params: Unpack[EspnAthleteTextResponseParams]) -> str: ...
    @overload
    def athlete(self, **params: Unpack[EspnAthleteDefaultParams]) -> EspnAthleteResponse: ...
    @overload
    def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogStreamParams]) -> BinaryIO: ...
    @overload
    def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogTextResponseParams]) -> str: ...
    @overload
    def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogDefaultParams]) -> EspnAthleteGamelogResponse: ...
    @overload
    def athlete_splits(self, **params: Unpack[EspnAthleteSplitsStreamParams]) -> BinaryIO: ...
    @overload
    def athlete_splits(self, **params: Unpack[EspnAthleteSplitsTextResponseParams]) -> str: ...
    @overload
    def athlete_splits(self, **params: Unpack[EspnAthleteSplitsDefaultParams]) -> EspnAthleteSplitsResponse: ...
    @overload
    def game_summary(self, **params: Unpack[EspnGameSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def game_summary(self, **params: Unpack[EspnGameSummaryTextResponseParams]) -> str: ...
    @overload
    def game_summary(self, **params: Unpack[EspnGameSummaryDefaultParams]) -> EspnGameSummaryResponse: ...
    @overload
    def news(self, **params: Unpack[EspnNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[EspnNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[EspnNewsDefaultParams]) -> EspnNewsResponse: ...
    @overload
    def rankings(self, **params: Unpack[EspnRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[EspnRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[EspnRankingsDefaultParams]) -> EspnRankingsResponse: ...
    @overload
    def scoreboard(self, **params: Unpack[EspnScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def scoreboard(self, **params: Unpack[EspnScoreboardTextResponseParams]) -> str: ...
    @overload
    def scoreboard(self, **params: Unpack[EspnScoreboardDefaultParams]) -> EspnScoreboardResponse: ...
    @overload
    def standings(self, **params: Unpack[EspnStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[EspnStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[EspnStandingsDefaultParams]) -> EspnStandingsResponse: ...
    @overload
    def team(self, **params: Unpack[EspnTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[EspnTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[EspnTeamDefaultParams]) -> EspnTeamResponse: ...
    @overload
    def team_roster(self, **params: Unpack[EspnTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    def team_roster(self, **params: Unpack[EspnTeamRosterTextResponseParams]) -> str: ...
    @overload
    def team_roster(self, **params: Unpack[EspnTeamRosterDefaultParams]) -> EspnTeamRosterResponse: ...
    @overload
    def team_schedule(self, **params: Unpack[EspnTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def team_schedule(self, **params: Unpack[EspnTeamScheduleTextResponseParams]) -> str: ...
    @overload
    def team_schedule(self, **params: Unpack[EspnTeamScheduleDefaultParams]) -> EspnTeamScheduleResponse: ...
    @overload
    def team_stats(self, **params: Unpack[EspnTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    def team_stats(self, **params: Unpack[EspnTeamStatsTextResponseParams]) -> str: ...
    @overload
    def team_stats(self, **params: Unpack[EspnTeamStatsDefaultParams]) -> EspnTeamStatsResponse: ...
    @overload
    def teams(self, **params: Unpack[EspnTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[EspnTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[EspnTeamsDefaultParams]) -> EspnTeamsResponse: ...
    @overload
    def transactions(self, **params: Unpack[EspnTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions(self, **params: Unpack[EspnTransactionsTextResponseParams]) -> str: ...
    @overload
    def transactions(self, **params: Unpack[EspnTransactionsDefaultParams]) -> EspnTransactionsResponse: ...

OperationId = Literal[
    'espn-athlete',
    'espn-athlete-gamelog',
    'espn-athlete-splits',
    'espn-game-summary',
    'espn-news',
    'espn-rankings',
    'espn-scoreboard',
    'espn-standings',
    'espn-team',
    'espn-team-roster',
    'espn-team-schedule',
    'espn-team-stats',
    'espn-teams',
    'espn-transactions',
]

class CrawloraClient:
    espn: EspnGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-athlete'],
        params: EspnAthleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnAthleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-athlete-gamelog'],
        params: EspnAthleteGamelogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnAthleteGamelogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-athlete-splits'],
        params: EspnAthleteSplitsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnAthleteSplitsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-game-summary'],
        params: EspnGameSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnGameSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-news'],
        params: EspnNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-rankings'],
        params: EspnRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-scoreboard'],
        params: EspnScoreboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnScoreboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-standings'],
        params: EspnStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-team'],
        params: EspnTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-team-roster'],
        params: EspnTeamRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamRosterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-team-schedule'],
        params: EspnTeamScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-team-stats'],
        params: EspnTeamStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-teams'],
        params: EspnTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['espn-transactions'],
        params: EspnTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTransactionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-athlete'],
        params: EspnAthleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnAthleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-athlete-gamelog'],
        params: EspnAthleteGamelogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnAthleteGamelogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-athlete-splits'],
        params: EspnAthleteSplitsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnAthleteSplitsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-game-summary'],
        params: EspnGameSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnGameSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-news'],
        params: EspnNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-rankings'],
        params: EspnRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-scoreboard'],
        params: EspnScoreboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnScoreboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-standings'],
        params: EspnStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-team'],
        params: EspnTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-team-roster'],
        params: EspnTeamRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamRosterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-team-schedule'],
        params: EspnTeamScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-team-stats'],
        params: EspnTeamStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-teams'],
        params: EspnTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['espn-transactions'],
        params: EspnTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EspnTransactionsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ESPNClient(CrawloraClient):
    def __enter__(self) -> ESPNClient: ...
    @overload
    def athlete(self, **params: Unpack[EspnAthleteStreamParams]) -> BinaryIO: ...
    @overload
    def athlete(self, **params: Unpack[EspnAthleteTextResponseParams]) -> str: ...
    @overload
    def athlete(self, **params: Unpack[EspnAthleteDefaultParams]) -> EspnAthleteResponse: ...
    @overload
    def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogStreamParams]) -> BinaryIO: ...
    @overload
    def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogTextResponseParams]) -> str: ...
    @overload
    def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogDefaultParams]) -> EspnAthleteGamelogResponse: ...
    @overload
    def athlete_splits(self, **params: Unpack[EspnAthleteSplitsStreamParams]) -> BinaryIO: ...
    @overload
    def athlete_splits(self, **params: Unpack[EspnAthleteSplitsTextResponseParams]) -> str: ...
    @overload
    def athlete_splits(self, **params: Unpack[EspnAthleteSplitsDefaultParams]) -> EspnAthleteSplitsResponse: ...
    @overload
    def game_summary(self, **params: Unpack[EspnGameSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def game_summary(self, **params: Unpack[EspnGameSummaryTextResponseParams]) -> str: ...
    @overload
    def game_summary(self, **params: Unpack[EspnGameSummaryDefaultParams]) -> EspnGameSummaryResponse: ...
    @overload
    def news(self, **params: Unpack[EspnNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[EspnNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[EspnNewsDefaultParams]) -> EspnNewsResponse: ...
    @overload
    def rankings(self, **params: Unpack[EspnRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[EspnRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[EspnRankingsDefaultParams]) -> EspnRankingsResponse: ...
    @overload
    def scoreboard(self, **params: Unpack[EspnScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def scoreboard(self, **params: Unpack[EspnScoreboardTextResponseParams]) -> str: ...
    @overload
    def scoreboard(self, **params: Unpack[EspnScoreboardDefaultParams]) -> EspnScoreboardResponse: ...
    @overload
    def standings(self, **params: Unpack[EspnStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[EspnStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[EspnStandingsDefaultParams]) -> EspnStandingsResponse: ...
    @overload
    def team(self, **params: Unpack[EspnTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[EspnTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[EspnTeamDefaultParams]) -> EspnTeamResponse: ...
    @overload
    def team_roster(self, **params: Unpack[EspnTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    def team_roster(self, **params: Unpack[EspnTeamRosterTextResponseParams]) -> str: ...
    @overload
    def team_roster(self, **params: Unpack[EspnTeamRosterDefaultParams]) -> EspnTeamRosterResponse: ...
    @overload
    def team_schedule(self, **params: Unpack[EspnTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def team_schedule(self, **params: Unpack[EspnTeamScheduleTextResponseParams]) -> str: ...
    @overload
    def team_schedule(self, **params: Unpack[EspnTeamScheduleDefaultParams]) -> EspnTeamScheduleResponse: ...
    @overload
    def team_stats(self, **params: Unpack[EspnTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    def team_stats(self, **params: Unpack[EspnTeamStatsTextResponseParams]) -> str: ...
    @overload
    def team_stats(self, **params: Unpack[EspnTeamStatsDefaultParams]) -> EspnTeamStatsResponse: ...
    @overload
    def teams(self, **params: Unpack[EspnTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[EspnTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[EspnTeamsDefaultParams]) -> EspnTeamsResponse: ...
    @overload
    def transactions(self, **params: Unpack[EspnTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def transactions(self, **params: Unpack[EspnTransactionsTextResponseParams]) -> str: ...
    @overload
    def transactions(self, **params: Unpack[EspnTransactionsDefaultParams]) -> EspnTransactionsResponse: ...

class AsyncESPNClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncESPNClient: ...
    espn: _AsyncEspnGroup
    @overload
    async def athlete(self, **params: Unpack[EspnAthleteStreamParams]) -> BinaryIO: ...
    @overload
    async def athlete(self, **params: Unpack[EspnAthleteTextResponseParams]) -> str: ...
    @overload
    async def athlete(self, **params: Unpack[EspnAthleteDefaultParams]) -> EspnAthleteResponse: ...
    @overload
    async def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogStreamParams]) -> BinaryIO: ...
    @overload
    async def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogTextResponseParams]) -> str: ...
    @overload
    async def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogDefaultParams]) -> EspnAthleteGamelogResponse: ...
    @overload
    async def athlete_splits(self, **params: Unpack[EspnAthleteSplitsStreamParams]) -> BinaryIO: ...
    @overload
    async def athlete_splits(self, **params: Unpack[EspnAthleteSplitsTextResponseParams]) -> str: ...
    @overload
    async def athlete_splits(self, **params: Unpack[EspnAthleteSplitsDefaultParams]) -> EspnAthleteSplitsResponse: ...
    @overload
    async def game_summary(self, **params: Unpack[EspnGameSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def game_summary(self, **params: Unpack[EspnGameSummaryTextResponseParams]) -> str: ...
    @overload
    async def game_summary(self, **params: Unpack[EspnGameSummaryDefaultParams]) -> EspnGameSummaryResponse: ...
    @overload
    async def news(self, **params: Unpack[EspnNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[EspnNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[EspnNewsDefaultParams]) -> EspnNewsResponse: ...
    @overload
    async def rankings(self, **params: Unpack[EspnRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[EspnRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[EspnRankingsDefaultParams]) -> EspnRankingsResponse: ...
    @overload
    async def scoreboard(self, **params: Unpack[EspnScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def scoreboard(self, **params: Unpack[EspnScoreboardTextResponseParams]) -> str: ...
    @overload
    async def scoreboard(self, **params: Unpack[EspnScoreboardDefaultParams]) -> EspnScoreboardResponse: ...
    @overload
    async def standings(self, **params: Unpack[EspnStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[EspnStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[EspnStandingsDefaultParams]) -> EspnStandingsResponse: ...
    @overload
    async def team(self, **params: Unpack[EspnTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[EspnTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[EspnTeamDefaultParams]) -> EspnTeamResponse: ...
    @overload
    async def team_roster(self, **params: Unpack[EspnTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def team_roster(self, **params: Unpack[EspnTeamRosterTextResponseParams]) -> str: ...
    @overload
    async def team_roster(self, **params: Unpack[EspnTeamRosterDefaultParams]) -> EspnTeamRosterResponse: ...
    @overload
    async def team_schedule(self, **params: Unpack[EspnTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def team_schedule(self, **params: Unpack[EspnTeamScheduleTextResponseParams]) -> str: ...
    @overload
    async def team_schedule(self, **params: Unpack[EspnTeamScheduleDefaultParams]) -> EspnTeamScheduleResponse: ...
    @overload
    async def team_stats(self, **params: Unpack[EspnTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_stats(self, **params: Unpack[EspnTeamStatsTextResponseParams]) -> str: ...
    @overload
    async def team_stats(self, **params: Unpack[EspnTeamStatsDefaultParams]) -> EspnTeamStatsResponse: ...
    @overload
    async def teams(self, **params: Unpack[EspnTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[EspnTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[EspnTeamsDefaultParams]) -> EspnTeamsResponse: ...
    @overload
    async def transactions(self, **params: Unpack[EspnTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions(self, **params: Unpack[EspnTransactionsTextResponseParams]) -> str: ...
    @overload
    async def transactions(self, **params: Unpack[EspnTransactionsDefaultParams]) -> EspnTransactionsResponse: ...

class _AsyncEspnGroup:
    @overload
    async def athlete(self, **params: Unpack[EspnAthleteStreamParams]) -> BinaryIO: ...
    @overload
    async def athlete(self, **params: Unpack[EspnAthleteTextResponseParams]) -> str: ...
    @overload
    async def athlete(self, **params: Unpack[EspnAthleteDefaultParams]) -> EspnAthleteResponse: ...
    @overload
    async def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogStreamParams]) -> BinaryIO: ...
    @overload
    async def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogTextResponseParams]) -> str: ...
    @overload
    async def athlete_gamelog(self, **params: Unpack[EspnAthleteGamelogDefaultParams]) -> EspnAthleteGamelogResponse: ...
    @overload
    async def athlete_splits(self, **params: Unpack[EspnAthleteSplitsStreamParams]) -> BinaryIO: ...
    @overload
    async def athlete_splits(self, **params: Unpack[EspnAthleteSplitsTextResponseParams]) -> str: ...
    @overload
    async def athlete_splits(self, **params: Unpack[EspnAthleteSplitsDefaultParams]) -> EspnAthleteSplitsResponse: ...
    @overload
    async def game_summary(self, **params: Unpack[EspnGameSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def game_summary(self, **params: Unpack[EspnGameSummaryTextResponseParams]) -> str: ...
    @overload
    async def game_summary(self, **params: Unpack[EspnGameSummaryDefaultParams]) -> EspnGameSummaryResponse: ...
    @overload
    async def news(self, **params: Unpack[EspnNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[EspnNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[EspnNewsDefaultParams]) -> EspnNewsResponse: ...
    @overload
    async def rankings(self, **params: Unpack[EspnRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[EspnRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[EspnRankingsDefaultParams]) -> EspnRankingsResponse: ...
    @overload
    async def scoreboard(self, **params: Unpack[EspnScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def scoreboard(self, **params: Unpack[EspnScoreboardTextResponseParams]) -> str: ...
    @overload
    async def scoreboard(self, **params: Unpack[EspnScoreboardDefaultParams]) -> EspnScoreboardResponse: ...
    @overload
    async def standings(self, **params: Unpack[EspnStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[EspnStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[EspnStandingsDefaultParams]) -> EspnStandingsResponse: ...
    @overload
    async def team(self, **params: Unpack[EspnTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[EspnTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[EspnTeamDefaultParams]) -> EspnTeamResponse: ...
    @overload
    async def team_roster(self, **params: Unpack[EspnTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def team_roster(self, **params: Unpack[EspnTeamRosterTextResponseParams]) -> str: ...
    @overload
    async def team_roster(self, **params: Unpack[EspnTeamRosterDefaultParams]) -> EspnTeamRosterResponse: ...
    @overload
    async def team_schedule(self, **params: Unpack[EspnTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def team_schedule(self, **params: Unpack[EspnTeamScheduleTextResponseParams]) -> str: ...
    @overload
    async def team_schedule(self, **params: Unpack[EspnTeamScheduleDefaultParams]) -> EspnTeamScheduleResponse: ...
    @overload
    async def team_stats(self, **params: Unpack[EspnTeamStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_stats(self, **params: Unpack[EspnTeamStatsTextResponseParams]) -> str: ...
    @overload
    async def team_stats(self, **params: Unpack[EspnTeamStatsDefaultParams]) -> EspnTeamStatsResponse: ...
    @overload
    async def teams(self, **params: Unpack[EspnTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[EspnTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[EspnTeamsDefaultParams]) -> EspnTeamsResponse: ...
    @overload
    async def transactions(self, **params: Unpack[EspnTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def transactions(self, **params: Unpack[EspnTransactionsTextResponseParams]) -> str: ...
    @overload
    async def transactions(self, **params: Unpack[EspnTransactionsDefaultParams]) -> EspnTransactionsResponse: ...

EspnAthleteDefaultParams = TypedDict('EspnAthleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
}, total=False)

EspnAthleteTextResponseParams = TypedDict('EspnAthleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
}, total=False)

EspnAthleteStreamParams = TypedDict('EspnAthleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
}, total=False)

EspnAthleteGamelogDefaultParams = TypedDict('EspnAthleteGamelogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching']],
}, total=False)

EspnAthleteGamelogTextResponseParams = TypedDict('EspnAthleteGamelogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching']],
}, total=False)

EspnAthleteGamelogStreamParams = TypedDict('EspnAthleteGamelogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching']],
}, total=False)

EspnAthleteSplitsDefaultParams = TypedDict('EspnAthleteSplitsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching', 'per_game', 'total', 'per_48']],
}, total=False)

EspnAthleteSplitsTextResponseParams = TypedDict('EspnAthleteSplitsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching', 'per_game', 'total', 'per_48']],
}, total=False)

EspnAthleteSplitsStreamParams = TypedDict('EspnAthleteSplitsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'athlete': Required[str],
    'season': NotRequired[int],
    'category': NotRequired[Literal['batting', 'pitching', 'per_game', 'total', 'per_48']],
}, total=False)

EspnGameSummaryDefaultParams = TypedDict('EspnGameSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'event': Required[str],
}, total=False)

EspnGameSummaryTextResponseParams = TypedDict('EspnGameSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'event': Required[str],
}, total=False)

EspnGameSummaryStreamParams = TypedDict('EspnGameSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'event': Required[str],
}, total=False)

EspnNewsDefaultParams = TypedDict('EspnNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnNewsTextResponseParams = TypedDict('EspnNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnNewsStreamParams = TypedDict('EspnNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnRankingsDefaultParams = TypedDict('EspnRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball']],
    'league': Required[Literal['college-football', 'mens-college-basketball', 'womens-college-basketball']],
}, total=False)

EspnRankingsTextResponseParams = TypedDict('EspnRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball']],
    'league': Required[Literal['college-football', 'mens-college-basketball', 'womens-college-basketball']],
}, total=False)

EspnRankingsStreamParams = TypedDict('EspnRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball']],
    'league': Required[Literal['college-football', 'mens-college-basketball', 'womens-college-basketball']],
}, total=False)

EspnScoreboardDefaultParams = TypedDict('EspnScoreboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'dates': NotRequired[str],
    'week': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnScoreboardTextResponseParams = TypedDict('EspnScoreboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'dates': NotRequired[str],
    'week': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnScoreboardStreamParams = TypedDict('EspnScoreboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'dates': NotRequired[str],
    'week': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnStandingsDefaultParams = TypedDict('EspnStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3]],
}, total=False)

EspnStandingsTextResponseParams = TypedDict('EspnStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3]],
}, total=False)

EspnStandingsStreamParams = TypedDict('EspnStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3]],
}, total=False)

EspnTeamDefaultParams = TypedDict('EspnTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamTextResponseParams = TypedDict('EspnTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamStreamParams = TypedDict('EspnTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamRosterDefaultParams = TypedDict('EspnTeamRosterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamRosterTextResponseParams = TypedDict('EspnTeamRosterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamRosterStreamParams = TypedDict('EspnTeamRosterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
}, total=False)

EspnTeamScheduleDefaultParams = TypedDict('EspnTeamScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
    'fixture': NotRequired[bool],
}, total=False)

EspnTeamScheduleTextResponseParams = TypedDict('EspnTeamScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
    'fixture': NotRequired[bool],
}, total=False)

EspnTeamScheduleStreamParams = TypedDict('EspnTeamScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
    'fixture': NotRequired[bool],
}, total=False)

EspnTeamStatsDefaultParams = TypedDict('EspnTeamStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnTeamStatsTextResponseParams = TypedDict('EspnTeamStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnTeamStatsStreamParams = TypedDict('EspnTeamStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl']],
    'team': Required[str],
    'season': NotRequired[int],
    'seasontype': NotRequired[Literal[1, 2, 3, 4]],
}, total=False)

EspnTeamsDefaultParams = TypedDict('EspnTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnTeamsTextResponseParams = TypedDict('EspnTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnTeamsStreamParams = TypedDict('EspnTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
}, total=False)

EspnTransactionsDefaultParams = TypedDict('EspnTransactionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': NotRequired[str],
    'season': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EspnTransactionsTextResponseParams = TypedDict('EspnTransactionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': NotRequired[str],
    'season': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EspnTransactionsStreamParams = TypedDict('EspnTransactionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sport': Required[Literal['football', 'basketball', 'baseball', 'hockey', 'soccer']],
    'league': Required[Literal['nfl', 'college-football', 'nba', 'wnba', 'mens-college-basketball', 'womens-college-basketball', 'mlb', 'nhl', 'eng.1', 'esp.1', 'ita.1', 'ger.1', 'fra.1', 'usa.1', 'uefa.champions']],
    'team': NotRequired[str],
    'season': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)
