def pick(jobs, available, remaining):
    if not available:
        return None
    eligible = [j for j in jobs if j['cost'] >= 0 and isinstance(j['cost'], int) and j['cost'] <= remaining and j['state'] == 'queued']
    return min(eligible, key=lambda j: j['priority'])['id'] if eligible else None