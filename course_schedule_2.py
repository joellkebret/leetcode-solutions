from collections import defaultdict, deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # n courses 0-indexed
        # prereqs tell us that index-1 must be taken before index-0

        adj = defaultdict(list)
        indegrees = [0] * numCourses

        # Turn the edge list into a adjacency list (remember its directed)
        for a,b in prerequisites:
            # prereq -> course, edge is one way
            adj[b].append(a)
            # count incoming edges for each course
            indegrees[a] +=1
        
        q = deque([])
        res = []

        # Then initalize the q with the courses that have no prereqs
        for i in range(numCourses):
            if indegrees[i] == 0:
                q.append(i)

        # now simulate bfs over this
        while q:
            # take a course once no prereqs
            course = q.popleft()
            res.append(course)

            # remove this course as a prereq from the other classes
            for neighbour in adj[course]:
                indegrees[neighbour] -=1

                # if we can take the class now add it to the q
                if indegrees[neighbour] == 0:
                    q.append(neighbour)

        # only return our result if every course was taken
        return res if len(res) == numCourses else []
