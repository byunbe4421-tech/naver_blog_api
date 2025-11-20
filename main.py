from fastapi import FastAPI, HTTPException
import requests
import re
import os  # 

# 🔑 네이버 키를 환경변수에서 읽어오기 (코드에 직접 안 적음)
NAVER_CLIENT_ID = os.getenv("NAVER_CLIENT_ID")
NAVER_CLIENT_SECRET = os.getenv("NAVER_CLIENT_SECRET")


# 🔑 네이버 개발자센터에서 쓰고 있는 값으로 바꾸기
NAVER_CLIENT_ID = "sxgfq7Vfw9ga0y05sElM"
NAVER_CLIENT_SECRET = "JUQgM0z2Yu"

SEARCH_URL = "https://openapi.naver.com/v1/search/blog.json"

app = FastAPI()


def clean_title(raw_title: str) -> str:
    """네이버 검색 결과 title에서 <b>태그 제거"""
    return re.sub(r"<.*?>", "", raw_title)


@app.get("/naver-blog-titles")
def naver_blog_titles(keyword: str, limit: int = 10):
    """
    예: /naver-blog-titles?keyword=수성바니쉬&limit=10
    상위 블로그 제목 리스트를 JSON으로 반환
    """
    headers = {
        "X-Naver-Client-Id": NAVER_CLIENT_ID,
        "X-Naver-Client-Secret": NAVER_CLIENT_SECRET,
    }
    params = {
        "query": keyword,
        "display": limit,
        "sort": "sim",
    }

    resp = requests.get(SEARCH_URL, headers=headers, params=params, timeout=5)

    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=resp.text)

    data = resp.json()
    items = data.get("items", [])[:limit]
    titles = [clean_title(item.get("title", "")) for item in items]

    return {
        "keyword": keyword,
        "titles": titles,
    }
