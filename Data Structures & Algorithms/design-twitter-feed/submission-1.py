class Twitter:

    def __init__(self):
        self.feeds = {}
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.counter = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        self.tweets[userId].append((self.counter,tweetId))
        self.counter -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        result = []
        final = []
        self.follows[userId].add(userId)

        for user in self.follows[userId]:
            result += self.tweets[user]
    
        heapq.heapify(result)

        length = len(result) if len(result) < 10 else 10

        for i in range(length):
            final.append(heapq.heappop(result)[1])

        return final


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
