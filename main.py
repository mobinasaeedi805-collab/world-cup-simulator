#main.

#______________________________________
#Student: Mobina Saeidi
#Student ID: 404130763
#Project Title: World cup simulator 2026
#Delivery Date: 4 / 5 / 1405
#______________________________________ 



"""
this file is the main entry point of the World Cup 2026 simulator program.
it displays a menu to the user and calls the appropriate functions based on the user's choice.
the user can load teams, draw groups, run the group stage, simulate the full tournament, run multiple
simulations, display the knockout bracket, or exit the program."""

from Worldcup_simulator import WorldCupSimulator


def main():                                                 # creat a function to give menu and check the choice
    """main program with menu"""
    simulator = WorldCupSimulator()

    while True:    # an infinited loop
        print("\n" + "=" * 50)                                 #print menu from line 11 to line 21
        print("WORLD CUP SIMULATOR 2026")
        print("=" * 50)
        print("1) Load teams from CSV file")
        print("2) Draw groups (auto-seeding)")
        print("3) Run group stage and display tables")
        print("4) Run full tournament (groups + knockout)")
        print("5) Run 1000 simulations and report probabilities")
        print("6) Display knockout bracket from last simulation")
        print("7) Exit")
        print("-" * 50)

        choice = input("Your choice:").strip()    #get the number of the choice from user 


        try: #to check the choice 
        
            if choice == "1":
                filename = input("CSV filename (default:worldcup_2026_teams.csv):").strip()  #get file
                if not filename:
                    filename = "worldcup_2026_teams.csv"
                simulator.load_teams_from_csv(filename)   #load teams



            elif choice == "2":
                if not simulator.teams: #check choice 1 run or not
                    print("please load teams first!")
                    continue
                simulator.seed_and_draw_groups()  # seed the groups



            elif choice == "3":
                if not simulator.groups:    #check choice 2 run or not
                    print("please draw groups first!")
                    continue
                simulator.run_group_stage()   # run the groups



            elif choice == "4":
                if not simulator.teams:   #check choice 3 run or not
                    print("please load teams first!")
                    continue
                simulator.run_full_simulation()   # run the simulation of the worldcup



            elif choice == "5":
                if not simulator.teams:     # check choice 4 run or not
                    print("please load teams first!")
                    continue
                try:
                    num_input = input("Number of simulations (default 1000):").strip() # the count of the repeats
                    num = int(num_input) if num_input else 1000
                    if num <= 0:                                                       # check the user's number 
                        print("Number of simulations must be positive!")
                        continue
                    simulator.most_likely_champion(num)                                # the chance for the teams
                except:
                    print("please enter a vaild number!")



            elif choice == "6":
                if not simulator.teams:          #check choice 5 run or not
                    print("please load teams first!")
                    continue
                simulator.display_bracket()      # show the bracket



            elif choice == "7":      # the last choice and end the program
                print("Goodbye.")
                break

            else:
                print ("Invalid choice! Please try again and select 1 to 7.")   # invalid choice


        except FileNotFoundError as e:    #file not found
            print(f"Error: {e}")

        except RuntimeError as e:         # a problem during run
            print(f"Error: {e}")

        except ValueError:                # wrong number and value
            print("Please enter a valid number.")

        except Exception as e:           # other Errors
            print(f"Unexpected error: {e}")


if __name__ == "__main__":    #run the program
    main()
