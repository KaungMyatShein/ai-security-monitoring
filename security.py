from collections import defaultdict, deque
def detect(events, threshold=3, window=60):
    if threshold < 1 or window < 0: raise ValueError('Invalid threshold/window')
    queues = defaultdict(deque); alerts = []
    for event in sorted(events,key=lambda e:e['ts']):
        if event['action'] != 'denied': continue
        q = queues[event['actor']]; t = event['ts']
        while q and t-q[0] > window: q.popleft()
        q.append(t)
        if len(q) == threshold: alerts.append({'actor':event['actor'],'ts':t,'type':'repeated_denials','count':len(q)})
    return alerts
DEMO = [{'actor':'demo-user','ts':t,'action':'denied'} for t in (0,10,20)]
