---
url: https://zwg7fofd40z.feishu.cn/wiki/NoNUwsDFHigORvkCEdscNcD4nPd
title: "飞书云文档"
captured_at: "2026-04-25T05:22:01.302Z"
---

# 飞书云文档

​

: {​

"PermissionRequest": \[​

{​

"matcher": "",​

"hooks": \[​

{​

"type": "command",​

"command": "osascript -e 'display notification \\"Claude需要你做选择了\\" with title \\"权限请求\\"'; afplay /System/Library/Sounds/Glass.aiff"​

}​

\]​

}​

\],​

"Stop": \[​

{​

"matcher": "",​

"hooks": \[​

{​

"type": "command",​

"command": "pkill -9 -f 'Glass' 2>/dev/null; afplay /System/Library/Sounds/Frog.aiff",​

"timeout": 10​

}​

\]​

}​

\]​

}​

​

​

•

复制上方代码,打开Claude code​

•

找到电脑里的用户根目录/.claude/settings.json文件,右键按住option复制文件路径(.Claude是隐藏文件夹,显示隐藏文件夹快捷键command+shift+.)(电脑根目录快捷键command+shift+H)​

•

在文本框输入:“将这个hooks代码\[粘贴上方的代码\] 写入到\[setting.json的文件路径\],并且检查代码格式”​

•

完成,测试​

•

修改提示音和文字,直接编辑setting.json修改文字和提示音文件目录即可​

​