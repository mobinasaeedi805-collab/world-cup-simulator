#world_cup_simulator.py

import csv
import os
import random
from team import Team
from group import Group
from knockout_stage import knockoutStage




class WorldCupSimulator:
    """main world cup 2026 simulator"""


    def __init__(self):
        self.teams = []
        self.groups = []
        self.round_of_16 = None
        self.quarterfinals = None
        self.semifinals = None
        self.final = None
        self.champion = None
        self.last_simulation_complete = False



    def load_teams_from_csv(self, filename):
        """load teams from CSV file"""
        if not os.path.exists(filename):
            raise FileNotFoundError(f"File'{filename}'not found!")

        self.teams = []
        with open(filename, 'r', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file)
            for row in reader:
                team = Team(
                    row['name'],
                    float(row['attack']),
                    float(row['defense']),
                    int(row['rank'])
                )
                self.teams.append(team)

        print(f"loaded {len(self.teams)} teams successfully.")
        return self.teams
    


    def _reset_all_stats(self):
        """reset statistics for all teams."""
        for team in self.teams:
            team.reset_stats()


    def seed_and_draw_groups(self):
        """draw groups based on FIFA seeding."""
        if not self.teams:
            raise RuntimeError("please load teams first")

        #reset stats before group draw
        self._reset_all_stats()

        #sort teams by rank
        sorted_teams = sorted(self.teams, key=lambda t:t.rank)

        #seeding based on  FIFA rankings
        seed1 = sorted_teams[0:8] #ranks 1-8
        seed2 = sorted_teams[8:16]
        seed3 = sorted_teams[16:24]
        seed4 = sorted_teams[24:32]

        #shuffle each seed randomly
        random.shuffle(seed1)
        random.shuffle(seed2)
        random.shuffle(seed3)
        random.shuffle(seed4)

        #create 8 groups
        self.groups = []
        group_names = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']

        for i in range(8):
            group_teams = [
                seed1[i],
                seed2[i],
                seed3[i],
                seed4[i]
            ]

            #set group name for each team
            for team in group_teams:
                team.group = group_names[i]

            self.groups.append(Group(group_names[i], group_teams))

        print("Group draw completed!")

        self.last_simulation_complete = False



    def run_group_stage(self):
        """run all group matches and display tables"""
        if not self.groups:
            raise RuntimeError("please draw groups first!")

        print("\n=== GROUP STAGE ===")
        for group in self.groups:
            group.play_all_matches()
            group.display_table()


    def setup_knockout_bracket(self):
        """setup knockout bracket according to FIFA rules"""
        if not self.groups:
            raise RuntimeError("please run group stage first!")

        #get top 2 teams from each group
        group_winners = []
        group_runners = []

        for group in self.groups:
            first, second = group.advance_teams()
            group_winners.append(first)
            group_runners.append(second)

        #FFA bracket formula
        # A1 vs B2 ,, C1 vs D2 ,, E1 vs F2 ,, G1 vs H2
        # B1 vs A2 ,, D1 vs C2 ,, F1 vs E2 ,, H1 vs G2
        bracket = [
            group_winners[0], group_runners[1],  #A1 vs B2
            group_winners[2], group_runners[3],  #C1 vs D2
            group_winners[4], group_runners[5],  #E1 vs F2
            group_winners[6], group_runners[7],  #G1 vs H2
            group_winners[1], group_runners[0],  #B1 vs A2
            group_winners[3], group_runners[2],  #D1 vs C2
            group_winners[5], group_runners[4],  #F1 vs E2
            group_winners[7], group_runners[6],  #H1 vs G2 

        ]

        return bracket


    def run_knockout_stage(self):
        """run all knockout stage"""
        if not self.groups:
            raise RuntimeError("please run group stage first!")

        print("\n=== KNOCKOUT STAGE ===")

        #round of 16
        bracket_teams = self.setup_knockout_bracket()
        self.round_of_16 = knockoutStage("Round of 16", bracket_teams)
        round16_winners = self.round_of_16.play_round()

        #quarterfinals
        self.quarterfinals = knockoutStage("quarter-finals", round16_winners)
        qf_winners = self.quarterfinals.play_round()
        self.quarterfinals.display_results()

        #semifinals
        self.semifinals = knockoutStage("Semi-finals", qf_winners)
        st_winners = self.semifinals.play_round()
        self.semifinals.display_results()

        #final
        self.final = knockoutStage("Final", st_winners)
        final_winners = self.final.play_round()
        self.final.display_results()

        self.champion = final_winners[0] if final_winners else None
        print(f"\n champion: {self.champion}")

        self.last_simulation_complete = True
        return self.champion



    def run_full_simulation(self):
        """run a complete tournament simulation"""
        #reset all stats before starting
        for team in self.teams:
            team.reset_stats()

        self.seed_and_draw_groups()
        self.run_group_stage()
        champion = self.run_knockout_stage()
        return champion



    def most_likely_champion(self, num_simulations=1000):
        """run multiple simulations and calcute championship percentage"""
        if num_simulations <= 0:
            raise ValueError("number of simulations must be positive!")

        if not self.teams:
            raise RuntimeError("please load teams first!")

        champion_counts = {team.name: 0 for team in self.teams}

        print(f"\nRunning {num_simulations} simulations...")
        for i in range(num_simulations):
            if ( i+1 ) % 100 == 0:
                print(f"completed { i+1 } /{num_simulations} simulations")

            #reset stats for all teams
            for team in self.teams:
                team.reset_stats()

            #run tournament
            self.seed_and_draw_groups()
            self.run_group_stage()
            champion = self.run_knockout_stage()

            if champion:
                champion_counts[champion.name] += 1

        #calcute percentages
        print(f"\n===Chmpionship Probabilities ({num_simulations} 5simulations)===")

        ranked = sorted(champion_counts.items(), key=lambda x: x[1], reverse = True)
        for name, count in ranked:
            percent = (count / num_simulations) * 100
            print(f"{name:20}: {percent:5.1f} % ({count}wins)")

        return ranked



    def display_bracket(self):
        """display the knockout  bracket from the last simulaation"""
        if not self.last_simulation_complete and not self.champion:
            print("No simulation has been run yet!")
            return

        print("\n=== knockout Bracket ===")
        if self.round_of_16:
            self.round_of_16.display_results()

        if self.quarterfinals:
            self.quarterfinals.display_results()

        if self.semifinals:
            self.semifinals.display_results()

        if self.final:
            self.final.display_results()

        if self.champion:
            print(f"\n champion:{self.champion}")