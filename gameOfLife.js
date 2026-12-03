/**
 * @param {number[][]} board
 * @return {void} Do not return anything, modify board in-place instead.
 */
var gameOfLife = function(board) {
    let rows = board.length;
    let cols = board[0].length;
    let dirs = [[-1,-1],[-1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1]]// around the element

    //
    for(let r=0;r<rows;r++) {
        for(let c=0;c<cols;c++) {
            let cell = board[r][c];
            
            // if we have to convert 0 to 1 => to know prev we will keep it as 2 
            // if we have to convert 1 to 0 => to know prev we will keep it as 3
            let neighbor = getNeighbor(board, r, c) 

            // check for the conditions
            if(cell === 0) {
                //dead
                if(neighbor === 3) {
                    board[r][c] = 2;
                }
            } else if(cell === 1) {
                // alive
                if(neighbor < 2 || neighbor > 3) {
                    board[r][c] = 3;
                } else {
                    // no change
                }
            }
        }
    }
for(let r=0;r<rows;r++) {
     for(let c=0;c<cols;c++) {
        // we will make reverse 2 => 1, 3 => 0
        let cell = board[r][c];
        if(cell === 2) {
            board[r][c] = 1;
        } else if (cell === 3) {
            board[r][c] = 0;
        }
        
     }
}

};

function getNeighbor(board, r, c) {
    // check for the conditions;
    let totalOne = 0;
    let cell = board[r][c];
    let dirs = [[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,-1],[1,0],[1,1]]// around the element
    for(let d=0;d<dirs.length;d++) {
        let dr = r+dirs[d][0];
        let dc = c+dirs[d][1];
        
        // check for the border conditions
        if(dr>=0 && dr<board.length && dc >= 0 && dc< board[0].length ) {
            let newCell = board[dr][dc];
            if(newCell === 1 || newCell === 3) {
                totalOne += 1;
            }
        }
    }

    return totalOne;
}