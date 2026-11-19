class Twitter:

    def __init__(self):
        self.posts = defaultdict(set)
        self.feeds = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].add((self.time, tweetId))
        self.time+=1
        return

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        for person in self.feeds[userId]:
            feed.extend(self.posts[person])
        feed.extend(self.posts[userId])
        feed.sort(key = lambda x:x[0], reverse=True)
        return [x[1] for x in feed][:10]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.feeds[followerId].add(followeeId)
        return

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.feeds[followerId].discard(followeeId)
        return
        
