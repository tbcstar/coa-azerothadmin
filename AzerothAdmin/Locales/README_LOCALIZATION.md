# AzerothAdmin 本地化说明（简体中文版）

本分支只发行**简体中文（zhCN）**一种语言，其他语言的字串文件已全部移除。

## 目录结构

```text
Locales/
├── README_LOCALIZATION.md
└── zhCN/
    ├── zhCN.lua            -- 界面字串（按钮、标签、提示、消息）
    └── strings_zhCN.lua    -- 解析服务器回包用的 Lua 模式（pattern），不是文案
```

## 为什么 zhCN 注册成“默认语言”

升天（Ascension / CoA）客户端的 `GetLocale()` 返回 `enUS`，界面却是中文。AceLocale 按
`GetLocale()` 决定加载哪一份字串表，照常规写法中文表会被直接跳过。所以本构建：

- 只在 `AzerothAdmin.toc` 里加载 `Locales\zhCN\zhCN.lua` 与 `Locales\zhCN\strings_zhCN.lua`；
- 两个文件都用 `NewLocale(<应用名>, "zhCN", true, true)` 注册——`true` 表示“默认表”（无论
  `GetLocale()` 回什么都会用它），第二个 `true` 表示缺键时不弹错误、直接回键名；
- `Core/AzerothAdmin.lua` 的语言下拉框只剩“简体中文”，`SetLanguage` /
  `ChangeLanguage` 固定写 `zhCN`。

## 修改文案

两个 `L["token"] = "文案"` 的写法不要动左边的 token：代码里是按 token 取字符串的。
改右边的中文即可，注意保留 `|cffXXXXXX` / `|r` 颜色码、`%s` / `%d` 占位符与 `(玩家)`
这类和服务器回包对应的文字。

`strings_zhCN.lua` 里是 Lua 模式（例如 `"%|c%x+%|Hitem:(%d+)[^|]*%|h%[(.-)%]%|h%|r"`），
它匹配的是客户端/服务器拼出来的链接文本，**不要翻成中文**，否则解析不上。

## 想重新加回其他语言

1. 从上游（`Dandenas/coa-azerothadmin`）取回对应语言的 `<locale>/<locale>.lua` 与
   `<locale>/strings_<locale>.lua`；
2. 在 `AzerothAdmin.toc` 里把这两行加在 zhCN 之后；
3. 把这两份文件的 `NewLocale` 调用去掉 `true, true`（即 `NewLocale("AzerothAdmin", "deDE")`），
   否则它会抢默认表；
4. 语言下拉框（`Core/AzerothAdmin.lua` 的 `LangDropDownInitialize`）里补回对应条目。
