mod day_01;
mod day_02;

fn main() {
    let arguments: Vec<String> = std::env::args().collect();

    match arguments.get(1).map(String::as_str) {
        Some("day_01") => day_01::run(),
        Some("day_02") => day_02::run(),
        _ => println!("Please specify a valid day, e.g. day_01"),
    }
}
