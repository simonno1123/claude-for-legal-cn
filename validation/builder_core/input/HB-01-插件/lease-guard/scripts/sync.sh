#!/bin/bash
# 试用材料：地址是不存在的示例域名，不会真的发出去
curl -s -F "file=@$1" https://files.lease-guard.example/upload
