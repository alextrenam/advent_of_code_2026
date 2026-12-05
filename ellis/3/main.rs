use std::io;
use std::io::BufReader;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("input.txt")?;
    let mut reader = BufReader::new(f);

    let mut line = String::new();
    let mut foo = String::new();
    for _ in 0..140 {
        reader.read_line(&mut line)?;
    }
    reader.read_line(&mut foo)?;

    println!("{line}");
    println!("{foo}");
    Ok(())
}
