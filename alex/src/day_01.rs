use std::fs;
use std::collections::HashMap;

pub fn run() {
    let input = fs::read_to_string("inputs/day_01.txt")
        .expect("Failed to read input file");

    let mut counts = HashMap::new();
    
    for line in input.lines() {
        *counts.entry(line).or_insert(0) += 1;
    }

    let mut sorted_counts: Vec<_> = counts.iter().collect();

    sorted_counts.sort_by(|a, b| b.1.cmp(a.1));
    
    let mut result: i32 = 1;

    println!("\nNumbers sorted by counts high -> low");
    
    for (i, (number_string, _count)) in sorted_counts.iter().take(3).enumerate() {
	let number: i32 = number_string.parse().expect("Invalid integer");
	println!("Number {i}: {number}");
	result *= number;
    }

    println!("Result for part 1: {result}");

    result = 1;
    
    println!("\nNumbers sorted by counts low -> high");
    
    for (i, (number_string, _count)) in sorted_counts.iter().rev().take(3).enumerate() {
	let number: i32 = number_string.parse().expect("Invalid integer");
	println!("Number {i}: {number}");
	result *= number;
    }

    println!("Result for part 2: {result}");


}
