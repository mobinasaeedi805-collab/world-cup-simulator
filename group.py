#group.py

import random 
from match import Match


class Group:
    """group of 4 teams"""

    def __init__(self,name,teams):
        self.name = name
        self.teams = list(teams)
        self.matches=[]
        self.completed = False


    def play_all_matches(self):
        """play all matches in the group"""
        self.matches =[]

        for i in range(len(self.teams)):
            for j in range( i+1 , len(self.teams)):
                match = Match(self.teams[i] , self.teams[j] , is_knockout=False)
                match.play()
                self.matches.append(match)

        self.completed = True


    def get_ranking(self):
        """return group ranking"""
        return sorted(
            self.teams,
            key = lambda t: (t.points, t.goal_difference(), t.goals_for, random.random()),
            reverse = True 
        )

    def advance_teams(self):
        """return the top 2 teams from the group."""
        ranking =self.get_ranking()
        return (ranking[0] , ranking[1])

    def display_table(self):
        """display group standing."""
        ranking = self.get_ranking()

        print(f"\n===== Group {self.name}=====")
        for i, team in enumerate(ranking, 1):
            print(f"{i}.{team.name}: {team.points} pts, GD{team.goal_difference():+d}, GF{team.goals_for}")
