'''def numDecodings(s):
    if not s:
        return 0

    dp = [0 for x in range(len(s) + 1)]

    # base case initialization
    dp[0] = 1
    dp[1] = 0 if s[0] == "0" else 1  # (1)

    for i in range(2, len(s) + 1):
        # One step jump
        if 0 < int(s[i - 1:i]) <= 9:  # (2)
            dp[i] += dp[i - 1]
        # Two step jump
        if 10 <= int(s[i - 2:i]) <= 26:  # (3)
            dp[i] += dp[i - 2]
    return dp[len(s)]

num = '2*'
res = 0
for i in range(1,10):
    res+=numDecodings(num.replace('*',str(i)))
print(res)
'''


def find(x, a, vis, root):
    if vis[x]:
        return root[x]

    vis[x] = 1
    root[x] = x
    root[x] = find(a[x], a, vis, root)
    return root[x]


'''# Function to convert directed graph into tree
def Graph_To_Tree(a, n):
    # Vis array to check if an index is visited or not
    # root[] array is to store parent of each vertex
    vis = [0] * n
    root = [0] * n

    # Find parent of each parent
    for i in range(n):
        find(a[i], a, vis, root)

    # par stores the root of the resulting tree
    par = -1
    for i in range(n):
        if i == a[i]:
            par = i

    # If no self loop exists
    if par == -1:
        for i in range(n):

            # Make vertex in a cycle as root of the tree
            if i == find(a[i], a, vis, root):
                par = i
                a[i] = i
                break

    # Remove all cycles
    for i in range(n):
        if i == find(a[i], a, vis, root):
            a[i] = par

    # Print the resulting array
    for i in range(n):
        print(a[i], end=" ")


# Driver Code
if __name__ == "__main__":
    a = [6, 6, 0, 1, 4, 3, 3, 4, 0]
    n = len(a)

    # Function call
    Graph_To_Tree(a, n'''






depen = [[2,1],[3,1],[4,1],[1,5]]
n = 5
k = 2
res = 0
val = 1
while(val<=n):
    count = 0
    for i in depen:
        if i[1] == val:
            count+=1
    x = 0
    if count%k > 0:
        x = 1
    res += (count//k) + x
    val+=1
print(res+1)