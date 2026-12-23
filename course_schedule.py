from collections import defaultdict, deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        
        # topological sort, convert prereqs into adjacency list from edge list
        # count indegrees of each node
        indegrees = [0] * numCourses
        adj = defaultdict(list)

        # iterate over prereqs, remember its a directed graph
        for a,b in prerequisites:
            adj[b].append(a)
            indegrees[a] +=1
        
        # run bfs on the the adj list and decrease indegree by 1 
        # start from the courses with 0 indegree
        q = deque([])
        completed = 0

        for course, prereq in enumerate(indegrees):
            if prereq == 0:
                q.append(course)
        
        while q:
            course = q.popleft()
            completed +=1

            for neighbour in adj[course]:
                indegrees[neighbour] -=1
            
                if indegrees[neighbour] == 0:
                    q.append(neighbour)


        return completed == numCourses
