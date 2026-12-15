import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ESPNClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-espn-js/0.1.0" });
    this["athlete"] = (...args) => this.request("espn-athlete", ...args);
    this["athleteGamelog"] = (...args) => this.request("espn-athlete-gamelog", ...args);
    this["athleteSplits"] = (...args) => this.request("espn-athlete-splits", ...args);
    this["gameSummary"] = (...args) => this.request("espn-game-summary", ...args);
    this["news"] = (...args) => this.request("espn-news", ...args);
    this["rankings"] = (...args) => this.request("espn-rankings", ...args);
    this["scoreboard"] = (...args) => this.request("espn-scoreboard", ...args);
    this["standings"] = (...args) => this.request("espn-standings", ...args);
    this["team"] = (...args) => this.request("espn-team", ...args);
    this["teamRoster"] = (...args) => this.request("espn-team-roster", ...args);
    this["teamSchedule"] = (...args) => this.request("espn-team-schedule", ...args);
    this["teamStats"] = (...args) => this.request("espn-team-stats", ...args);
    this["teams"] = (...args) => this.request("espn-teams", ...args);
    this["transactions"] = (...args) => this.request("espn-transactions", ...args);
  }
}

export { ESPNClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ESPNClient;
