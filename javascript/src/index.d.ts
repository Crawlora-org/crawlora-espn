import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ESPNClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  athlete(params: OperationParamsMap["espn-athlete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  athleteGamelog(params: OperationParamsMap["espn-athlete-gamelog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  athleteSplits(params: OperationParamsMap["espn-athlete-splits"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gameSummary(params: OperationParamsMap["espn-game-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params: OperationParamsMap["espn-news"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rankings(params: OperationParamsMap["espn-rankings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scoreboard(params: OperationParamsMap["espn-scoreboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standings(params: OperationParamsMap["espn-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["espn-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamRoster(params: OperationParamsMap["espn-team-roster"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamSchedule(params: OperationParamsMap["espn-team-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamStats(params: OperationParamsMap["espn-team-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params: OperationParamsMap["espn-teams"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transactions(params: OperationParamsMap["espn-transactions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  athlete(params: OperationParamsMap["espn-athlete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  athleteGamelog(params: OperationParamsMap["espn-athlete-gamelog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  athleteSplits(params: OperationParamsMap["espn-athlete-splits"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gameSummary(params: OperationParamsMap["espn-game-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params: OperationParamsMap["espn-news"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rankings(params: OperationParamsMap["espn-rankings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scoreboard(params: OperationParamsMap["espn-scoreboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standings(params: OperationParamsMap["espn-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["espn-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamRoster(params: OperationParamsMap["espn-team-roster"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamSchedule(params: OperationParamsMap["espn-team-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamStats(params: OperationParamsMap["espn-team-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params: OperationParamsMap["espn-teams"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transactions(params: OperationParamsMap["espn-transactions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  athlete(...args: OperationRequestArgs<"espn-athlete">): Promise<OperationResponseMap["espn-athlete"]>;
  athleteGamelog(...args: OperationRequestArgs<"espn-athlete-gamelog">): Promise<OperationResponseMap["espn-athlete-gamelog"]>;
  athleteSplits(...args: OperationRequestArgs<"espn-athlete-splits">): Promise<OperationResponseMap["espn-athlete-splits"]>;
  gameSummary(...args: OperationRequestArgs<"espn-game-summary">): Promise<OperationResponseMap["espn-game-summary"]>;
  news(...args: OperationRequestArgs<"espn-news">): Promise<OperationResponseMap["espn-news"]>;
  rankings(...args: OperationRequestArgs<"espn-rankings">): Promise<OperationResponseMap["espn-rankings"]>;
  scoreboard(...args: OperationRequestArgs<"espn-scoreboard">): Promise<OperationResponseMap["espn-scoreboard"]>;
  standings(...args: OperationRequestArgs<"espn-standings">): Promise<OperationResponseMap["espn-standings"]>;
  team(...args: OperationRequestArgs<"espn-team">): Promise<OperationResponseMap["espn-team"]>;
  teamRoster(...args: OperationRequestArgs<"espn-team-roster">): Promise<OperationResponseMap["espn-team-roster"]>;
  teamSchedule(...args: OperationRequestArgs<"espn-team-schedule">): Promise<OperationResponseMap["espn-team-schedule"]>;
  teamStats(...args: OperationRequestArgs<"espn-team-stats">): Promise<OperationResponseMap["espn-team-stats"]>;
  teams(...args: OperationRequestArgs<"espn-teams">): Promise<OperationResponseMap["espn-teams"]>;
  transactions(...args: OperationRequestArgs<"espn-transactions">): Promise<OperationResponseMap["espn-transactions"]>;
}
export { ESPNClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ESPNClient;
