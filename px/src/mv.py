# prints update payloads that push old posts to 24 Jan onwards
import json,glob,datetime as D,sys
d=json.load(open(glob.glob('/tmp/claude-tool-results/*/toolu_01QZ8GW5kHNUZz2SPUmphCi8*.txt')[0]))['data']
d=sorted((x for x in d if x['publicationDate']['dateTime']<'2027-01-12' ),key=lambda x:x['publicationDate']['dateTime'])
H=[0,2,18,21]; a,b=int(sys.argv[1]),int(sys.argv[2])
for k,x in enumerate(d):
    if not a<=k<b: continue
    dt=D.datetime(2027,1,24)+D.timedelta(days=k//4,hours=H[k%4]); y=x['youtubeData']
    print(x['id'],x['uuid'],x['publicationDate']['dateTime'],'->',dt.isoformat())
    print(json.dumps(dict(autoPublish=True,draft=x['draft'],text=x['text'],media=x['media'],providers=[{'network':p['network']} for p in x['providers']],publicationDate=dict(dateTime=dt.isoformat(),timezone='Europe/Madrid'),instagramData=dict(autoPublish=True,type=x['instagramData']['type'],showReelOnFeed=True,isAiGenerated=False),youtubeData=y,tiktokData=dict(privacyOption='PUBLIC_TO_EVERYONE',title=x['tiktokData']['title'],isAigc=False)),ensure_ascii=False,separators=(',',':')))
print(len(d))
