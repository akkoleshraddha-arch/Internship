#Q17.Create a class Itemwith name and price. 
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Player:
    def __init__(self,name):
        self._name = name
        
    def print_details(self):
        print(f"name:{self._name}")


class Team:
    def __init__(self,T_name):
        self._T_name=T_name
        self._player=[]

        p1 = Player("shraddh")
        self._player.append(p1)
        print("_"*30)

        p2 = Player("Ram")
        self._player.append(p2)
        print("_"*30)


        p3= Player("Sakshi")
        self._player.append(p3)
        print("_"*30)


    def print_details(self):
        print(f"Team name:{self._T_name}")
        print(f"Player details.")
        print("_"*30)

        for i in self._player:
            i.print_details()    
   
    



t1 = Team("Mumbai Indian")
t1.print_details()
