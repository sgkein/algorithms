#include <iostream>
#include <vector>

using namespace std;

#define rep(i, from, to) for(int i = (from); i < (to); ++i)

void quicksort(vector<int>& arr) {
    int n = arr.size();
    if (n <= 1) return;
    int pivot = arr[n/2];
    vector<int> left, right;
    rep(i, 0, n) {
        if (i == n/2) continue;
        if (arr[i] < pivot) left.push_back(arr[i]);
        else right.push_back(arr[i]);
    }
    quicksort(left);
    quicksort(right);
    arr = left;
    arr.push_back(pivot);
    arr.insert(arr.end(), right.begin(), right.end());
}

int main() {
    int n; cin >> n;
    vector<int> arr(n);
    rep(i, 0, n) cin >> arr[i];
    quicksort(arr);
    rep(i, 0, n) cout << arr[i] << " ";
    cout << endl;

}