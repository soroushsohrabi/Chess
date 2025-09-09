import random
import re
import sys
import copy

fin=open("input15.txt","rt")
sys.stdin=fin
fout=open("out15.txt","wt")
sys.stdout=fout

def cartesian_to_array(x,y):
    r=(y-8)*-1
    c=x-1
    return(r,c)
def arrey_to_cartesian(r,c):
    x=c+1
    y=-1*r+8
    return(x,y)

class User:
    username:str=""
    password:str=""
    score:int=0
    wins:int=0
    draws:int=0
    losses:int=0
    undo_remain:int=2
    def __init__(self,username,password):
        self.username=username
        self.password=password
    def __eq__(self,other):
        if isinstance(other,str):
            return self.username==other
        elif isinstance(other,User):
            return self.username==other.username and self.password==other.password
        else:
            return False
class AllUsers:
    users:list[User]=[]
    def append(self,user,username):
        all_users=list(self.users)
        all_usernames=[]
        for us in all_users:
            all_usernames.append(us.username)
        if not re.search("^[a-zA-Z0-9_]*$",username):
            print("username format is invalid")
        elif not re.search("^[a-zA-Z0-9_]*$",password):
            print("password format is invalid")
        elif not username in all_usernames:
            all_users.append(user)
            self.users=list(all_users)
            print("register successful")
        elif username in all_usernames:
            print("a user exists with this username")
    def check_user(self,user,username,password):
        all_users=list(self.users)
        all_usernames=[user.username for user in all_users]
        if not re.search("^[a-zA-Z0-9_]*$",username):
            print("username format is invalid")
        elif not re.search("^[a-zA-Z0-9_]*$",password):
            print("password format is invalid")
        elif not user in all_usernames:
            print("no user exists with this username")
        elif not user in all_users:
            print("incorrect password")
        elif user in all_users and user in all_usernames:
            c1.white_user=all_users[all_users.index(user)]
            print("login successful")
    def check_buser(self,username,limit):
        all_users=list(self.users)
        if not re.search("^[a-zA-Z0-9_]*$",username):
            print("username format is invalid")
            return
        elif limit<0:
            print("number should be positive to have a limit or 0 for no limit")
            return
        elif c1.white_user==None:
            print("invalid command")
            return
        elif c1.white_user.username==username:
            print("you must choose another player to start a game")
            return
        elif not username in all_users:
            print("no user exists with this username")
            return
        elif username in all_users and not c1.white_user==None:
            c1.black_user=all_users[all_users.index(username)]
            c1.limit=limit
            print(f"new game started successfully between {c1.white_user.username} and {c1.black_user.username} with limit {limit}")
            c1.new_game()
    def remove(self,user,username,password):
        all_users=self.users
        all_usernames=[user.username for user in all_users]
        if not re.search("^[a-zA-Z0-9_]*$",username):
            print("username format is invalid")
        elif not re.search("^[a-zA-Z0-9_]*$",password):
            print("password format is invalid")
        elif not user in all_usernames:
            print("no user exists with this username")
        elif not user in all_users:
            print("incorrect password")
        elif user in all_users and user in all_usernames:
            all_users.pop(all_users.index(user))
            self.users=all_users
            print(f"removed {username} successfully")
    def list_users(self):
        all_users=list(self.users)
        all_usernames=[user.username for user in all_users]
        ps=sorted(all_usernames)
        for p in ps:
            print(p)
    def scoreboard(self):
        scoreboards=[[user.username, user.score ,user.wins ,user.draws ,user.losses] for user in self.users]
        ps=sorted(scoreboards, key=lambda s:[-s[1],-s[2],-s[3],s[4],s[0]])
        for p in ps:
            print(f"{p[0]} {p[1]} {p[2]} {p[3]} {p[4]}")

class Piece:
    name:str=""
    color:str=""
    x:int=0
    y:int=0
    def __init__(self,x,y,name,color):
        self.x=x
        self.y=y
        self.name=name
        self.color=color
    def __eq__(self,other):
        if isinstance(other,Piece) and self.x==other.x and self.y==other.y:
            return True
        else:
            return False
    def __str__(self):
        return f"{self.name}{self.color}"
    def move(self,x,y,board):
        pass
class Pawn(Piece):
    def __init__(self,x,y,color):
        super().__init__(x,y,"P",color)
    def move(self,x,y,board):
        sr,sc=cartesian_to_array(self.x,self.y)
        dr,dc=cartesian_to_array(x,y)
        p=str(board[dr][dc])
        if str(self.color)==p[1] and not (board[dr][dc]==None):
            print("cannot move to the spot")
            return
        if str(self.color)=="w" and sr<6 and abs(dr-sr)>1:
            print("cannot move to the spot")
            return
        elif str(self.color)=="b" and sr>2 and abs(dr-sr)>1:
            print("cannot move to the spot")
            return
        elif str(self.color)=="w" and dr>=sr:
            print("cannot move to the spot")
            return
        elif str(self.color)=="b" and sr>=dr:
            print("cannot move to the spot")
            return
        elif sc!=dc and board[dr][dc]==None:
            print("cannot move to the spot")
            return
        elif sc==dc and str(self.color)=="w" and sr==6 and dr==4 and not board[5][dc]==None:
            print("cannot move to the spot")
            return
        elif sc==dc and str(self.color)=="b" and sr==1 and dr==3 and not board[2][dc]==None:
            print("cannot move to the spot")
            return
        elif sc==dc and str(self.color)=="w" and sr<6 and not board[dr][dc]==None:
            print("cannot move to the spot")
            return
        elif sc==dc and str(self.color)=="b" and sr>2 and not board[dr][dc]==None:
            print("cannot move to the spot")
            return
        if str(self.color)!=p[1] and not (board[dr][dc]==None) and abs(dc-sc)==1 and abs(dr-sr)==1:
            if c1.turn=="w":
                message = f"Pw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            elif c1.turn=="b":
                message = f"Pb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=None
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("rival piece destroyed")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected,kill_message]
            return result
        elif board[dr][dc]==None and dc==sc and (abs(dr-sr)==1 or abs(dr-sr)==2):
            if c1.turn=="w":
                message = f"Pw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            elif c1.turn=="b":
                message = f"Pb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=board[dr][dc]
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("moved")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected]
            return result
        else:
            print("cannot move to the spot")
            return
class Bishop(Piece):
    def __init__(self,x,y,color):
        super().__init__(x,y,"B",color)
    def move(self,x,y,board):
        r,c=cartesian_to_array(x,y)
        p=str(board[r][c])
        if str(self.color)==p[1] and not (board[r][c]==None):
            print("cannot move to the spot")
            return
        a=x-self.x
        b=y-self.y
        if not (b**2==a**2):
            print("cannot move to the spot")
            return
        if b/a==-1:
            if y>self.y and self.x>x:
                ps=[]
                sr,sc=cartesian_to_array(self.x,self.y)
                dr,dc=cartesian_to_array(x,y)
                for i in range(1,abs(dr-sr)):
                    ps.append(board[sr-i][sc-i])
                    if any(ps):
                        print("cannot move to the spot")
                        return
            elif self.y>y and x>self.x:
                ps=[]
                sr,sc=cartesian_to_array(self.x,self.y)
                dr,dc=cartesian_to_array(x,y)
                for i in range(1,abs(dr-sr)):
                    ps.append(board[sr-i][sc-i])
                    if any(ps):
                        print("cannot move to the spot")
                        return
        elif b/a==1:
            if y>self.y and x>self.x:
                ps=[]
                sr,sc=cartesian_to_array(self.x,self.y)
                dr,dc=cartesian_to_array(x,y)
                for i in range(1,abs(dr-sr)):
                    ps.append(board[sr-i][sc+i])
                    if any(ps):
                        print("cannot move to the spot")
                        return
            elif self.y>y and self.x>x:
                ps=[]
                sr,sc=cartesian_to_array(self.x,self.y)
                dr,dc=cartesian_to_array(x,y)
                for i in range(1,abs(dc-sr)):
                    ps.append(board[sr-i][sc+i])
                    if any(ps):
                        print("cannot move to the spot")
                        return
        if str(self.color)!=p[1] and not (board[r][c]==None):
            if c1.turn=="w":
                message = f"Bw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            elif c1.turn=="b":
                message = f"Bb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=None
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("rival piece destroyed")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected,kill_message]
            return result
        elif board[r][c]==None:
            if c1.turn=="w":
                message = f"Bw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            elif c1.turn=="b":
                message = f"Bb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("moved")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected]
            return result
class Rook(Piece):
    def __init__(self,x,y,color):
        super().__init__(x,y,"R",color)
    def move(self,x,y,board):
        sr,sc=cartesian_to_array(self.x,self.y)
        dr,dc=cartesian_to_array(x,y)
        p=str(board[dr][dc])
        if str(self.color)==p[1] and not (board[dr][dc]==None):
            print("cannot move to the spot")
            return
        a=x-self.x
        b=y-self.y
        if not ((a**2)+(b**2)==(a+b)**2):
            print("cannot move to the spot")
            return
        if a!=0:
            if x>self.x and b==0:
                ps=[]
                for i in range(self.x+1,x):
                    r,c=cartesian_to_array(i,y)
                    ps.append(board[r][c])
                if any(ps):
                    print("cannot move to the spot")
                    return
            elif self.x>x and b==0:
                ps=[]
                for i in range(x+1,self.x):
                    r,c=cartesian_to_array(i,y)
                    ps.append(board[r][c])
                if any(ps):
                    print("cannot move to the spot")
                    return
        elif b!=0:
            if y>self.y and a==0:
                ps=[]
                for i in range(self.y+1,y):
                    r,c=cartesian_to_array(x,i)
                    ps.append(board[r][c])
                if any(ps):
                    print("cannot move to the spot")
                    return
            elif self.y>y and a==0:
                ps=[]
                for i in range(y+1,self.y):
                    r,c=cartesian_to_array(x,i)
                    ps.append(board[r][c])
                if any(ps):
                    print("cannot move to the spot")
                    return
        r, c = cartesian_to_array(x, y)
        if str(self.color)!=p[1] and not (board[r][c]==None):
            if c1.turn=="w":
                message = f"Rw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            elif c1.turn=="b":
                message = f"Rb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=None
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("rival piece destroyed")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected,kill_message]
            return result
        elif board[dr][dc]==None:
            if c1.turn=="w":
                message = f"Rw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            elif c1.turn=="b":
                message = f"Rb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("moved")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected]
            return result
class Queen(Piece):
    def __init__(self,x,y,color):
        super().__init__(x,y,"Q",color)
    def move(self,x,y,board):
        sr,sc=cartesian_to_array(self.x,self.y)
        dr,dc=cartesian_to_array(x,y)
        p=str(board[dr][dc])
        if str(self.color)==p[1] and not (board[dr][dc]==None):
            print("cannot move to the spot")
            return
        a=x-self.x
        b=y-self.y
        if not ((a**2)+(b**2)==(a+b)**2) and not (b**2==a**2):
            print("cannot move to the spot")
            return
        if (a**2)+(b**2)==(a+b)**2:
            if a!=0:
                if x>self.x and b==0:
                    ps=[]
                    for i in range(self.x+1,x):
                        r,c=cartesian_to_array(i,y)
                        ps.append(board[r][c])
                    if any(ps):
                        print("cannot move to the spot")
                        return
                elif self.x>x and b==0:
                    ps=[]
                    for i in range(x+1,self.x):
                        r,c=cartesian_to_array(i,y)
                        ps.append(board[r][c])
                    if any(ps):
                        print("cannot move to the spot")
                        return
            elif b!=0:
                if y>self.y and a==0:
                    ps=[]
                    for i in range(self.y+1,y):
                        r,c=cartesian_to_array(x,i)
                        ps.append(board[r][c])
                    if any(ps):
                        print("cannot move to the spot")
                        return
                elif self.y>y and a==0:
                    ps=[]
                    for i in range(y+1,self.y):
                        r,c=cartesian_to_array(x,i)
                        ps.append(board[r][c])
                    if any(ps):
                        print("cannot move to the spot")
                        return
        elif b**2==a**2:
            if b/a==-1:
                if y>self.y and self.x>x:
                    ps=[]
                    sr,sc=cartesian_to_array(self.x,self.y)
                    dr,dc=cartesian_to_array(x,y)
                    for i in range(1,abs(dr-sr)):
                        ps.append(board[sr+i][sc+i])
                        if any(ps):
                            print("cannot move to the spot")
                            return
                elif self.y>y and x>self.x:
                    ps=[]
                    sr,sc=cartesian_to_array(self.x,self.y)
                    dr,dc=cartesian_to_array(x,y)
                    for i in range(1,abs(dr-sr)):
                        ps.append(board[sr-i][sc-i])
                        if any(ps):
                            print("cannot move to the spot")
                            return
        elif b/a==1:
            if y>self.y and x>self.x:
                ps=[]
                sr,sc=cartesian_to_array(self.x,self.y)
                dr,dc=cartesian_to_array(x,y)
                for i in range(1,abs(dr-sr)):
                    ps.append(board[sr+i][sc-i])
                    if any(ps):
                        print("cannot move to the spot")
                        return
            elif self.y>y and self.x>x:
                ps=[]
                sr,sc=cartesian_to_array(self.x,self.y)
                dr,dc=cartesian_to_array(x,y)
                for i in range(1,abs(dr-sr)):
                    ps.append(board[sr-i][sc+i])
                    if any(ps):
                        print("cannot move to the spot")
                        return
        if str(self.color)!=p[1] and not (board[dr][dc]==None):
            if c1.turn=="w":
                message = f"Qw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            elif c1.turn=="b":
                message = f"Qb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=None
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("rival piece destroyed")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected,kill_message]
            return result
        elif board[dr][dc]==None:
            if c1.turn=="w":
                message = f"Qw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            elif c1.turn=="b":
                message = f"Qb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("moved")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected]
            return result
class Knight(Piece):
    def __init__(self,x,y,color):
        super().__init__(x,y,"N",color)
    def move(self,x,y,board):
        a=x-self.x
        b=y-self.y
        if (a*a)+(b*b)!=5:
            print("cannot move to the spot")
            return
        sr,sc=cartesian_to_array(self.x,self.y)
        dr,dc=cartesian_to_array(x,y)
        p=str(board[dr][dc])
        if str(self.color)==p[1] and not (board[dr][dc]==None):
            print("cannot move to the spot")
            return
        elif str(self.color)!=p[1] and not (board[dr][dc]==None):
            if c1.turn=="w":
                message = f"Nw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            elif c1.turn=="b":
                message = f"Nb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{y} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=None
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("rival piece destroyed")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected,kill_message]
            return result
        elif board[dr][dc]==None:
            if c1.turn=="w":
                message = f"Nw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            elif c1.turn=="b":
                message = f"Nb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("moved")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected]
            return result
class King(Piece):
    def __init__(self,x,y,color):
        super().__init__(x,y,"K",color)
    def move(self,x,y,board):
        a=x-self.x
        b=y-self.y
        if not ((a**2)+(b**2)<=2):
            print("cannot move to the spot")
            return
        sr,sc=cartesian_to_array(self.x,self.y)
        dr,dc=cartesian_to_array(x,y)
        p=str(board[dr][dc])
        if str(self.color)==p[1] and not (board[dr][dc]==None):
            print("cannot move to the spot")
            return
        elif str(self.color)!=p[1] and not (board[dr][dc]==None):
            if c1.turn=="w":
                message = f"Kw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            elif c1.turn=="b":
                message = f"Kb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{y} destroyed {p}"
                kill_message=f"{p} killed in spot {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=None
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("rival piece destroyed")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected,kill_message]
            return result
        elif board[dr][dc]==None:
            if c1.turn=="w":
                message = f"Kw {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            elif c1.turn=="b":
                message = f"Kb {c1.selected_piece.y},{c1.selected_piece.x} to {y},{x}"
            lst_rc=[sr,sc]
            cur_rc=[dr,dc]
            lst_piece=copy.deepcopy(board[dr][dc])
            lst_selected=copy.deepcopy(board[sr][sc])
            board[dr][dc]=board[sr][sc]
            self.x,self.y=x,y
            board[sr][sc]=None
            print("moved")
            c1.move=True
            result=[message,lst_rc,cur_rc,lst_piece,lst_selected]
            return result
        
class Chess:
    board:list[list[Piece]]=[]
    selected_piece:Piece=None
    white_user:User=None
    black_user:User=None
    limit:int=0
    steps:int=0
    book_move:str=""
    winner:User=None
    turn:str="w"
    move:bool=False
    is_game_finished:bool=True
    is_turn_changed:bool=False
    is_undo_done:bool=False
    lst_rc:list=[]
    cur_rc:list=[]
    lst_piece:Piece=None
    lst_selected:Piece=None
    white_moves:list=[]
    black_moves:list=[]
    all_moves:list=[]
    result:list=[]
    white_kills:list=[]
    black_kills:list=[]
    all_kills:list=[]
    def __init__(self):
        self.board=[]
        self.selected_piece=None
        self.white_user=None
        self.black_user=None
        self.limit=0
        self.book_move=""
        self.winner=None
        self.turn="w"
        self.move=False
        self.is_game_finished=True
        self.is_turn_changed=False
        self.is_undo_done=False
        self.lst_rc=[]
        self.cur_rc=[]
        self.lst_piece=None
        self.lst_selected=None
        self.white_moves=[]
        self.black_moves=[]
        self.all_moves=[]
        self.result=[]
    def initialize(self):
        self.board = []
        self.selected_piece=None
        r1=[Rook(1,8,"b"),Knight(2,8,"b"),Bishop(3,8,"b"),Queen(4,8,"b"),King(5,8,"b"),Bishop(6,8,"b"),Knight(7,8,"b"),Rook(8,8,"b")]
        self.board.append(r1)
        r2=[Pawn(i,7,"b") for i in range(1,9)]
        self.board.append(r2)
        r3=[None for i in range(1,9)]
        r4=[None for i in range(1,9)]
        r5=[None for i in range(1,9)]
        r6=[None for i in range(1,9)]
        self.board.append(r3)
        self.board.append(r4)
        self.board.append(r5)
        self.board.append(r6)
        r7=[Pawn(i,2,"w") for i in range(1,9)]
        self.board.append(r7)
        r8=[Rook(1,1,"w"),Knight(2,1,"w"),Bishop(3,1,"w"),Queen(4,1,"w"),King(5,1,"w"),Bishop(6,1,"w"),Knight(7,1,"w"),Rook(8,1,"w")]
        self.board.append(r8)
    def show_board(self):
        if self.is_game_finished==True:
            print("invalid command")
        else:
            for bs in self.board:
                for b in bs:
                    if b==None:
                        print("  |",end="")
                    else:
                        print(f"{b}|",end="")
                print()
    def randomize(self,selected_type,count):
        self.selected_type=selected_type
        self.count=count
        for i in range(len(self.board)):
            for j in range(len(self.board[i])):
                self.board[i][j]=None
        for i in range(0,self.count):
            x,y=[random.randint(1,8),random.randint(1,8)]
            r,c=cartesian_to_array(x,y)
            p_w=random.random()
            p_s=random.random()
            color="w" if p_w<0.5 else "b"
            if p_s<0.5:
                self.board[r][c]=Pawn(x,y,color)
            else:
                self.board[r][c]=self.selected_type(x,y,color)
                self.selected_piece=self.board[r][c]
    def select(self,x,y):
        r,c=cartesian_to_array(x,y)
        rs=[i for i in range(1,9)]
        if not (x in rs and y in rs):
            print("wrong coordination")
            return
        p=str(self.board[r][c])
        if self.white_user==None or self.black_user==None or self.is_game_finished==True:
            print("invalid command")
            return
        elif self.turn=="w":
            if p=="None":
                print("no piece on this spot")
            elif not self.turn==p[1]:
                print("you can only select one of your pieces")
            elif self.turn==p[1]:
                self.selected_piece=self.board[r][c]
                print("selected")
        elif self.turn=="b":
            r,c=cartesian_to_array(x,y)
            if p=="None":
                print("no piece on this spot")
            elif not self.turn==p[1]:
                print("you can only select one of your pieces")
            elif self.turn==p[1]:
                self.selected_piece=self.board[r][c]
                print("selected")
        else:
            print("invalid command")
    def deselect(self):
        p=str(self.selected_piece)
        if p=="None":
            print("no piece is selected")
        else:
            self.selected_piece=None
            print("deselected")
    def next_turn(self):
        board=[]
        for i in range(len(self.board)):
            for j in range(len(self.board[i])):
                if not self.board[i][j]==None:
                    piece=str(self.board[i][j])
                    board.append(piece[0:2])
        if self.white_user==None or self.black_user==None:
            print("invalid command")
            return
        elif self.limit>0 and self.steps==self.limit:
            self.white_user.score+=int(1)
            self.white_user.draws+=int(1)
            self.black_user.score+=int(1)
            self.black_user.draws+=int(1)
            self.is_game_finished=True
            self.black_user=None
            print("turn completed")
            print("draw")
            self.is_undo_done=False
            self.steps = 0
            return
        elif not "Kw" in [piece for piece in board]:
            self.is_game_finished=True
            self.black_user.score+=int(3)
            self.winner=self.black_user
            self.black_user.wins+=int(1)
            self.white_user.losses+=int(1)
            print("turn completed")
            self.is_turn_changed=True
            print(f"player {self.black_user.username} with color black won")
            self.is_game_finished=True
            self.black_user=None
            self.is_undo_done=False
        elif not "Kb" in [piece for piece in board]:
            self.is_game_finished=True
            self.white_user.score+=int(3)
            self.winner=self.white_user
            self.white_user.wins+=int(1)
            self.black_user.losses+=int(1)
            print("turn completed")
            self.is_turn_changed=True
            print(f"player {self.white_user.username} with color white won")
            self.is_game_finished=True
            self.black_user=None
            self.is_undo_done=False
        elif str(self.selected_piece)[1]=="w" and self.move==True and self.is_game_finished==False and self.limit==0:
            self.selected_piece=None
            self.turn="b"
            print("turn completed")
            self.is_turn_changed=True
            self.move=False
            self.is_undo_done=False
        elif str(self.selected_piece)[1]=="b" and self.move==True and self.is_game_finished==False and self.limit==0:
            self.selected_piece=None
            self.turn="w"
            print("turn completed")
            self.is_turn_changed=True
            self.move=False
            self.is_undo_done=False
        elif str(self.selected_piece)[1]=="w" and self.move==True and self.is_game_finished==False and self.limit>self.steps:
            self.selected_piece=None
            self.turn="b"
            print("turn completed")
            self.is_turn_changed=True
            self.move=False
            self.steps+=1
            self.is_undo_done=False
        elif str(self.selected_piece)[1]=="b" and self.move==True and self.is_game_finished==False and self.limit>self.steps:
            self.selected_piece=None
            self.turn="w"
            print("turn completed")
            self.is_turn_changed=True
            self.move=False
            self.steps+=1
            self.is_undo_done=False
        if self.limit>0 and self.steps==self.limit:
            self.white_user.score+=int(1)
            self.white_user.draws+=int(1)
            self.black_user.score+=int(1)
            self.black_user.draws+=int(1)
            self.is_game_finished=True
            self.black_user=None
            print("draw")
            self.is_undo_done=False
            self.steps=0
            return
    def forfeit(self):
        if self.is_game_finished==True:
            print("invalid command")
            return
        elif self.turn=="w":
            self.winner=self.black_user
            self.black_user.wins+=int(1)
            self.white_user.losses+=int(1)
            self.black_user.score+=int(2)
            self.white_user.score-=int(1)
            print("you have forfeited")
            print(f"player {self.black_user.username} with color black won")
            self.black_user = None
            self.is_game_finished = True
            self.is_undo_done = False
        elif self.turn=="b":
            self.winner=self.white_user
            self.white_user.wins+=int(1)
            self.black_user.losses+=int(1)
            self.black_user.score-=int(1)
            self.white_user.score+=int(2)
            print("you have forfeited")
            print(f"player {self.white_user.username} with color white won")
            self.is_game_finished = True
            self.black_user = None
            self.is_undo_done = False
    def help(self):
        if self.white_user==None:
            print("register [username] [password]\n" \
            "login [username] [password]\n" \
            "remove [username] [password]\n" \
            "list_users\n" \
            "help\n" \
            "exit")
        elif self.black_user==None:
            print("new_game [username] [limit]\n" \
            "scoreboard\n" \
            "list_users\n" \
            "help\n" \
            "logout")
        elif self.is_game_finished==False and not self.white_user==None and not self.black_user==None:
            print("select [x],[y]\n" \
            "deselect\n" \
            "move [x],[y]\n" \
            "next_turn\n" \
            "show_turn\n" \
            "undo\n" \
            "undo_number\n" \
            "show_moves [-all]\n" \
            "show_killed [-all]\n" \
            "show_board\n" \
            "help\n" \
            "forfeit")
    def undo(self):
        if self.is_game_finished==True:
            print("invalid command")
            return
        elif self.turn=="w" and self.white_user.undo_remain==0:
            print("you cannot undo anymore")
        elif self.turn=="b" and self.black_user.undo_remain==0:
            print("you cannot undo anymore")
        if self.move==False:
            print("you must move before undo")
        elif self.is_undo_done==True:
            print("you have used your undo for this turn")
        elif self.turn=="w":
            lst_r,lst_c=self.lst_rc[0],self.lst_rc[1]
            cur_r,cur_c=self.cur_rc[0],self.cur_rc[1]
            self.selected_piece=self.lst_selected
            self.board[lst_r][lst_c]=self.selected_piece
            self.board[cur_r][cur_c]=self.lst_piece
            self.is_undo_done=True
            self.white_user.undo_remain-=int(1)
            print("undo completed")
            self.move=False
            self.white_moves.pop()
            self.all_moves.pop()
        elif self.turn=="b":
            lst_r,lst_c=self.lst_rc[0],self.lst_rc[1]
            cur_r,cur_c=self.cur_rc[0],self.cur_rc[1]
            self.selected_piece=self.lst_selected
            self.board[lst_r][lst_c]=self.selected_piece
            self.board[cur_r][cur_c]=self.lst_piece
            self.is_undo_done=True
            self.black_user.undo_remain-=int(1)
            print("undo completed")
            self.move=False
            self.black_moves.pop()
            self.all_moves.pop()
        if not self.lst_piece==None and self.turn=="w":
            self.white_kills.pop()
            self.all_kills.pop()
        elif not self.lst_piece==None and self.turn=="b":
            self.black_kills.pop()
            self.all_kills.pop()
    def show_turn(self):
        if self.turn=="w":
            print(f"it is player {self.white_user.username} turn with color white")
        elif self.turn=="b":
            print(f"it is player {self.black_user.username} turn with color black")
    def undo_number(self):
        if self.turn=="w":
            print(f"you have {self.white_user.undo_remain} undo moves")
        if self.turn=="b":
            print(f"you have {self.black_user.undo_remain} undo moves")
    def show_moves(self):
        if self.turn=="w":
            for move in self.white_moves:
                print(move)
        elif self.turn=="b":
            for move in self.black_moves:
                print(move)
    def show_moves_all(self):
        for move in self.all_moves:
            print(move)
    def show_killed(self):
        if self.turn=="w":
            for kill in self.white_kills:
                print(kill)
        elif self.turn=="b":
            for kill in self.black_kills:
                print(kill)
    def show_killed_all(self):
        for kill in self.all_kills:
            print(kill)
    def new_game(self):
        self.selected_piece = None
        self.steps=0
        self.turn = "w"
        self.move=False
        self.is_game_finished = False
        self.is_turn_changed = False
        self.is_undo_done = False
        self.lst_rc: []
        self.cur_rc: []
        self.lst_piece = None
        self.lst_selected = None
        self.white_moves = []
        self.black_moves = []
        self.all_moves = []
        self.result = []
        self.white_kills = []
        self.black_kills = []
        self.all_kills = []
        self.white_user.undo_remain = 2
        self.black_user.undo_remain = 2

        
c1=Chess()
c1.initialize()
a1=AllUsers()
while True:
    cmd=input()
    parts=cmd.strip().split(" ")
    if parts[0]=="initialize":
        if not len(parts)==1:
            print("invalid command")
        else:
            c1.initialize()
    elif cmd=="show_board":
        if not len(parts)==1 or (c1.white_user==None or c1.black_user==None):
            print("invalid command")
        else:
            c1.show_board()
    elif parts[0]=="randomize":
        if not len(parts)==1:
            print("invalid command")
        else:
            c1.randomize(Knight,20)
    elif parts[0]=="move":
        rs=[i for i in range(1,9)]
        nparts=parts[1].strip().split(",")
        if (not len(parts)==2 or not parts[1] in cmd) or (c1.white_user==None or c1.black_user==None):
            print("invalid command")
        elif not (int(nparts[0]) in rs and int(nparts[1]) in rs):
            print("wrong coordination")
        elif c1.move==True:
            print("already moved")
        elif c1.selected_piece==None:
            print("do not have any selected piece")
        elif c1.move==False:
            y=int(nparts[0])
            x=int(nparts[1])
            result=c1.selected_piece.move(x,y,c1.board)
            c1.result=result
            if result==None:
                pass
            else:
                c1.lst_rc=result[1]
                c1.cur_rc=result[2]
                c1.lst_piece=result[3]
                c1.lst_selected=result[4]
                if c1.turn=="w":
                    c1.white_moves.append(result[0])
                elif c1.turn=="b":
                    c1.black_moves.append(result[0])
                c1.all_moves.append(result[0])
                if len(result)==6:
                    if c1.turn=="b":
                        c1.white_kills.append(result[5])
                    elif c1.turn=="w":
                        c1.black_kills.append(result[5])
                    c1.all_kills.append(result[5])
    elif parts[0]=="register":
        if not len(parts)==3:
            print("invalid command")
        else: 
            username=str(parts[1])
            password=str(parts[2])
            a1.append(User(username,password),username)
    elif parts[0]=="login":
        if not len(parts)==3:
            print("invalid command")
        else:
            username=str(parts[1])
            password=str(parts[2])
            a1.check_user(User(username,password),username,password)
    elif parts[0]=="remove":
        if not len(parts)==3:
            print("invalid command")
        else:
            username=str(parts[1])
            password=str(parts[2])
            a1.remove(User(username,password),username,password)
    elif parts[0]=="list_users":
        if not len(parts)==1:
            print("invalid command")
        else:
            a1.list_users()
    elif parts[0]=="exit":
        if not len(parts)==1:
            print("invalid command")
        else:
            print("program ended")
            break
    elif cmd=="help":
        c1.help()
    elif parts[0]=="new_game": 
        if not len(parts)==3 or c1.white_user==None:
            print("invalid command")
        else:
            try:
                parts[2]=int(parts[2])
            except ValueError:
                print("invalid command")
            else:
                username=str(parts[1])
                limit=int(parts[2])
                a1.check_buser(username,limit)
                c1.initialize()
    elif parts[0]=="scoreboard":
        if not len(parts)==1 or c1.white_user==None:
            print("invalid command")
        else:
            a1.scoreboard()
    elif parts[0]=="logout":
        if not len(parts)==1 or c1.white_user==None:
            print("invalid command")
        else:
            c1.white_user=None
            c1.selected_piece=None
            c1.turn=None
            print("logout successful")
    elif parts[0]=="select":
        if not len(parts)==2:
            print("invalid command")
        else:
            try:
                nparts=parts[1].strip().split(",")
                y=int(nparts[0])
                x=int(nparts[1])
            except ValueError:
                    print("invalid command")
            else:
                c1.select(x,y)
    elif parts[0]=="deselect":
        if not len(parts)==1:
            print("invalid command")
        else:
            c1.deselect()
    elif parts[0]=="next_turn":
        if not len(parts)==1:
            print("invalid command")
        elif c1.move==False:
            print("you must move then proceed to next turn")
        else:
            c1.next_turn()
    elif parts[0]=="show_turn":
        if not len(parts)==1 or c1.is_game_finished==True:
            print("invalid command")
        else:
            c1.show_turn()
    elif cmd=="undo":
        if not len(parts)==1:
            print("invalid command")
        else:
            c1.undo()
    elif cmd=="undo_number":
        if not len(parts)==1:
            print("invalid command")
        else:
            c1.undo_number()
    elif cmd=="show_moves":
        if not len(parts)==1 or c1.is_game_finished==True:
            print("invalid command")
        else:
            c1.show_moves()
    elif cmd=="show_moves -all":
        if not len(parts)==2 or c1.is_game_finished==True:
            print("invalid command")
        else:
            c1.show_moves_all()
    elif cmd=="show_killed":
        if not len(parts)==1 or c1.is_game_finished==True:
            print("invalid command")
        else:
            c1.show_killed()
    elif cmd=="show_killed -all":
        if not len(parts)==2 or c1.is_game_finished==True:
            print("invalid command")
        else:
            c1.show_killed_all()
    elif parts[0]=="forfeit":
        if not len(parts)==1 or c1.is_game_finished==True:
            print("invalid command")
        else:
            c1.forfeit()
    else:
        print("invalid command")