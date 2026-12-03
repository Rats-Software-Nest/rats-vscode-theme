// Rust App TUI
use std::env;

fn main() {
    let name: &str = "rats";
    let version: u32 = 1;
    let debug = env::var("DEBUG").is_ok();

    println!("{name} v{version}: {debug}");
}
