# タイルサーバーAPI

FastAPIを使用したタイルデータ配信APIサーバーです。指定された地理範囲とズームレベルのタイルデータをZIPファイルとしてダウンロードできます。

## 機能

- 指定された地理範囲（緯度・経度）のタイルデータを取得
- 複数のズームレベルに対応（0-18）
- タイルデータをZIPファイルとしてダウンロード
- バリデーション機能付き

## 前提条件

- Python 3.8以上
- pip

## セットアップ

### 1. 仮想環境の作成

```bash
# 仮想環境を作成
python -m venv venv

# 仮想環境をアクティベート
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2. 依存関係のインストール

```bash
# FastAPIとその依存関係をインストール
pip install "fastapi[standard]"
```

### 3. タイルデータの配置

`TILE_DIR`に指定されたディレクトリにタイルデータを配置してください。

デフォルトでは `./tiles` ディレクトリが使用されます。タイルデータは以下の構造で配置してください：

```
tiles/
├── {zoom}/
│   ├── {x}/
│   │   ├── {y}.pbf
│   │   └── ...
│   └── ...
└── ...
```

## 実行方法

### 開発サーバーの起動

```bash
# 仮想環境がアクティベートされていることを確認
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# FastAPIサーバーを起動
fastapi run api/server.py
```

サーバーが起動すると、以下のURLでアクセスできます：

- API: http://localhost:8000
- 自動生成ドキュメント: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API エンドポイント

### GET /download_range

指定された地理範囲とズームレベルのタイルデータをZIPファイルとしてダウンロードします。

#### パラメータ

- `lat_min` (float, 必須): 最小緯度 (-85 ～ 85)
- `lat_max` (float, 必須): 最大緯度 (-85 ～ 85)
- `lon_min` (float, 必須): 最小経度 (-180 ～ 180)
- `lon_max` (float, 必須): 最大経度 (-180 ～ 180)
- `z_min` (int, オプション): 最小ズームレベル (デフォルト: 10, 範囲: 0-18)
- `z_max` (int, オプション): 最大ズームレベル (デフォルト: 14, 範囲: 0-18)

#### 使用例

```bash
# 東京周辺のタイルデータをダウンロード
curl "http://localhost:8000/download_range?lat_min=35.5&lat_max=35.8&lon_min=139.5&lon_max=139.8&z_min=10&z_max=14" -o tiles.zip
```

## 設定

### タイルディレクトリの変更

`api/server.py` の `TILE_DIR` 変数を変更することで、タイルデータのディレクトリを変更できます：

```python
TILE_DIR = "./your_tiles_directory"
```

## 開発

### コードの構造

```
tileserve/
├── api/
│   └── server.py      # FastAPIアプリケーション
├── tiles/             # タイルデータディレクトリ
├── venv/              # 仮想環境
└── README.md          # このファイル
```

### 依存関係

- FastAPI: Webフレームワーク
- uvicorn: ASGIサーバー（FastAPI[standard]に含まれる）

## トラブルシューティング

### よくある問題

1. **仮想環境がアクティベートされていない**
   ```bash
   # 仮想環境をアクティベート
   venv\Scripts\activate  # Windows
   ```

2. **依存関係がインストールされていない**
   ```bash
   pip install "fastapi[standard]"
   ```

3. **タイルデータが見つからない**
   - `TILE_DIR` の設定を確認
   - タイルデータが正しいディレクトリ構造で配置されているか確認

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。
