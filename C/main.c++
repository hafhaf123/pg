#include <iostream>

using namespace std;

int main() {
    class P {
    public:
        int HP = 90;
        int mana = 520;
    };

    class W : public P {
    public:
        int HP = 100;
    };

    int choice;
    cin >> choice;

    switch (choice) {
        default:
            cout << "Invalid choice\n";
            break;
        case 1: {
            P player;
            cout << "HP: " << player.HP << "\n";
            cout << "Mana: " << player.mana << "\n";
            break;
        }
        case 2: {
            W wizard;
            cout << "HP: " << wizard.HP << "\n";
            cout << "Mana: " << wizard.mana << "\n";
            break;
        }
    }
    return 0;
}
