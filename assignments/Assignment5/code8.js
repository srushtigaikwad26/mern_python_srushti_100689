function calculateArea(radius = 1) {
    return 3.14 * radius * radius;
}

let area1 = calculateArea(5);
console.log("Area of Circle:", area1);

let area2 = calculateArea();
console.log("Area with Default Radius:", area2);