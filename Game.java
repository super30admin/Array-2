class Game {
    public void gameOfLife(int[][] board) {

        int m = board.length;
        int n = board[0].length;


// if dead becomes live ( 0 -> 1) ==> 3
//if live becomes dead (1 -> 0) ==> 5

        for(int i =0;i<m;i++){
            for(int j =0;j<n;j++){

                int countLive = countLiveNeighbours(board, i, j, m, n);
                
                //1st, 3rd condition

                if(board[i][j] == 1 && (countLive < 2 || countLive > 3 )){
                    board[i][j] = 5;
                }
                //condition 4
                else if(board[i][j] == 0 &&  countLive == 3){
                    board[i][j] = 3;
                //2nd condition;
                }
            }
        }


        for(int i =0;i<m;i++){
            for(int j =0;j<n;j++){

                if(board[i][j] == 3){
                    board[i][j] = 1;
                }
                if(board[i][j]== 5){
                    board[i][j] = 0;
                }
            }
        }
    }

        public int countLiveNeighbours(int[][] board, int r, int c,int m , int n){


            int[][] directions = { {-1,0}, {1,0}, {0,1}, {0,-1}, {-1,-1}, {-1,1}, {1,1}, {1,-1}};
            int count = 0;

            for(int[] dirs: directions){
                int nr = r + dirs[0];
                int nc = c + dirs[1];
                if(nr>=0 && nr < m && nc >=0 && nc < n){

                    if(board[nr][nc] == 1 || board[nr][nc] == 5){
                        count = count + 1;
                    }
                }
            }
            return count;
        }

    public static void main(String[] args) {

        Game obj = new Game();

        int[][] board = {
            {0, 1, 0},
            {0, 0, 1},
            {1, 1, 1},
            {0, 0, 0}
        };

        obj.gameOfLife(board);

        for (int i = 0; i < board.length; i++) {
            for (int j = 0; j < board[0].length; j++) {
                System.out.print(board[i][j] + " ");
            }
            System.out.println();
        }
    }
}
        

//Time Complexity : O(m*n) * 8  + O(m*n)
//Space Complexity : O(1)