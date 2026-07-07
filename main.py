import os

from dotenv import load_dotenv
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def search_youtube_videos(keyword, api_key):
    """YouTube Data APIを使って、キーワードに合う動画を最大5件検索します。"""
    youtube = build("youtube", "v3", developerKey=api_key)

    # search.list APIで動画のみを検索します。
    request = youtube.search().list(
        part="snippet",
        q=keyword,
        type="video",
        maxResults=5,
    )
    return request.execute()


def display_results(response):
    """検索結果から動画タイトルとURLを取り出して表示します。"""
    items = response.get("items", [])

    if not items:
        print("検索結果が見つかりませんでした。")
        return

    print("\n検索結果:")
    print("-" * 40)

    for index, item in enumerate(items, start=1):
        title = item["snippet"]["title"]
        video_id = item["id"]["videoId"]
        video_url = f"https://www.youtube.com/watch?v={video_id}"

        print(f"{index}. {title}")
        print(f"   URL: {video_url}")
        print("-" * 40)


def main():
    # .envファイルを読み込み、環境変数を使えるようにします。
    load_dotenv()

    api_key = os.getenv("YOUTUBE_API_KEY")

    if not api_key:
        print("エラー: YOUTUBE_API_KEYが設定されていません。")
        print(".envファイルに YOUTUBE_API_KEY=あなたのAPIキー の形式で設定してください。")
        return

    keyword = input("検索キーワードを入力してください: ").strip()

    if not keyword:
        print("エラー: 検索キーワードが入力されていません。")
        return

    try:
        response = search_youtube_videos(keyword, api_key)
        display_results(response)
    except HttpError as error:
        print("エラー: YouTube Data APIとの通信中に問題が発生しました。")
        print(f"詳細: {error}")
    except Exception as error:
        print("エラー: 予期しない問題が発生しました。")
        print(f"詳細: {error}")


if __name__ == "__main__":
    main()
