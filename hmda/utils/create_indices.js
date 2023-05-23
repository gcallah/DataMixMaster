
use geoDB;
let states = db.states.find({}, {abbrevation: 1, _id: 0});
console.log(states);
states.forEach(state => {
    console.log(state);
})

// console.log(state["abbreviation"]);

use hdmaDB;

// db.MT.createIndex({activity_year: 1})
