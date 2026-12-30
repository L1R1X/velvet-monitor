# -*- coding: utf-8 -*-
"""Velvet: весь товар кроме одежды/книг"""
import re
BLACK = ["スウェット","パンツ","パーカー","Tシャツ","シャツ","創刊","書籍","義援金","ドライＴ","ドライパーカー","パーツ単品"]
PAT = re.compile("|".join(map(re.escape, BLACK)))
def is_accessory(name): return bool(PAT.search(name or ""))
def is_wanted(item):
    name=item.get("name") or item.get("title") or ""
    return not is_accessory(name)
def classify(name): return []
def is_interesting(name): return not is_accessory(name)
