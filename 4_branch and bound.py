#include <iostream>
#include <algorithm>
using namespace std;

// Structure for item
struct Item {
    int value, weight;
    float ratio;
};

// Function to sort items by value/weight ratio
bool compare(Item a, Item b) {
    return (float)a.value / a.weight > (float)b.value / b.weight;
}

// Function to calculate upper bound (for remaining capacity)
float getBound(int idx, int n, int W, int curWeight, int curValue, Item arr[]) {
    float bound = curValue;
    int totalWeight = curWeight;

    for (int i = idx; i < n && totalWeight < W; i++) {
        if (totalWeight + arr[i].weight <= W) {
            totalWeight += arr[i].weight;
            bound += arr[i].value;
        } else {
            int remain = W - totalWeight;
            bound += arr[i].value * ((float)remain / arr[i].weight);
            break;
        }
    }
    return bound;
}

// Branch and Bound function
int knapsackBB(Item arr[], int n, int W) {
    sort(arr, arr + n, compare); // sort by ratio

    int maxProfit = 0;

    // Try all combinations (like recursion)
    for (int i = 0; i < n; i++) {
        int curWeight = 0, curValue = 0;

        for (int j = i; j < n; j++) {
            if (curWeight + arr[j].weight <= W) {
                curWeight += arr[j].weight;
                curValue += arr[j].value;
            } else {
                float bound = getBound(j, n, W, curWeight, curValue, arr);
                if (bound < maxProfit)
                    break; // prune branch
            }
        }

        if (curValue > maxProfit)
            maxProfit = curValue;
    }

    return maxProfit;
}

int main() {
    int n, W;
    cout << "Enter number of items: ";
    cin >> n;

    Item arr[20];
    for (int i = 0; i < n; i++) {
        cout << "Enter value and weight for item " << i + 1 << ": ";
        cin >> arr[i].value >> arr[i].weight;
        arr[i].ratio = (float)arr[i].value / arr[i].weight;
    }
++
    cout << "Enter capacity of knapsack: ";
    cin >> W;

    int maxProfit = knapsackBB(arr, n, W);
    cout << "\nMaximum total value in knapsack = " << maxProfit << endl;

    return 0;
}
