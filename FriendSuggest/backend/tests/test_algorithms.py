import unittest
from app.algorithms import recommend_bfs, recommend_naive

class AlgorithmTests(unittest.TestCase):
    def test_sample_one(self):
        graph={1:{2,3},2:{1,4,5},3:{1,4,6},4:{2,3},5:{2},6:{3}}
        self.assertEqual(recommend_bfs(graph,1)[0],[
            {"user_id":4,"mutual_count":2},
            {"user_id":5,"mutual_count":1},
            {"user_id":6,"mutual_count":1}])

    def test_sample_two_exclusions(self):
        graph={1:{2,3},2:{1,3,4},3:{1,2,4},4:{2,3},5:set()}
        self.assertEqual(recommend_bfs(graph,1)[0],[{"user_id":4,"mutual_count":2}])

    def test_exercise(self):
        graph={1:{2,3},2:{1,4,5},3:{1,5,6},4:{2,7},5:{2,3,7},6:{3,8},7:{4,5},8:{6}}
        self.assertEqual(recommend_bfs(graph,1)[0],[
            {"user_id":5,"mutual_count":2},
            {"user_id":4,"mutual_count":1},
            {"user_id":6,"mutual_count":1}])

    def test_naive_equals_bfs(self):
        graph={1:{2,3},2:{1,4,5},3:{1,4,6},4:{2,3},5:{2},6:{3}}
        self.assertEqual(recommend_naive(graph,1)[0],recommend_bfs(graph,1)[0])

    def test_unknown_user(self):
        with self.assertRaises(KeyError):
            recommend_bfs({1:set()},99)

if __name__ == "__main__":
    unittest.main()
