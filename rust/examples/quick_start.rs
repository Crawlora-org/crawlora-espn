use crawlora_espn::{Client, EspnScoreboardParams, ModelEspnScoreboardResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .espn
        .scoreboard(EspnScoreboardParams {
            sport: Some("basketball".to_owned()),
            league: Some("nba".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelEspnScoreboardResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
