use std::fs;
use std::collections::HashMap;


fn sort_string(string: &str) -> String {
    let mut counts: HashMap<char, usize> = HashMap::new();
    
    for letter in string.chars() {
        *counts.entry(letter).or_insert(0) += 1;
    }

    let mut sorted_string = String::new();
    
    for letter in ['r', 'v', 'b', 'g', 'y', 'o'] {
	let count = counts.get(&letter).unwrap_or(&0);
	sorted_string.push_str(&letter.to_string().repeat(*count));
    }
    
    sorted_string
}


pub fn run() {
    let input = fs::read_to_string("inputs/day_02.txt")
        .expect("Failed to read input file");

    let map: HashMap<char, i32> = HashMap::from([
	('r', 0),
	('o', 1),
	('y', 2),
	('g', 3),
	('b', 4),
	('v', 5),
    ]);

    let test_input: &str = "groovyyoyo";

    let sorted_string: String = sort_string(&input);
    println!("{sorted_string}");

    let mut number: i32;
    let mut previous_number: i32 = 0;
    let mut difference: i32;
    let mut total: i32 = 0;
    
    for letter in sorted_string.chars().filter(|letter| !letter.is_whitespace()) {
	number = *map.get(&letter).unwrap();
	// println!("{number}");

	difference = number - previous_number;
	
	if difference > 0 {
	    total += difference;   
	} else {
	    total += 6 + difference;
	}

	previous_number = number;
    }

    println!("Total: {total}");
}
