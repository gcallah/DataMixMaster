#!/bin/sh

cd /var/log/

lines=$(ls -t /var/log/ \
| grep .*tasklog.*make_sfa.*log \
| head -1 \
| xargs grep "ERROR")                                                                                                                                         

if [ ! -z "$lines" ]
then
    curl -X POST -H "Authorization: Bearer xoxb-1262926457680-1852727814129-kIX7nOfNFIVmKtd0ewQ8VWMc" \
      -H "Content-Type: application/json" \
      --data '{"channel": "C01QG461G1K", "text":  "'"$lines"'"}' \
      https://hooks.slack.com/services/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
fi
