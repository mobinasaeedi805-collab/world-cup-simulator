#team.py

#______________________________________
#Student: Mobina Saeidi
#Student ID: 404130763
#Project Title: World cup simulator 2026
#Delivery Date: 4 / 5 / 1405
#______________________________________



import random                             #generate random numbers
from untils import poisson_random         #simulate the goals and...



class Team:
    """national football team"""

    def __init__(self,name,attack,defense,rank):     #create method
        self.name = str(name).strip()                #save the information of each team from line 21 to 25
        self.attack = float(attack)
        self.defense = float(defense)
        self.rank = int(rank)
        self.group = None                           #the name of the group(but now its none)

        #statistics
        self.points = 0                             # all statistics are 0 
        self.goals_for = 0                          #it can repeat 1000 times
        self.goals_against = 0 
     

    
    def goal_difference(self):
        """return g oal difference"""
        return self.goals_for - self.goals_against

    def reset_stats(self):                              # to  resef statistics 
        """reset all statistics to zero"""
        self.points = 0
        self.goals_for = 0
        self.goals_against = 0



    def _penalty_probability(self , opponent):          #method to calcute penalties        
        """calcute penalty scoring probability"""
        # the formula was in pdf
        prob = 0.75 + (self.attack - opponent.defense) / 250
        return max(0.6, min(prob, 0.9))                        #clamp between 0.6 and 0.9 (60% and 70%)



    def _penalty_shootout(self, opponent):                     # a def for simulate penalty shoots
        """simulate penalty shootout.returns (self_won ,self_score, opponent_score)"""
        p_self = self._penalty_probability(opponent)           #penalty goal chance for both team
        p_opp = opponent._penalty_probability(self)            #penalty goal chance for both team

        self_score = 0                                        #reset the penalty score for both team
        opp_score = 0                                         #reset the penalty score for both team


        #first 5 penalties
        for _ in range(5):                                   # 5 times repeat
            if random.random() < p_self :
                self_score += 1

            if random.random() < p_opp :
                opp_score += 1


        #sudden death tied
        while self_score == opp_score:                     # when the penalties are same run
            if random.random() < p_self:
                self_score += 1

            if random.random() < p_opp:
                opp_score += 1

        return (self_score , opp_score, self_score, opp_score)


    def simulate_match(self, opponent, is_knockout=False):                          #simulate a match
        """simulate matcch vs opponent (knockout if  True). returns (gf, ga, winner)"""

        #formula was in pdf
        #the avrage of the goals for both team
        lambda_self = (self.attack / 100) * 1.5 + (1 - opponent.defense / 100) * 0.8  
        lambda_opponent = (opponent.attack / 100) * 1.5 + (1 - self.defense / 100) * 0.8

        #90 minute match
        goals_self = poisson_random(lambda_self)                   #the number of the goals for each team
        goals_opponent = poisson_random(lambda_opponent)           #the number of the goals for each team

        extra_time = False
        penalties = False
        pen_self = None
        pen_opp = None

        #extra time for knockout matches
        if is_knockout and goals_self == goals_opponent:
            extra_time = True


            #extra time
            #according to the pdf 0.33
            #calcute the time
            et_self = poisson_random(lambda_self * 0.33)                   
            et_opponent = poisson_random(lambda_opponent * 0.33)             

            goals_self += et_self                                          # add to the goals in 90 times
            goals_opponent += et_opponent

            #penalty shootout if still tied
            if goals_self == goals_opponent:
                penalties = True
                self_won, pen_self, pen_opp = self._penalty_shootout(opponent)

            else:
                self_won = goals_self > goals_opponent

        else:
            self_won = goals_self > goals_opponent


        #determine winner
        if is_knockout:
            if goals_self > goals_opponent:
                winner = self.name

            elif goals_opponent > goals_self:
                winner = opponent.name

            else:
                                   #should not reach have for knockout(handled by penalties)
                winner = self.name if self_won else opponent.name

        else:
            winner = None #draw possible in group stage

        return (goals_self, goals_opponent, winner)

    def __str__(self):
        return self.name