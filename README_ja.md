# ISBN Collection Tool（楽天ブックス ISBN 収集ツール）

このツールは **楽天ブックス API を使って大量の ISBN を収集し、CSV に保存する Python ツール**です。

## 主な機能
- 楽天ブックス API（BooksBook Search API）を利用
- 複数ジャンル ID の大量収集
- ページング（1〜100ページ）に対応
- ISBN 重複排除
- CSV 形式で保存

## 使い方

```bash
pip install -r requirements.txt
python isbn_collect.py
```

## 注意
- API キー（applicationId）は**絶対に公開しないこと**
- 取得データの再配布は禁止されている可能性があります

## ライセンス
MIT License
