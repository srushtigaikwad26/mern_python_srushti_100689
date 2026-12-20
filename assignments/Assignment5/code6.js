function isEven(num) {
    if (num % 2 == 0) {
        return true;
    } else {
        return false;
    }
}

let result = isEven(10);
console.log("Is the number even?", result);