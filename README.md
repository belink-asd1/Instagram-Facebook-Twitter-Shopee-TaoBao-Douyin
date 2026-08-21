# Instagram 数据采集 API

提供 Instagram 数据采集服务，支持用户、标签、帖子和评论等数据的 HTTP 接口。

---

## 接口列表

| 接口 | 说明 |
|------|------|
| `/api/instagram/search` | 关键词返回列表信息 - 为你推荐（P0 第一屏，不足一屏采集全部） |
| `/api/instagram/account/search` | 关键词返回列表信息 - 账号（P0 第一屏，不足一屏采集全部） |
| `/api/instagram/place/search` | 关键词返回列表信息 - 地点（P1 第一屏，不足一屏采集全部） |
| `/api/instagram/profile` | 商家账号主页信息召回（P0 搜索列表 Top10，不足 10 条采集全部） |
| `/api/instagram/location` | 地点详情（P1 搜索列表 Top10，不足 10 条采集全部） |
| `/api/instagram/user/media` | 推文 List 信息（P2 账号下最近 20 条，不足 20 条采集全部） |
| `/api/instagram/profile/info` | 获取用户个人简介 |
| `/api/instagram/user/story` | 获取用户 Stories |
| `/api/instagram/tag/search` | 搜索标签 / Hashtag |
| `/api/instagram/tag/media` | 获取标签下的帖子列表（top / recent） |
| `/api/instagram/media/detail` | 获取帖子详情 |
| `/api/instagram/media/comments` | 获取帖子评论（一级评论） |
| `/api/instagram/comment/replies` | 获取评论的二级回复 |
| `/api/user/remain` | 查询 key 对应余额 |

---

## 其他接口

可提供 **淘宝**、**抖音**、**京东** 详情页券后价接口。

可提供 **Facebook**、**INS**、**Twitter**、**虾皮** 账号。

---

## 联系方式

Telegram：https://t.me/qqhkfnxjejHebx  @qqhkfnxjejHebx
