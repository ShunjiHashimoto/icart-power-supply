#!/usr/bin/env python3
"""MCP3425で24V電源監視用の分圧電圧を読む簡易スクリプト。

回路の前提:
  +24V -> R2 200k -> ADC Vin+ -> R1 10k -> GND
  Vin- は GND

分圧比は 10k / (200k + 10k) なので、ADC入力電圧を21倍すると
元の+24Vラインの推定電圧になる。
"""

from __future__ import annotations

import argparse
import fcntl
import os
import sys
import time


I2C_SLAVE = 0x0703
MCP3425_DEFAULT_ADDRESS = 0x68

# MCP342x系の設定:
# bit7 RDY=1で変換開始, bit4 continuous=1, bits3:2 resolution=16bit,
# bits1:0 PGA=x1。x1なら入力範囲は約 +/-2.048V。
MCP3425_CONFIG_16BIT_CONTINUOUS_PGA1 = 0x98

ADC_LSB_VOLT_16BIT_PGA1 = 2.048 / 32768.0
DEFAULT_DIVIDER_RATIO = (200_000.0 + 10_000.0) / 10_000.0


def twos_complement_16bit(value: int) -> int:
    if value & 0x8000:
        return value - 0x10000
    return value


def read_adc_once(device: str, address: int) -> tuple[int, float, int]:
    with os.fdopen(os.open(device, os.O_RDWR), "r+b", buffering=0) as bus:
        fcntl.ioctl(bus, I2C_SLAVE, address)

        # MCP3425はレジスタアドレスを持たないため、設定1バイトだけを書く。
        bus.write(bytes([MCP3425_CONFIG_16BIT_CONTINUOUS_PGA1]))

        # 16bit/15SPSの変換時間は約66.7msなので、少し待ってから読む。
        time.sleep(0.08)

        for _ in range(10):
            data = bus.read(3)
            if len(data) != 3:
                raise OSError(f"read length is {len(data)}, expected 3")

            raw_config = data[2]
            if (raw_config & 0x80) == 0:
                raw = (data[0] << 8) | data[1]
                signed_raw = twos_complement_16bit(raw)
                adc_voltage = signed_raw * ADC_LSB_VOLT_16BIT_PGA1
                return signed_raw, adc_voltage, raw_config

            time.sleep(0.02)

    raise TimeoutError("MCP3425 conversion was not ready")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Read divided +24V voltage with MCP3425 over Raspberry Pi I2C.",
    )
    parser.add_argument("--device", default="/dev/i2c-1", help="I2C device path")
    parser.add_argument(
        "--address",
        type=lambda value: int(value, 0),
        default=MCP3425_DEFAULT_ADDRESS,
        help="I2C address, e.g. 0x68",
    )
    parser.add_argument(
        "--divider-ratio",
        type=float,
        default=DEFAULT_DIVIDER_RATIO,
        help="Original voltage / ADC input voltage. Default: 21.0",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=1.0,
        help="Read interval seconds. Use 0 to read once.",
    )
    args = parser.parse_args()

    while True:
        try:
            raw, adc_voltage, config = read_adc_once(args.device, args.address)
        except FileNotFoundError:
            print(
                f"{args.device} が見つかりません。Raspberry Pi側でI2Cが有効か確認してください。\n"
                "確認手順:\n"
                "  1. sudo raspi-config で Interface Options -> I2C -> Enable\n"
                "  2. sudo reboot\n"
                "  3. ls /dev/i2c-* で /dev/i2c-1 が出ることを確認\n"
                "  4. i2cdetect -y 1 でMCP3425のアドレスを確認",
                file=sys.stderr,
            )
            sys.exit(1)

        input_voltage = adc_voltage * args.divider_ratio

        print(
            f"raw={raw:6d}  "
            f"vin_adc={adc_voltage: .6f} V  "
            f"vin_24v={input_voltage: .3f} V  "
            f"config=0x{config:02X}",
            flush=True,
        )

        if args.interval <= 0:
            break
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
