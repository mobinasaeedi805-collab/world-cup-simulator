#knockout_stage.py

from match import Match



class knockoutStage:
    """kockout stage round"""

    def __init__(self, round_name, teams):
        self.round_name = round_name
        self.teams = list(teams)
        self.matches = []
        self.winners = []


    def play_round(self):
        """play all matchesin the round."""
        self.matches = []
        self.winner = []

        for i in range(0, len(self.teams), 2):
            if i+1 >= len(self.teams):
                break
            match = Match(self.teams[i], self.teams[ i+1 ], is_knockout= True)
            match.play()
            self.matches.append(match)

            if match.goals1 > match.goals2:
                winner = match.team1

            else:
                winner = match.team2

            self.winners.append(winner)

        return self.winners



    def get_winners(self):
        """Return list of winning teams"""
        return self.winners

    def display_results(self):
        """display match results for this round."""
        print(f"\n====={self.round_name}=====")
        for match in self.matches:
            print(match.result_display())
            print(f"Winner: {match.winner}")
            print()