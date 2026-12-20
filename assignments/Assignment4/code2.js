let students = ["Shreyash", "Sahil", "Prajakta", "Srushti"];
console.log(students);

students.push("Trusha");
console.log("After Adding New Student:", students);

students.shift();
console.log("After Removing First Student:", students);

console.log("Total Number of Students:", students.length);

console.log("Last Student:", students[students.length - 1]);
