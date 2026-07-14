# i-Cart Power Supply

i-Cart用電源基板のKiCad設計データです。24 V入力から、ロボット内で使用する電源系統を生成・分配します。

## 開発環境

- KiCad 8.0.1
- Python 3（MCP3425の電圧確認スクリプト用）

## ファイル構成

- `icart-PowerSupply.kicad_pro`: KiCadプロジェクト設定
- `icart-PowerSupply.kicad_sch`: 回路図
- `icart-PowerSupply.kicad_pcb`: PCBレイアウト
- `icart_supply_board_gerber.zip`: 確定した製造データ
- `read_mcp3425_voltage.py`: MCP3425で電圧を確認するスクリプト

確定Gerber ZIPのSHA-256は次のとおりです。

```text
3e366a1feececef133e69d05addce1a6449f19a2ebfb18779ec86453122ea6a1  icart_supply_board_gerber.zip
```

## 設計チェック

リポジトリのルートで次のコマンドを実行します。

```bash
kicad-cli pcb drc icart-PowerSupply.kicad_pcb \
  --exit-code-violations \
  --output icart-PowerSupply-drc.rpt

kicad-cli sch erc icart-PowerSupply.kicad_sch \
  --exit-code-violations \
  --output icart-PowerSupply-erc.rpt
```

2026年7月14日時点の結果は次のとおりです。

- PCB DRC: 違反0件、未接続0件、フットプリントエラー0件
- 回路図ERC: エラー0件、警告3件

ERCの警告は、次のカスタムシンボルライブラリが現在のKiCad環境と一致しない、または登録されていないことによるものです。

- `URB4805YMD-15WR3`: ライブラリ未登録
- `AP7375-33SA:AP7375-33SA-7`: ライブラリ内のシンボルとの差異
- `0_myparts:2sj380`: ライブラリ内のシンボルとの差異

回路図には使用済みシンボル、PCBには使用済みフットプリントが埋め込まれているため、設計の閲覧と製造データの確認は可能です。ただし、別環境で部品を新規配置またはライブラリから更新する場合は、対応するライブラリを別途用意してください。

カスタムライブラリの元ファイルは出典・再配布条件を確定できないため、このPublicリポジトリには含めていません。

## ライセンス

このリポジトリにはLICENSEを付与していません。ソースコード、回路図、PCB設計および製造データについて、第三者への複製・改変・再配布などの利用許諾を明示的には与えていません。
