import json,sys
d=json.load(open(sys.argv[1]))['data']; d=[x for x in d if any(p['status']=='PENDING' for p in x['providers'])]; d.sort(key=lambda x:x['publicationDate']['dateTime'])
a,b=int(sys.argv[2]),int(sys.argv[3]); print(len(d))
for x in d[a:b]:
    y=x['youtubeData']; print(x['publicationDate']['dateTime'][5:16],x['id'],x['uuid'],x['media'][0].split('/planner/')[-1],'|',x['text'].replace(" Script Kiddies is on itch.io: free demo in your browser, full game 40% off in the Christmas sale."," <CS>").replace("Comment HACK and I'll send you the free browser demo.","<HK>"),'|',y['title'] if not x['text'].startswith(y['title']) else '=','|',','.join(y['tags']),'|',x['tiktokData'].get('isAigc'),x['tiktokData'].get('title')==y['title'],len(x['media']))
