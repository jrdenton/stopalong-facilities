#!/usr/bin/env python3
"""Validate facilities.json for StopAlong. Usage:
  python3 validate.py            # check only (exit 1 on errors)
  python3 validate.py --bump     # check, then add 1 to version and set updatedAt to now (UTC)
"""
import json,re,sys,math,datetime,os
HERE=os.path.dirname(os.path.abspath(__file__))
PATH=os.path.join(HERE,'facilities.json')
OPERATORS={'moto','roadchef','welcome-break','extra','applegreen','gridserve','westmorland','ionity','tesla','other'}
TYPES={'motorway-services','trunk-services','forecourt','rapid-hub'}
FACS=('toilets','coffee','food','shops')
STATES={'confirmed','likely','unknown'}
BRAND_TYPES={'coffee','food','shop','fuel','other'}
ACC=('disabledToilets','changingPlaces','radarKey','babyChanging')
def hav(a,b,c,d):
    R=6371000;la1,lo1,la2,lo2=map(math.radians,(a,b,c,d))
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*R*math.asin(math.sqrt(h))
def main():
    errs=[];warns=[]
    try: doc=json.load(open(PATH,encoding='utf8'))
    except Exception as e: print('INVALID JSON:',e);return 1
    for k in('schemaVersion','version','updatedAt','attribution','records'):
        if k not in doc: errs.append(f'top-level key missing: {k}')
    if not isinstance(doc.get('version'),int): errs.append('version must be an integer')
    if not re.match(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$',str(doc.get('updatedAt'))): errs.append('updatedAt must look like 2026-12-06T12:00:00Z')
    if 'ODbL' not in json.dumps(doc.get('attribution',{})): errs.append('attribution must mention OpenStreetMap ODbL')
    ids=set();recs=doc.get('records',[])
    for r in recs:
        i=r.get('id','?');e=lambda m:errs.append(f'{i}: {m}')
        if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*$',str(i)): e('id must be a lowercase slug')
        if i in ids: e('duplicate id')
        ids.add(i)
        for k in('name','operator','type','location','latitude','longitude','facilities','facilityStates','open24h','sourceNotes','lastChecked'):
            if k not in r: e(f'missing field {k}')
        if r.get('operator') not in OPERATORS: e(f'operator {r.get("operator")} not in {sorted(OPERATORS)}')
        if r.get('type') not in TYPES: e(f'type {r.get("type")} not in {sorted(TYPES)}')
        la,lo=r.get('latitude'),r.get('longitude')
        if not(isinstance(la,(int,float)) and isinstance(lo,(int,float)) and 49.8<=la<=60.9 and -8.7<=lo<=1.8): e('latitude/longitude outside the UK')
        loc=r.get('location',{})
        for k in('road','junction','town'):
            if not isinstance(loc.get(k,''),str): e(f'location.{k} must be text')
        fa,fs=r.get('facilities',{}),r.get('facilityStates',{})
        for k in FACS:
            v,s=fa.get(k,'MISSING'),fs.get(k)
            if v=='MISSING' or v not in(True,False,None): e(f'facilities.{k} must be true, false or null'); continue
            if s not in STATES: e(f'facilityStates.{k} must be confirmed, likely or unknown'); continue
            if v is None and s!='unknown': e(f'{k}: null must have state unknown')
            if v is not None and s=='unknown': e(f'{k}: a true/false value needs state confirmed or likely')
            if v is False and s=='confirmed': e(f'{k}: false can only be likely (absence is never certain)')
        if r.get('type')=='motorway-services':
            for k in('toilets','coffee','food'):
                if fa.get(k) is not True or fs.get(k)!='confirmed': e(f'motorway service area must have {k} true/confirmed (DfT Circular 02/2013)')
        if r.get('open24h') not in(True,False,None): e('open24h must be true, false or null')
        for b in r.get('brands',[]):
            if not b.get('name') or b.get('type') not in BRAND_TYPES: e(f'bad brand entry {b}')
        for c in r.get('chargers',[]):
            if not isinstance(c.get('ocmId'),int) or not c.get('operator'): e(f'bad charger entry {c}')
        if not re.match(r'^\d{4}-\d\d-\d\d$',str(r.get('lastChecked'))): e('lastChecked must be YYYY-MM-DD')
        for k in ACC:
            if r.get('accessibility',{}).get(k) not in(True,False,None): e(f'accessibility.{k} must be true/false/null')
        if not str(r.get('sourceNotes','')).strip(): e('sourceNotes is empty')
    for n,a in enumerate(recs):
        for b in recs[:n]:
            if hav(a['latitude'],a['longitude'],b['latitude'],b['longitude'])<40: warns.append(f"{a['id']} and {b['id']} are within 40 m: duplicate?")
    for w in warns: print('warning:',w)
    for x in errs: print('ERROR:',x)
    print(f'{len(recs)} records, version {doc.get("version")}, {len(errs)} errors, {len(warns)} warnings')
    if errs: return 1
    if '--bump' in sys.argv:
        doc['version']+=1;doc['updatedAt']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        json.dump(doc,open(PATH,'w',encoding='utf8'),indent=1,ensure_ascii=False);open(PATH,'a').write('\n')
        print('bumped to version',doc['version'],doc['updatedAt'])
    return 0
sys.exit(main())
