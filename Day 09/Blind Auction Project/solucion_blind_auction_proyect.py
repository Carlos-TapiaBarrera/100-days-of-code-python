import art

print(art.logo)

name1 = input("What is your name: \n  ").strip().lower()
bid1 = int(input("Which bid price: \n  $"))
provisional_winner=name1
highest_bid=bid1
another_one = input("Are there any other bidders? (yes/no): ").strip().lower()

while another_one == "yes":
   name2 = input("What is your name: \n  ").strip().lower()
   bid2 = int(input("Which bid price: \n  $"))
   
   if bid2 > highest_bid:
      provisional_winner=name2
      highest_bid=bid2
   another_one = input("Are there any other bidders? (yes/no): ").strip().lower()

print(f"winner {provisional_winner} with highest_bid {highest_bid}")

