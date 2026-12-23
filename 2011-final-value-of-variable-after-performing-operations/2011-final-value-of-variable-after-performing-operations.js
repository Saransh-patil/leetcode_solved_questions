/**
 * @param {string[]} operations
 * @return {number}
 */
var finalValueAfterOperations = function(operations) {
    X=0
    for (let i of operations){
        if (i.includes("+")){
            X++;
        }
        else{
            X--
        }
    }
    return X
};