class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            l_1=[]
            l_2=[]
        
            for j in range(len(board[0])):
                if board[i][j]=='.':
                    continue
                if 0<int(board[i][j])<10:
                    l_1.append(board[i][j])
                else:
                    return(False)
            for k in range(len(board[0])):
                if board[k][i]=='.':
                    continue
                if 0<int(board[k][i])<10:
                    l_2.append(board[k][i])
                else:
                    return(False)
            
            l_1.sort()
            l_2.sort()
            l_3=sorted(list(set(l_1)))
            l_4=sorted(list(set(l_2)))
           
            
        
            if l_3!=l_1 or l_4!=l_2:
                return(False)
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                box = []

                for i in range(r, r + 3):
                    for j in range(c, c + 3):
                        if board[i][j] == '.':
                            continue
                        box.append(board[i][j])

                box.sort()
                if box != sorted(list(set(box))):
                    return(False)

        return(True)
        return(True)
