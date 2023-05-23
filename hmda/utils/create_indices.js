use geoDB;
let states = db.states.find({}, {abbrevation: 1, _id: 0});

use hmdaDB;

states.forEach(state => {
    curr_state = state['abbrevation'];
    console.log('Currently creating indices for:', curr_state);
    db[curr_state].createIndex({activity_year: 1});
    console.log(db[curr_state].getIndexes());
})
