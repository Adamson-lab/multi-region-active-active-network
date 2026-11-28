use std::env;

fn main() {
    let args: Vec<String> = env::args().collect();
    let pair = args.get(1).map(|s| s.as_str()).unwrap_or("us-east-1<->eu-west-1");
    let budget_ms: f64 = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(80.0);
    let observed_ms: f64 = args.get(3).and_then(|s| s.parse().ok()).unwrap_or(68.4);
    let headroom_ms = budget_ms - observed_ms;
    println!(
        "rust_rtt_matrix pair={} observed_ms={:.2} budget_ms={:.2} headroom_ms={:.2} within_sla={}",
        pair,
        observed_ms,
        budget_ms,
        headroom_ms,
        headroom_ms >= 0.0
    );
}
