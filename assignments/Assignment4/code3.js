let marks = [35, 67, 82, 49, 90, 58];

function checkPass(mark) {
    return mark >= 50;
}

let passedMarks = marks.filter(checkPass);
console.log("Passed Students Marks:", passedMarks);

function convertPercentage(mark) {
    return mark + "%";
}

let percentage = marks.map(convertPercentage);
console.log("Marks in Percentage Format:", percentage);

function checkMarks(mark) {
    return mark > 85;
}

let result = marks.some(checkMarks);
console.log("Any student scored above 85?", result);



