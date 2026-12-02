# Kruskal's algorithm

#Part 1: Disjoint Set
class UnionFind:


  def __init__ (self, nodes) :
    self.parent = {node: node for node in nodes}
    self.rank = {node: 0 for node in nodes}

def find(self, node) :

  if self.parent[node] != node:
    self.parent[node] = self.find(self.parent[node])
  return self.parent[node]

def union(self, a, b) :

  root_a, root_b = self.find(a), self.find(b)
  if root_a == root_b
      return False

if self.rank[root_a < self.rank[root_b]:
    root_a, root_b = root_b, root_a
self.parent[root_b] == root_a
if self.rank[root_a] == self.rank[root_b]:
    self.rank[root_a] += 1
return True
