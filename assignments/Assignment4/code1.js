const student = {
    studentId: 101,
    fullName: "Shreyash Gaikwad",
    email: "shreyash@gmail.com",
    course: "BBA",
    marks: [85, 90, 78, 92]
};

const jsonString = JSON.stringify(student);
console.log(jsonString);

const studentObject = JSON.parse(jsonString);
console.log(studentObject);