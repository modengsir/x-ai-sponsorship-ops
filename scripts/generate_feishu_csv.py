#!/usr/bin/env python3
"""Generate a Feishu Base (飞书多维表格) UTF-8 BOM CSV template for X/YouTube AI sponsorship campaigns."""

import argparse
import csv
import os
from datetime import datetime


def build_rows(campaign: str, mode: str, margin: float, currency: str):
    is_profit = mode == "profit"
    sample_net = 400
    sample_client = round(sample_net * (1 + margin / 100)) if is_profit else sample_net

    headers = [
        "商单项目名称",
        "博主昵称",
        "联系微信/飞书号(对外隐藏)" if is_profit else "联系微信/飞书号",
        "主阵地平台",
        "账号主页链接",
        "账号细分垂类(排除Web3/币圈筛查)",
        "当前粉丝量",
        "近30天单条平均曝光",
        "擅长内容形式",
        f"单次参考报价({currency}-到手净价)",
        f"对外提报报价({currency}-含{margin:g}%服务费)" if is_profit else f"对外提报报价({currency}-0抽佣原价)",
        "是否接受置换或佣金",
        "收款方式与灵工平台支持(如京灵/Wise/对公)",
        "代表性商单或爆款链接",
        "推荐人昵称(裂变转介绍选填)",
        "合作规则确认",
        "甲方是否翻牌",
        "测试账号已发",
        "初稿链接",
        "审稿状态",
        "实际发布链接",
        "72h数据截图",
        "结算与支付信息状态",
    ]

    mode_ack = (
        f"已确认数据真实，知晓团长统筹模式（按到手净价结算）"
        if is_profit
        else "已确认数据真实，知晓本次为0抽佣公益撮合"
    )

    sample = [
        campaign,
        "示例博主A（导入后可删除此行）",
        "wxid_demo123",
        "X 中文区",
        "https://x.com/example",
        "AI视频生成/剪辑工具（无Web3/币圈内容）",
        "25000",
        "18000",
        "短推图文; 实测短视频",
        str(sample_net),
        str(sample_client),
        "仅接受纯坑位费",
        "支持国内灵工平台(京灵); Wise; 微信支付宝",
        "https://x.com/example/status/123456",
        "",
        mode_ack,
        "待定",
        "未发",
        "",
        "待初稿",
        "",
        "",
        "未提交支付信息",
    ]
    return [headers, sample]


def main():
    parser = argparse.ArgumentParser(description="生成飞书多维表格商单报名与执行看板 CSV 模板")
    parser.add_argument("--campaign", default="AI商单项目", help="商单名称")
    parser.add_argument("--mode", choices=["profit", "nonprofit"], default="profit", help="profit=抽佣统筹, nonprofit=0抽佣公益")
    parser.add_argument("--margin", type=float, default=15.0, help="盈利模式加价/抽佣百分比，默认 15")
    parser.add_argument("--currency", default="USD", help="默认报价币种，如 USD / RMB / USDT")
    parser.add_argument("--output", default="", help="输出 CSV 文件路径")
    args = parser.parse_args()

    out_path = args.output
    if not out_path:
        date_str = datetime.now().strftime("%Y%m%d")
        safe_name = "".join(c for c in args.campaign if c.isalnum() or c in ("-", "_", " ")).strip().replace(" ", "_") or "campaign"
        out_path = os.path.abspath(f"飞书报名表_{safe_name}_{date_str}.csv")

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    rows = build_rows(args.campaign, args.mode, args.margin, args.currency)

    # UTF-8 with BOM ensures Feishu & Excel open Chinese characters cleanly without mojibake.
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print(f"OK: {out_path}")


if __name__ == "__main__":
    main()
