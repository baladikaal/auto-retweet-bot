import tweepy
import time

# === Masukkan token dari X Developer ===
API_KEY = "Bwjz0taPB0jWWoa0xdPIL8XTz"
API_SECRET = "hIJjKit75QXch2fUNZqjsJhcLVgiSkQ35inavDbLajO1kEAJ3a"
ACCESS_TOKEN = "1916383319685795841-cDToLHY9f69gr2QirOyNBW5TlTbTFF"
ACCESS_SECRET = "0jNdQyvC36JvdJgiZ1MWvMVT8KgDwu6WYxrumXosXtGCt"

# === Masukkan username target yang mau kamu retweet ===
TARGET_USERNAMES = ["Lily_JKT48"]  # tanpa tanda @

# === Autentikasi ===
auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
api = tweepy.API(auth)

def main():
    print("Bot auto-retweet jalan...")
    seen = set()
    while True:
        try:
            for user in TARGET_USERNAMES:
                tweets = api.user_timeline(screen_name=user, count=3, tweet_mode="extended")
                for tweet in tweets:
                    if tweet.id not in seen:
                        api.retweet(tweet.id)
                        print(f"✅ Retweeted: https://x.com/{user}/status/{tweet.id}")
                        seen.add(tweet.id)
            time.sleep(60)  # cek tiap 1 menit
        except Exception as e:
            print("Error main loop:", e)
            time.sleep(30)

if __name__ == "__main__":
    main()
