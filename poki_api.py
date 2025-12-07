import requests
import random



class Pokemon:
    def __init__(self, name, pokemon_id, hp, attack, sprite_url, pokemon_type):
        self.name = name.title()
        self.pokemon_id = pokemon_id
        self.hp = hp
        self.attack = attack
        self.sprite_url = sprite_url
        self.pokemon_type = pokemon_type

    def info(self):
        print(f"\n========== {self.name} ==========")
        print(f"ID: {self.pokemon_id}")
        print(f"HP: {self.hp}")
        print(f"Attack: {self.attack}")
        print(f"Type: {self.pokemon_type}")
        print(f"Sprite URL: {self.sprite_url}")



class Player:
    def __init__(self, name):
        self.name = name
        self.collection = []

    def add_pokemon(self, pokemon):
        self.collection.append(pokemon)
        print(f"{pokemon.name} added to {self.name}'s collection!")

    def remove_pokemon(self, index):
        del self.collection[index]

    def show_collection(self):
        if not self.collection:
            print("You have no Pokémon.")
            return
        #looping through the players poke collection
        for i, p in enumerate(self.collection, start=1):
            print(f"{i}. {p.name} (HP: {p.hp}, ATK: {p.attack}, Type: {p.pokemon_type})")



class PokemonGame:
    def __init__(self, player):
        self.player = player
        self.wild_pokemon = None

    def get_pokemon_data(self, pokemon_id):
        url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
        response = requests.get(url)

        if response.status_code != 200:
            return None
        
        data = response.json()

        return {
            "id": data["id"],
            "name": data["name"],
            "hp": data["stats"][0]["base_stat"],
            "attack": data["stats"][1]["base_stat"],
            "type": data["types"][0]["type"]["name"],
            "sprite": data["sprites"]["front_default"]
        }

 
    def go_hunting(self):
        print("\nYou walk into the tall grass...")

        pokemon_id = random.randint(1, 151)
        data = self.get_pokemon_data(pokemon_id)

        if not data:
            print("No Pokémon found. Try again.")
            return

        self.wild_pokemon = Pokemon(
            name=data["name"],
            pokemon_id=data["id"],
            hp=data["hp"],
            attack=data["attack"],
            sprite_url=data["sprite"],
            pokemon_type=data["type"]
        )

        wild = self.wild_pokemon
        print(f"\nA WILD {wild.name} appeared!")
        wild.info()

        print("\nWhat will you do?")
        print("1. Try to catch")
        print("2. Flee")

        choice = input("Choose (1/2): ")

        if choice == "1":
            self.try_catch_pokemon()
        else:
            print(f"You ran away from {wild.name}.")
            self.wild_pokemon = None

   
    def try_catch_pokemon(self):
        if not self.wild_pokemon:
            print("No Pokémon to catch!")
            return

        print("\nYou throw a Pokéball...")

        catch_rate = 0.50
        roll = random.random()

        print(f"Catch Rate: {catch_rate * 100}%")
        print(f"Your Roll: {roll:.2f}")

        if roll <= catch_rate:
            print(f"Gotcha! {self.wild_pokemon.name} was caught!")
            self.player.add_pokemon(self.wild_pokemon)
            self.wild_pokemon = None
        else:
            print(f"Oh no! {self.wild_pokemon.name} escaped!")


    def remove_pokemon_menu(self):
        print("\n=== Your Pokémon Collection ===")
        self.player.show_collection()

        if len(self.player.collection) == 0:
            return

        choice = input("Enter the number to remove: ")

        if not choice.isdigit():
            print("Invalid input.")
            return

        index = int(choice) - 1

        if index < 0 or index >= len(self.player.collection):
            print("Invalid choice.")
            return

        removed_name = self.player.collection[index].name
        self.player.remove_pokemon(index)
        print(f"{removed_name} was removed from your collection.")



# main game loop

def main():
    print("Welcome to Pokémon CLI Adventure!")
    name = input("What's your name, trainer? ")
    player = Player(name)

    print(f"\nHello {name}! Your journey begins!\n")

    game = PokemonGame(player)

    while True:
        print("\n====== Pokémon Adventure ======")
        print("1. Go hunting")
        print("2. View your collection")
        print("3. Remove a Pokémon")
        print("4. Quit game")

        choice = input("Choose an option: ")

        if choice == "1":
            game.go_hunting()
        elif choice == "2":
            player.show_collection()
        elif choice == "3":
            game.remove_pokemon_menu()
        elif choice == "4":
            print("Thanks for playing! Goodbye!")
            break
        else:
            print("Invalid option. Try again.")



if __name__ == "__main__":
    main()