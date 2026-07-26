#match.py

from team import Team


class Match:
    """single match between two teams"""

    def __init__(self, team1, team2, is_knockout=False):
        self.team1 = team1
        self.team2 = team2
        self.goals1 = 0
        self.goals2 = 0
        self.is_knockout = is_knockout
        self.winner = None
        self.penalty_score1 = None
        self.penalty_score2 = None
        self.extra_time = False


    def play(self):
        """play the match and update statistics"""
        self.goals1, self.goals2, self.winner = self.team1.simulate_match(
            self.team2, self.is_knockout
        )

        #update team statistics
        self.team1.goals_for += self.goals1
        self.team1.goals_against += self.goals2
        self.team2.goals_for += self.goals2
        self.team2.goals_against += self.goals1

         #update poinsts (only for group stage)
        if not self.is_knockout:
            if self.goals1 > self.goals2:
                self.team1.points += 3

            elif self.goals2 > self.goals1:
                self.team2.points += 3

            else:
                self.team1.points += 1
                self.team2.points += 1

        return self

      

    def result_display(self):
        """return formatted result string"""
        result = f"{self.team1.name}{self.goals1} - {self.goals2}{self.team2.name}"
        if self.extra_time:
            result += "(AET)"

        if self.penalty_score1 is not None:
            result += f"[Pen: {self.penalty_score1} - {self.penalty_score2}]"

        return result


    def __str__(self):
        return self.result_display()