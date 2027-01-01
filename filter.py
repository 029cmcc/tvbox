import json
import urllib.request
import os
from datetime import datetime, timezone, timedelta

# ==========================
# 源 1：秒播（原接口）→ ts.json
# ==========================
SOURCE_1 = "https://9280.kstore.vip/aiwex.json"
RENAME_MAP_1 = {
    "Douban": "豆瓣┃推荐",
    "Wexconfig": "配置┃中心",
    "AiNewMuOu": "木偶┃4K",
    "AiNewDuoDuo": "多多┃4K",
    "花卷": "花卷┃4K",
    "玩偶": "玩偶┃4K",
    "AiNewGuanYing": "观影┃4K",
    "AiQwMkv": "七味┃4K",
    "AiNewPianKu": "盘库┃4K",
    "AiNewHuBan": "虎斑┃4K",
    "AiNewKuaiYing": "快影┃4K",
    "AiNewLaBi": "蜡笔┃4K",
    "AiNewJuTou": "剧透┃4K",
    "AiNewLibvio": "立播┃4K",
    "原盘": "原盘┃4K",
    "蜗牛": "蜗牛┃4K",
    "AiPan1Me": "盘迷┃4K",
    "AiNewYiDong4K": "移动┃4K",
    "WexAiReBo": "热播┃秒播",
    "WexAiJuZhi": "橘汁┃秒播",
    "WexAiGuaZi": "瓜子┃秒播",
    "WexAiGuLu": "咕噜┃秒播",
    "WexAiDuBoKu": "独播┃秒播",
    "WexAiYueYue": "闪电┃秒播",
    "WexAiWenCai": "文才┃秒播",
    "WexFengYe4K": "小枫┃秒播",
    "賤賤": "贱片┃秒播",
    "WexAiPingGuo": "苹果┃秒播",
    "下饭": "下饭┃秒播",
    "AppV7 | 大师兄": "师兄┃秒播",
    "AppV7 | 粉猪追剧": "粉猪┃秒播",
    "AppV7 | 追剧达人": "追剧┃秒播",
    "AppV7 | 小柚子": "柚子┃秒播",
    "AppV7 | 蒙太奇": "太奇┃秒播",
    "AppV7 | 小黄人": "黄人┃秒播",
    "WexAiYiYs": "伊影┃秒播",
    "WexHanXiaoQuan": "韩剧┃秒播",
}
KEYS_1 = [
    "Douban",
    "Wexconfig",
    "AiNewMuOu",
    "AiNewDuoDuo",
    "花卷",
    "玩偶",
    "AiNewGuanYing",
    "AiQwMkv",
    "AiNewPianKu",
    "AiNewHuBan",
    "AiNewKuaiYing",
    "AiNewLaBi",
    "AiNewJuTou",
    "AiNewLibvio",
    "原盘",
    "蜗牛",
    "AiPan1Me",
    "AiNewYiDong4K",
    "WexAiReBo",
    "WexAiJuZhi",
    "WexAiGuaZi",
    "WexAiGuLu",
    "WexAiDuBoKu",
    "WexAiYueYue",
    "WexAiWenCai",
    "WexFengYe4K",
    "賤賤",
    "WexAiPingGuo",
    "下饭",
    "AppV7 | 大师兄",
    "AppV7 | 粉猪追剧",
    "AppV7 | 追剧达人",
    "AppV7 | 小柚子",
    "AppV7 | 蒙太奇",
    "AppV7 | 小黄人",
    "WexAiYiYs",
    "WexHanXiaoQuan",
]
OUTPUT_1 = "ts.json"

# ==========================
# 源 2：6800 fish.json（网盘/4K/APP/影视）→ fish.json
# ==========================
SOURCE_2 = "https://6800.kstore.vip/fish.json"
RENAME_MAP_2 = {
    "Douban": "片单┆精选",
    "FishConfig": "设置┆中心",
    "Wogg": "玩偶┆网盘",
    "FishMuou": "木偶┆网盘",
    "FishDuoduo": "多多┆网盘",
    "Fishhuajuan": "花卷┆网盘",
    "KZN": "指南┆网盘",
    "Yidong4K": "移动┆网盘",
    "FishHuban": "虎斑┆网盘",
    "Fishshayang": "傻样┆网盘",
    "Fishgege": "八零┆网盘",
    "ShuangXing": "双星┆网盘",
    "Libvio": "立播┆网盘",
    "DianYingYunJi": "云集┆网盘",
    "yezi": "椰子┆4K",
    "youzitv": "青柚┆4K",
    "qingyundu": "云帆┆4K",
    "bl": "摆烂┆4K",
    "jz": "煮雪┆4K",
    "hy": "棠梨┆4K",
    "KaiFan": "开饭┆4K",
    "XieHui": "歇会┆4K",
    "shangtou": "上头┆4K",
    "LaiChuang": "赖床┆4K",
    "xiaozuo": "等风┆4K",
    "KanJu": "流映┆4K",
    "夜猫": "夜猫┆4K",
    "长泽": "长泽┆4K",
    "拼图": "拼图┆4K",
    "云岫": "云岫┆4K",
    "泡沫": "泡沫┆4K",
    "Rebo": "热播┆APP",
    "huahuo": "花火┆APP",
    "tanju": "寻影┆APP",
    "竹隐": "竹隐┆APP",
    "玉阶": "玉阶┆APP",
    "香篆": "香篆┆APP",
    "疏影": "疏影┆APP",
    "南枝": "南枝┆APP",
    "沐辞": "沐辞┆APP",
    "Wwys": "糯米┆影视",
    "CZ": "厂长┆影视",
    "wencai": "文才┆影视",
    "TvDy": "天堂┆影视",
    "SaoHuo": "骚火┆影视",
    "Duboku": "独播┆影视",
    "Guazi": "瓜子┆影视",
    "fishhxq": "韩圈┆影视",
    "Kan360": "三六┆影视",
}
KEYS_2 = list(RENAME_MAP_2.keys())
OUTPUT_2 = "fish.json"


# ==========================
# 保存 JSON（原子写入）
# ==========================
def save_json(file, data):
    tmp = file + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, file)


# ==========================
# 获取源接口
# ==========================
def fetch_source(url):
    print()
    print("====================")
    print("正在获取接口:")
    print(url)
    print("====================")
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        text = response.read().decode("utf-8-sig")
        return json.loads(text)


# ==========================
# 按给定 key 列表生成站点数组
# ==========================
def build_sites(source_sites, keys, rename_map):
    site_by_key = {s.get("key"): s for s in source_sites}
    result = []
    missing = []
    for key in keys:
        site = site_by_key.get(key)
        if not site:
            missing.append(key)
            continue
        new_site = site.copy()
        if key in rename_map:
            new_site["name"] = rename_map[key]
        result.append(new_site)
    return result, missing


# ==========================
# 处理单个源并输出
# ==========================
def process(url, keys, rename_map, output_file, label):
    data = fetch_source(url)
    source_sites = data.get("sites", [])
    if not source_sites:
        raise Exception(f"{label} 源接口没有 sites 数据")

    sites, missing = build_sites(source_sites, keys, rename_map)
    if len(sites) == 0:
        raise Exception(f"{label} 没有匹配到任何站点，未生成文件")

    out = data.copy()
    out["sites"] = sites
    save_json(output_file, out)

    print()
    print(f"---- [{label}] {output_file} ----")
    print(f"站点数量: {len(sites)}")
    if missing:
        print("⚠️ 源接口缺少以下 key:")
        for k in missing:
            print("   -", k)
    for i, s in enumerate(sites, 1):
        print(f"{i:02d}. {s.get('name','')} [{s.get('key','')}]")


# ==========================
# 主程序
# ==========================
def main():
    start_time = datetime.now()

    process(SOURCE_1, KEYS_1, RENAME_MAP_1, OUTPUT_1, "纯秒播")
    process(SOURCE_2, KEYS_2, RENAME_MAP_2, OUTPUT_2, "网盘4K")

    end_time = datetime.now(timezone(timedelta(hours=8)))
    print()
    print("====================")
    print("同步完成")
    print("耗时:", str(datetime.now() - start_time))
    print("时间:", end_time.strftime("%Y-%m-%d %H:%M:%S"))
    print("====================")


if __name__ == "__main__":
    main()
