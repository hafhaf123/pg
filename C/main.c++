#include <iostream>

using namespace std;


    class H {
    public:
            int HP;
            int mana;
            int magicdefense;
            int armor;
            int speed;

            H(int hp = 350, int manaPoints = 0, int magicDefense = 25,
              int armorPoints = 25, int movementSpeed = 25)
                : HP(hp), mana(manaPoints), magicdefense(magicDefense),
                  armor(armorPoints), speed(movementSpeed) {}
    };

    class W : public H {
    public:
            W() : H(230, 750, 20, 0, 15) {}
    };

    class E : public H {
        public:
            E() : H(290, 400, 10, 10, 20) {}
    };




class attacks {
    public:
        bool punch(int& mana, int& targetHP) {
            return use(mana, targetHP, 0, 10);
        }

        bool fireball(int& mana, int& targetHP) {
            return use(mana, targetHP, 50, 30);
        }

        bool lightning(int& mana, int& targetHP) {
            return use(mana, targetHP, 35, 20);
        }

        bool heal(int& mana, int& targetHP) {
            return use(mana, targetHP, 40, -20);
        }
        bool iceshards(int& mana, int& targetHP) {
            return use(mana, targetHP, 30, 15);
        }

        bool arcaneMissile(int& mana, int& targetHP) {
            return use(mana, targetHP, 20, 12);
        }

        bool frostbolt(int& mana, int& targetHP) {
            return use(mana, targetHP, 25, 18);
        }

        bool thunderclap(int& mana, int& targetHP) {
            return use(mana, targetHP, 45, 28);
        }

        bool poisonDart(int& mana, int& targetHP) {
            return use(mana, targetHP, 18, 14);
        }

        bool windSlash(int& mana, int& targetHP) {
            return use(mana, targetHP, 22, 16);
        }

        bool earthSpike(int& mana, int& targetHP) {
            return use(mana, targetHP, 32, 24);
        }

        bool shadowBolt(int& mana, int& targetHP) {
            return use(mana, targetHP, 28, 21);
        }

        bool holyLight(int& mana, int& targetHP) {
            return use(mana, targetHP, 38, 27);
        }

        bool flameWave(int& mana, int& targetHP) {
            return use(mana, targetHP, 42, 32);
        }

        bool venomStrike(int& mana, int& targetHP) {
            return use(mana, targetHP, 26, 19);
        }

        bool crystalLance(int& mana, int& targetHP) {
            return use(mana, targetHP, 36, 26);
        }

        bool stormSurge(int& mana, int& targetHP) {
            return use(mana, targetHP, 48, 36);
        }

        bool soulDrain(int& mana, int& targetHP) {
            return use(mana, targetHP, 40, 30);
        }

        bool meteorStrike(int& mana, int& targetHP) {
            return use(mana, targetHP, 60, 45);
        }

        bool regeneration(int& mana, int& targetHP) {
            return use(mana, targetHP, 35, -40);
        }

    private:
        bool use(int& mana, int& targetHP, int manaCost, int damage) {
            if (mana < manaCost) {
                return false;
            }
            mana -= manaCost;
            targetHP -= damage;
            return true;
        }
    };

void prolog(){
    
    cout << "Welcome to the game!\n";
    cout << "You can choose a character and perform attacks.\n";
};
void vyber(){
    cout << "Choose a character:\n";
    cout << "1. Human\n";
    cout << "2. Wizard\n";
    cout << "3. Elf\n";
    cout << "Enter your choice (1-3): ";
    int choice = 0;
    if (!(cin >> choice)) {
        cout << "Invalid choice\n";
        return;
    }

    switch (choice) {
        default:
            cout << "Invalid choice\n";
            break;
        case 1: {
            H human;
            cout << "Character: Human\n";
            cout << "HP: " << human.HP << "\n";
            cout << "Mana: " << human.mana << "\n";
            break;
        }
        case 2: {
            W wizard;
            cout << "Character: Wizard\n";
            cout << "HP: " << wizard.HP << "\n";
            cout << "Mana: " << wizard.mana << "\n";
            break;
        }
        case 3: {
            E elf;
            cout << "Character: Elf\n";
            cout << "HP: " << elf.HP << "\n";
            cout << "Mana: " << elf.mana << "\n";
            break;
        }
    }
}


int main() {
    vyber();
    prolog();

    return 0;
}
