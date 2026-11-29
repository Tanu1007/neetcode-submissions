class Twitter:

    def __init__(self):
        self.tweets = {}
        self.followers = {}
        self.time=1
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.followers or userId not in self.followers[userId]:
            self.followers[userId]=[userId]
        if userId not in self.tweets:
            self.tweets[userId] = []
        
        heap = self.tweets[userId]
        if len(heap)<10:
            heapq.heappush(heap,(self.time,tweetId))
        else:
            heapq.heappop(heap)
            heapq.heappush(heap,(self.time,tweetId))
        # print(heap)
        # print(self.tweets)
        self.time+=1
        # 3 : 1,35  6,40   10 44  11 45
        # 5 : 2,36  3 37  4 38  5 39  7 41  8 42  9 43
        

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.followers:
            return []
        newsFeed = []
        # 1,10  3,30
        # print(self.followers[userId])
        for fol in self.followers[userId]:
            heap = self.tweets.get(fol, [])

            for time, tweet in heap:
                if len(newsFeed) < 10:
                    heapq.heappush(newsFeed, (time, tweet))
                elif time > newsFeed[0][0]:
                    heapq.heapreplace(newsFeed, (time, tweet))

        # print(newsFeed)
        return [tweet for time, tweet in sorted(newsFeed, reverse=True)]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followers:
            self.followers[followerId]=[followerId]
        if followeeId not in self.followers[followerId]:
            self.followers[followerId].append(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            if followerId in self.followers:
                if followeeId in self.followers[followerId]:
                    self.followers[followerId].remove(followeeId)
        
