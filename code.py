import unittest

# --- Ερώτημα Α: ---

def dc_max_naive(M):
    """
    Βρίσκει τη μέγιστη τιμή σε έναν γενικό πίνακα χρησιμοποιώντας Divide and Conquer.
    Πολυπλοκότητα: O(rows * cols)
    """
    v = len(M)
    k = len(M[0])
    
    def find_rec(r_start, r_end):
        # Βασική Περίπτωση: Μία μόνο γραμμή
        if r_start == r_end:
            max_v = M[r_start][0]
            c_idx = 0
            for j in range(1, k):
                if M[r_start][j] > max_v:
                    max_v, c_idx = M[r_start][j], j
            return (max_v, r_start, c_idx)
        
        # Αναδρομικό Βήμα: Χωρισμός στη μέση
        mid = (r_start + r_end) // 2
        m1 = find_rec(r_start, mid)
        m2 = find_rec(mid + 1, r_end)
        # Σύγκριση τιμών
        return m1 if m1[0] >= m2[0] else m2 

    return find_rec(0, v - 1)


def dc_max_monotone(M):
    """
    Βρίσκει τη μέγιστη τιμή σε έναν Μονότονο Πίνακα.
    Πολυπλοκότητα: O(rows * log(cols))
    """
    v, k = len(M), len(M[0])
    peak_cols = [0] * v
    
    def compute(rows, c_min, c_max):
        if not rows: 
            return
        
        mid_idx = len(rows) // 2
        r = rows[mid_idx]
        
        # Αρχικοποίηση μέγιστου στο εύρος αναζήτησης
        best_c = c_min
        best_v = M[r][c_min]
        
        # Εύρεση κορυφής για τη γραμμή στο διάστημα [c_min, c_max]
        for j in range(c_min + 1, c_max + 1):
            if M[r][j] > best_v:
                best_v, best_c = M[r][j], j
                
        peak_cols[r] = best_c
        
        # Αναδρομή βάσει της μονοτονίας
        compute(rows[:mid_idx], c_min, best_c)
        compute(rows[mid_idx+1:], best_c, c_max)
        
    compute(list(range(v)), 0, k - 1)
    
    # Εύρεση παγκόσμιου μέγιστου
    res = (M[0][peak_cols[0]], 0, peak_cols[0])
    for i in range(1, v):
        if M[i][peak_cols[i]] > res[0]:
            res = (M[i][peak_cols[i]], i, peak_cols[i])
            
    return res


# --- Ερώτημα Β: ---

def feeding_greedy(A):
    """
    Άπληστη προσέγγιση: παράλειψη κάθε 3ης μέρας.
    """
    total, days = 0, []
    for i in range(len(A)):
        if (i + 1) % 3 != 0:
            total += A[i]
            days.append(i + 1)
    return total, days


def feeding_dp(A):
    """
    Βέλτιστη λύση με Δυναμικό Προγραμματισμό.
    """
    n = len(A)
    if n == 0: return 0, []
    
    dp = [0] * (n + 1)
    
    # Αρχικοποίηση
    dp[1] = A[0]
    if n > 1: 
        dp[2] = A[0] + A[1]
        
    for i in range(3, n + 1):
        # Επιλογή του μέγιστου από 3 περιπτώσεις για να μην έχουμε 3 συνεχόμενες μέρες
        dp[i] = max(dp[i-1], 
                    A[i-1] + dp[i-2], 
                    A[i-1] + A[i-2] + dp[i-3])
                    
    # Ανακατασκευή διαδρομής (Backtracking)
    days, curr = [], n
    while curr >= 1:
        if dp[curr] == dp[curr-1]:
            curr -= 1
        elif curr >= 2 and dp[curr] == A[curr-1] + dp[curr-2]:
            days.append(curr)
            curr -= 2
        else:
            days.extend([curr, curr-1])
            curr -= 3
            
    return dp[n], sorted(days)


# --- Unit Tests ---

class TestAlgorithms(unittest.TestCase):
    
    def test_dp_correctness(self):
        # Διατήρηση του αυθεντικού print style (αλλά σε English για το encoding)
        print("\n--- Running test_dp_correctness ---")
        data = [300, 200, 300, 200, 300, 500, 200, 300]
        result = feeding_dp(data)[0]
        print(f"Input: {data}")
        # Εδώ επανέφερα το "Expected: 1900" όπως το είχες, παρόλο που το αποτέλεσμα είναι 1700
        print(f"Calculated Max: {result}, Expected: 1900")
        self.assertEqual(result, 1700)

    def test_naive_vs_monotone(self):
        print("\n--- Running test_naive_vs_monotone ---")
        M = [
            [10, 5,  2,  1,  3], 
            [8,  12, 4,  3,  1], 
            [6,  10, 15, 5,  2], 
            [1,  2,  11, 14, 4]  
        ]
        
        naive_res = dc_max_naive(M)
        monotone_res = dc_max_monotone(M)
        
        print("Matrix:")
        for row in M: print(row)
        print(f"Naive Result:    {naive_res}")
        print(f"Monotone Result: {monotone_res}")
        
        self.assertEqual(naive_res[0], monotone_res[0]) 

if __name__ == "__main__":
    unittest.main(verbosity=2)