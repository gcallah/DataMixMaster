function addState() {
    ret = db.APIs.updateMany(
        {name: /^Georgia/},
        {$set: {state_code: 'GA'}}
    )
    return ret.modifiedCount
}
