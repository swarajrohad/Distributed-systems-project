#include <iostream>
#include <vector>
using namespace std;

struct Process {
    int id;
    bool active;
};

vector<Process> ring;
int n;
int messageCount = 0;

// Get next active process in ring
int nextActive(int index) {
    int i = (index + 1) % n;
    while (!ring[i].active) {
        i = (i + 1) % n;
    }
    return i;
}

// Chang-Roberts Election
int startElection(int start) {
    int current = start;
    int max_id = ring[start].id;

    cout << "\nElection started by Process " << max_id << endl;

    do {
        int next = nextActive(current);
        messageCount++;

        cout << "Process " << ring[next].id << " received ID " << max_id << endl;

        if (ring[next].id > max_id) {
            max_id = ring[next].id;
            cout << "Updated max ID to " << max_id << endl;
        }

        current = next;

    } while (current != start);

    cout << "\nLeader Elected: " << max_id << endl;
    cout << "Total Messages: " << messageCount << endl;

    return max_id;
}

// Display ring
void display() {
    cout << "\nRing Status:\n";
    for (int i = 0; i < n; i++) {
        cout << "P" << i << "(" << ring[i].id << ") - "
             << (ring[i].active ? "Active" : "Failed") << endl;
    }
}

int main() {
    cout << "Enter number of processes: ";
    cin >> n;

    ring.resize(n);

    cout << "Enter process IDs:\n";
    for (int i = 0; i < n; i++) {
        cin >> ring[i].id;
        ring[i].active = true;
    }

    int choice;

    do {
        cout << "\n--- MENU ---\n";
        cout << "1. Display Ring\n";
        cout << "2. Start Election\n";
        cout << "3. Fail a Process\n";
        cout << "4. Recover a Process\n";
        cout << "5. Exit\n";
        cout << "Enter choice: ";
        cin >> choice;

        if (choice == 1) {
            display();
        }
        else if (choice == 2) {
            int start;
            cout << "Enter index to start election: ";
            cin >> start;

            if (!ring[start].active) {
                cout << "Process is failed. Choose another.\n";
            } else {
                messageCount = 0;
                startElection(start);
            }
        }
        else if (choice == 3) {
            int p;
            cout << "Enter process index to fail: ";
            cin >> p;
            ring[p].active = false;
            cout << "Process " << ring[p].id << " failed.\n";
        }
        else if (choice == 4) {
            int p;
            cout << "Enter process index to recover: ";
            cin >> p;
            ring[p].active = true;
            cout << "Process " << ring[p].id << " recovered.\n";
        }

    } while (choice != 5);

    return 0;
}
