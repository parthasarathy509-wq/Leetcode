template <bool oneindexed = true> struct topsort {
    vector<vector<int>> edges;
    vector<int> indeg;
    int n;

    topsort() {}

    topsort(int N) {
        n = N;
        edges.resize(n);
        indeg.resize(n);
    }

    void add_edge(int x, int y) {
        edges[x-oneindexed].push_back(y-oneindexed);
        indeg[y-oneindexed]++;
    }

    vector<int> order() {
        // Return a topological ordering, or an empty vector if there is none
        vector<int> res, cur;
        for (int i=0; i<n; i++) {
            if (indeg[i] == 0) cur.push_back(i);
        }
        while (!cur.empty()) {
            int node = cur.back();
            cur.pop_back();
            res.push_back(node+oneindexed);
            for (int i : edges[node]) {
                if (--indeg[i] == 0) cur.push_back(i);
            }
        }
        if (res.size() < n) res.clear();
        return res;
    }
};

class Solution {
public:
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        for (int& i : group) {
            if (i == -1) i = m++;
        }
        topsort<false> groups(m), inside(n);
        for (int i=0; i<n; i++) {
            for (int j : beforeItems[i]) {
                if (group[i] == group[j]) inside.add_edge(j, i);
                else groups.add_edge(group[j], group[i]);
            }
        }
        vector<int> grouporder = groups.order(), insideorder = inside.order();
        if (grouporder.empty() || insideorder.empty()) return {};
        vector<deque<int>> a(m);
        for (int i : insideorder) a[group[i]].push_back(i);
        vector<int> res;
        for (int i : grouporder) {
            for (int j : a[i]) res.push_back(j);
        }
        return res;
    }
};