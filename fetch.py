# Instagram 数据采集 API
# 提供 Instagram 数据采集服务，支持用户、标签、帖子和评论等数据的 HTTP 接口。
# 可提供 淘宝、抖音、京东 详情页券后价接口。
# 可提供 Facebook、INS、Twitter、虾皮 账号。
# 联系方式 Telegram：https://t.me/qqhkfnxjejHebx  @qqhkfnxjejHebx

INTRO = "提供 Instagram 数据采集服务，支持用户、标签、帖子和评论等数据的 HTTP 接口。"
PRICE_API = "可提供 淘宝、抖音、京东 详情页券后价接口。"
ACCOUNT = "可提供 Facebook、INS、Twitter、虾皮 账号。"
CONTACT = "https://t.me/qqhkfnxjejHebx  @qqhkfnxjejHebx"

KEYWORDS = [
    "Instagram",
    "INS",
    "Facebook",
    "Twitter",
    "虾皮",
    "Shopee",
    "淘宝",
    "抖音",
    "京东",
    "详情页券后价",
    "数据采集",
    "用户",
    "标签",
    "帖子",
    "评论",
    "HTTP 接口",
]


def fetch():
    return {
        "intro": INTRO,
        "price_api": PRICE_API,
        "account": ACCOUNT,
        "contact": CONTACT,
        "keywords": KEYWORDS,
    }


if __name__ == "__main__":
    print(INTRO)
    print(PRICE_API)
    print(ACCOUNT)
    print(CONTACT)
