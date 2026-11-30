Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

# Alpha-Beta Pruning Algorithm

print("Name: Charan S")
print("USN: 1WN24CS070")
print("ALPHA-BETA PRUNING ALGORITHM")

def alpha_beta(depth, node, maximizing, values, alpha, beta):

    # Leaf node condition
    if depth == 3:
        return values[node]

    if maximizing:
        best = float('-inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
...                              False, values, alpha, beta)
... 
...             best = max(best, val)
...             alpha = max(alpha, best)
... 
...             # Pruning condition
...             if beta <= alpha:
...                 break
... 
...         return best
... 
...     else:
...         best = float('inf')
... 
...         for i in range(2):
...             val = alpha_beta(depth + 1, node * 2 + i,
...                              True, values, alpha, beta)
... 
...             best = min(best, val)
...             beta = min(beta, best)
... 
...             # Pruning condition
...             if beta <= alpha:
...                 break
... 
...         return best
... 
... 
... # Leaf node values
... values = [3, 5, 6, 9, 1, 2, 0, -1]
... 
... # Initial alpha and beta
... alpha = float('-inf')
... beta = float('inf')
... 
... result = alpha_beta(0, 0, True, values, alpha, beta)
... 
... print("\nLeaf Node Values:", values)
... print("Best Optimal Value:", result)
