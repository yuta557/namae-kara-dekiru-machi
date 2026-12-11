# 名前からできるまち

名前と誕生月を入れると、その名前の漢字の意味から、世界にひとつの小さな町が 3D でできあがるウェブアプリです。

- 名前の漢字の意味が、町の **地形・季節・時間・名所** を決めます（例：「海」→ 海辺のまち、「雪」→ 冬のまち、「一」→ 夕やけと一番星）。
- 名前に季節を表す字がなければ、**誕生月** が季節になります。
- 常用漢字・人名用漢字（約 3,000 字）に対応しています。
- 町はドラッグで回転、ピンチ／ホイールで拡大できます。

## 遊び方

`index.html` をブラウザで開くだけで動きます（インターネット接続が必要です。3D 表示に three.js を CDN から読み込みます）。

GitHub Pages を使う場合は、リポジトリの Settings → Pages で `main` ブランチのルートを公開してください。

## 開発の状況

未完成の作品です。町の見た目や名所の作り込みを、少しずつ改良して取り込んでいる途中です。

## 使っているもの

- [three.js](https://threejs.org/) r160（MIT License）— 3D 表示
- Google Fonts — 文字
- 漢字の意味・読みのデータ：[KANJIDIC2](https://www.edrdg.org/wiki/index.php/KANJIDIC_Project)（Electronic Dictionary Research and Development Group、[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)）。このデータをもとに作った漢字と景色の対応表がアプリの中に入っています。アプリの画面下にも出典を表示しています。
