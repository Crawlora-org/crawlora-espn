import { ESPNClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ESPNClient({ apiKey });

  const scoreboard = await client.scoreboard({ sport: "basketball", league: "nba" });
  console.log("scoreboard", scoreboard);
  const standings = await client.standings({ sport: "basketball", league: "nba" });
  console.log("standings", standings);
