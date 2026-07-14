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

## 未同梱のカスタム部品データ

次の部品は、使用しているカスタムシンボルまたはフットプリントの元ライブラリをリポジトリに含めていません。

| 参照番号 | 部品 | 未同梱のデータ |
| --- | --- | --- |
| `PS1` | `URB4805YMD-15WR3` | シンボル `URB4805YMD-15WR3:URB4805YMD-15WR3`、フットプリント `0_myparts:CONV_URB4805YMD-15WR3` |
| `U1` | `2SJ380` | シンボル `0_myparts:2sj380`、フットプリント `0_myparts:2SJ380` |
| `U2` | `AP7375-33SA-7` | シンボル `AP7375-33SA:AP7375-33SA-7`、フットプリント `0_myparts:AP7375-33SA-7_DIO` |
| `U3` | `OKI-78SR-5_1.5-W36-C` | シンボル `M78AR05-1:OKI-78SR-5_1.5-W36-C` |
| `D3` | `CUHS20F60` | フットプリント `0_myparts:DIODE_US2H_TOS` |
| `J1` | `ML250S1BYF4P` | フットプリント `0_myparts:ML250S1BYF4P` |
| `J2`～`J5` | E-CON 4ピンコネクタ | フットプリント `0_myparts:E-CON 4pin` |
| `SW1` | `OS102011MS2QN1` | フットプリント `0_myparts:SPDT_OS102011_CNK` |

回路図には使用済みシンボル、PCBには使用済みフットプリントが埋め込まれているため、設計内容の閲覧は可能です。部品を新規配置したりライブラリから更新したりする場合は、対応するライブラリを別途用意してください。


## ライセンス

このリポジトリにはLICENSEを付与していません。ソースコード、回路図、PCB設計および製造データについて、第三者への複製・改変・再配布などの利用許諾を明示的には与えていません。
