import { ESPNClient } from "../src/index.js";

const client = new ESPNClient({ apiKey: "test-key" });
void client.athlete({"sport": "football", "league": "nfl", "athlete": "sample"});
void client.request("espn-athlete", {"sport": "football", "league": "nfl", "athlete": "sample"});
const streamResponse: Promise<Response> = client.request("espn-athlete", {"sport": "football", "league": "nfl", "athlete": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("espn-athlete", {"sport": "football", "league": "nfl", "athlete": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.athlete({"sport": "football", "league": "nfl", "athlete": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("espn-athlete", {"sport": "football", "league": "nfl", "athlete": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("espn-athlete", {"sport": "football", "league": "nfl", "athlete": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.athlete();
