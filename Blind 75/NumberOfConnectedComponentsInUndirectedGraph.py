# LeetCode 323
# https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/description/
# Graph

def countComponents(n,edges):
    '''
    You are given n number of nodes and a list of edges, you need to return the number of connected components.
    '''
    par = [i for i in range(n)] # This keeps track of parent of every node
    rank = [1] * n # This keeps track of rank(length of component from root node) of every node.
    
    def find(n1): # This function is used for finding parent of a node
        res = n1

        while res != par[res]: # while the parent of res is not res itself, we iterate
            par[res] = par[par[res]] # We set the parent of res to be its grandparent
            res = par[res] # We set res to parent of res
        return res # Return the parent
    
    def union(n1,n2):
        p1,p2 = find(n1),find(n2) # Find the parent of the nodes

        if p1 == p2: # If the parents are same, we don't want to union them and we return 0
            return 0
        
        if rank[p2] > rank[p1]: # We add the node(union) to the longest node(node connected with more nodes)
            par[p1] = p2
            rank[p2] += rank[p1]
        else:
            par[p2] = p1
            rank[p1] += rank[p2]
        return 1 # Since we did union, we return 1
    
    res = n
    for n1,n2 in edges:
        res -= union(n1,n2) # For each of the edge, we either do or don't do union, in that case we subtract the return value from res. res is going to have the number of connected components
    return res # We return res, that is, number of connected components in the graph
n = 5
edges = [[0,1],[1,2],[3,4]]
print(countComponents(n,edges))