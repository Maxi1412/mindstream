"""Optional daily discovery. YouTube metadata only; never downloads media."""
import os,json,re,urllib.parse,urllib.request,datetime,pathlib
KEY=os.environ['YOUTUBE_API_KEY']; ROOT=pathlib.Path(__file__).resolve().parents[1]
# These are search topics, not a claim that every result is reliable. Approved creators only.
TOPICS={'Psychology':'TED-Ed psychology brain','Science':'TED-Ed science','Learning':'TED-Ed learning','History':'TED-Ed history','Finance':'TED-Ed economics','Philosophy':'TED-Ed philosophy','Technology':'TED-Ed technology'}
CHANNEL='UCsooa4yRKGN_zEE8iknghZA' # TED-Ed channel ID; verify by channels.list before use

def api(method,**args):
    url='https://www.googleapis.com/youtube/v3/'+method+'?'+urllib.parse.urlencode(dict(args,key=KEY))
    try:
        with urllib.request.urlopen(url,timeout=30) as r:return json.load(r)
    except Exception as e:raise RuntimeError('YouTube API request failed; existing catalog unchanged') from None

def seconds(s):
    m=re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',s)
    if not m:return 0
    h,mn,sec=map(lambda x:int(x or 0),m.groups());return h*3600+mn*60+sec

channel=api('channels',part='snippet',id=CHANNEL).get('items',[])
if not channel or channel[0]['snippet']['title']!='TED-Ed':raise RuntimeError('Source channel validation failed')
ids={}
for topic,query in TOPICS.items():
    result=api('search',part='snippet',type='video',channelId=CHANNEL,q=query,maxResults=15,videoEmbeddable='true',videoSyndicated='true',relevanceLanguage='en')
    for entry in result.get('items',[]):ids.setdefault(entry['id']['videoId'],topic)
output=[];ordered=list(ids)
for i in range(0,len(ordered),50):
    for v in api('videos',part='snippet,contentDetails,status',id=','.join(ordered[i:i+50])).get('items',[]):
        s=v['snippet'];duration=seconds(v['contentDetails']['duration'])
        if s['channelId']!=CHANNEL or not v['status'].get('embeddable') or v['status'].get('privacyStatus')!='public' or not 30<=duration<=900 or v['contentDetails'].get('regionRestriction') or s.get('liveBroadcastContent')!='none':continue
        output.append(dict(yt=v['id'],title=s['title'],creator=s['channelTitle'],topic=ids[v['id']],seconds=duration,desc='Discover this educational lesson from TED-Ed. Open the original source for its full description.',retrievedAt=datetime.datetime.now(datetime.timezone.utc).isoformat()))
if not output:raise RuntimeError('No eligible results; existing catalog unchanged')
(ROOT/'catalog.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
print(f'Refreshed {len(output)} eligible public videos')
