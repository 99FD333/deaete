# deaete.jp「出逢えてよかった」引き継ぎメモ

逢坂 透のサイト。Hugo（オリジナルテーマ）で作り、GitHub Pages で公開している。
このファイルは、別のPCや新しい作業相手（Claude など）が続きを始めるためのメモ。

## 公開の仕組み
- リポジトリ: github.com/99FD333/deaete（main ブランチ）
- main に Push すると GitHub Actions（.github/workflows/hugo.yml）が自動でサイトを組み立てて公開する
- パソコンに Hugo を入れる必要はない
- ドメイン deaete.jp はムームードメインで管理。DNS は A レコード4つ（185.199.108〜111.153）と www の CNAME（99fd333.github.io）

## 部屋（content/ の中）
| フォルダ | 部屋の名前 | メニュー |
|---|---|---|
| monogatari/ | 出逢いの物語 | 物語 |
| kotonoha/ | 愛しい瞬間の言の葉 | 言の葉 |
| fukei/ | 心を癒す風景とすべて | 風景 |
| hitobito/ | 忘れることのない人々 | 人々 |
| tsubuyaki/ | つぶやき（写真＋心のままの言葉） | つぶやき |
| profile.md | プロフィール | プロフィール |
| kotozute/ | ことづて（FormSubmit のフォーム） | ことづて |


### 言の葉（kotonoha/NNN/index.md）
- 前付けに category（愛しい人／恋してる時／日々の出逢い／パパになって）と weight（部屋の中の並び順）
- 挿絵は同じフォルダに cover.jpg として置く
- トップページには、開くたびにランダムで6篇が出る

### 物語（monogatari/名前/index.md）
- 挿絵は cover.jpg。区切りは `---`、年月などの小見出しは `###`
- 結びの詩は `<div class="coda">` で囲む

### 風景（fukei/名前/index.md）
- 前付けに area（例: ["京都", "紅葉"]）、cover（一覧に出す写真）、weight（並び順）
- 本文の写真は `{{< photo "2577.jpg" >}}`
- ページ末尾の「訪ねる」枠は前付けの visit（name／map／links）。map は場所の名前か「緯度,経度」で、Googleマップのリンクを自動で作る
- 写真の取り込み: `python3 tools/add_photos.py <写真フォルダ> content/fukei/<名前> 番号 番号 …`
  （長辺1500px・JPEG品質80に縮め、位置情報などの撮影データを消す）
- 元の写真はデスクトップの「deaete写真」フォルダにある（サイトには縮小版だけ）

## 設定（hugo.toml）
- 言の葉のカテゴリ、メニュー、SNS（note / X / Threads / Instagram）、フォームの宛先（FormSubmit の別名）

## 別のPCで続けるとき
1. GitHub Desktop を入れて 99FD333 でサインイン
2. File → Clone repository → deaete を「ドキュメント\GitHub」に
3. Claude デスクトップアプリで、そのフォルダ（と deaete写真）を「フォルダを追加」でつなぐ
4. このメモを読んでもらってから作業を始める
