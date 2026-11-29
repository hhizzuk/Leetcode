"""
#11 Patient Linking: SOLUTION

Pattern:     Union-Find (disjoint set union)
Trigger:     "same group if they share something, directly OR through a chain"
             + "how many groups". Chains of "linked to" are connected components.
Brute force: compare every pair of records for a shared identifier, then flood-fill
             -> O(n^2 * m).
Key insight: map each identifier to the first record that had it. When a later
             record has the same identifier, union the two records. Each union
             of two different groups lowers the patient count by 1.
Invariant:   two records have the same root exactly when a chain of shared
             identifiers connects them.
Complexity:  about O(n * m) time (union-find with path compression is nearly O(1)
             per operation), O(n * m) space for the identifier map.
Also valid:  build a graph (record <-> identifier) and count components with DFS/BFS.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p11_patient_linking import NORMALIZE, TESTS


def count_patients(records):
    parent = list(range(len(records)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path compression (halving)
            x = parent[x]
        return x

    first_owner = {}
    patients = len(records)
    for i, (_, identifiers) in enumerate(records):
        for ident in identifiers:
            if ident not in first_owner:
                first_owner[ident] = i
                continue
            a, b = find(i), find(first_owner[ident])
            if a != b:
                parent[a] = b
                patients -= 1
    return patients


def check(quiet=False):
    return run(count_patients, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
