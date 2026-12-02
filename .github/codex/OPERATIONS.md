# GitHub Actions 自律開発の運用

既存のChatGPTタスクは `main` に直接反映する運用だった。移行後は停止し、同時に有効化しない。既存のGitHub Pagesのブランチ公開とNetlifyの自動ビルド停止を維持する。Actionsは自動マージやデプロイを行わない。正式公開はレビュー後の手動判断とする。

## はじめて使う

1. セットアップPRの差分と Checks を確認し、承認できればマージする。GitHubの **Actions → Kazumi Codex development → Run workflow** でブランチを `main` にして、`run_ai` をオフのまま実行する。このモードはAPIキーを使わず、序章とモバイル回帰テストを実行する。
2. API利用を承認した場合だけ、専用のOpenAI APIプロジェクトとキーを用意する。モデルへのアクセスと、プロジェクトの利用監視や組織の利用上限を確認する。GitHubの **Settings → Environments → New environment** で `kazumi-codex` を作り、対象を `main` に制限する。Environment secrets に **OPENAI_API_KEY** を登録する。対応している場合は手動検証中に承認者を設定する。キーはチャット、コード、実行入力、PR本文に貼らない。
3. **Settings → Actions → General → Workflow permissions** で **Allow GitHub Actions to create and approve pull requests** を許可する。組織ポリシーが制限している場合は管理者に依頼する。自動承認を行う処理は設定していない。
4. **Settings → Secrets and variables → Actions → Variables** で `KAZUMI_CODEX_ENABLED` を `true` にする。Actionsで `run_ai` をオンにして一度だけ手動実行する。実行結果、モデルの使用量、テスト、ドラフトPR、ジャーナルを確認する。
5. 定期実行を承認するときだけ同じ Variables に `KAZUMI_CODEX_SCHEDULED=true` を追加する。UTC毎時17分のうち3時間間隔で起動する。Actionsの混雑で遅れる場合がある。レビュー待ちの自動PRがある回はAPIを使わず見送る。

## スマートフォンでの確認

GitHubをブラウザで開き、**Actions → Kazumi Codex development** を選ぶ。詳細画面にチェック、失敗ジョブ、生成されたドラフトへのリンクが表示される。見つからないメニューはブラウザのデスクトップ表示を使う。PRは **Pull requests** から開き、Files changed と Checks を確認する。正式反映は人がPRを承認してマージする。Netlifyでの公開を別途承認した場合は、担当者が無料枠と公開条件を確認してから実行する。

## 制限と費用の目安

- 公式OpenAI Codex Actionを固定コミットで使用し、APIを使うジョブはリポジトリ読み取り専用。APIキーは公式Actionのプロキシ経由で固定のOpenAI Responses APIに送られる。補助プロキシは同じランナー内で一時起動する。
- APIは1回の実行で最大8リクエスト、入力JSONは1送信64 KB、出力は1送信4,096トークン以下。クライアントのコンテキスト設定は16,384トークン、Codexステップは12分。出力上限は合計32,768トークン。入力のバイト上限は厳密な請求トークン数とは異なる。画像・ホスト型ツールを開発用途の対象に含めない。
- 例として100万トークンあたり入力0.75ドル、出力4.50ドル、各リクエストが入力16,384・出力4,096トークンとすると、8回で約0.25ドル。3時間ごとにすべて実行される月240回なら約60ドル。実際の請求はモデル単価、入力・出力量、料金体系で変わる。手動の検証モードはOpenAI API利用ゼロ。GitHub Actionsの利用条件とOpenAIの最新料金は有効化前に確認する。[OpenAI API料金](https://openai.com/api/pricing/)

## 中断、再開、緊急停止

- 同じワークフローは同時実行しない。古いタスクの共有ロックが残っている回も見送る。PRの提出前に最新の `main` と検証対象が一致することを確認する。
- 実行結果は `automation/development-journal` ブランチへ履歴付きで記録する。次回はその状態と最新の開発記録を読み、最新の `main` からやり直す。未検証差分は適用しない。生成後に検証で停止した差分はActionsのArtifactsから7日間確認できる。ドラフト作成前に止まった場合は、実行ログと候補ブランチを確認する。強制キャンセルでジャーナル書き込みまで止まった場合は Actions の履歴を確認する。
- 緊急停止は **Actions → 実行中の該当Run → Cancel workflow**。続けて `KAZUMI_CODEX_ENABLED` と `KAZUMI_CODEX_SCHEDULED` を削除するか `false` にする。即時にAPIキーの使用を止める必要がある場合はOpenAI側で当該キーを失効する。必要に応じてワークフロー自体も **Disable workflow** で停止する。
