def route(task, providers):
    private = task.get('private', False)
    vision = task.get('vision', False)
    max_cost = task.get('max_cost', float('inf'))
    min_quality = task.get('min_quality', 0)
    eligible = []
    for p in providers:
        if not p.get('enabled', True):
            continue
        if private and p.get('local', False):
            continue
        if vision and not p.get('vision', False):
            continue
        cost = p.get('cost', float('inf'))
        quality = p.get('quality', -1)
        free_left = p.get('free_left', 0)
        if cost > max_cost:
            continue
        if quality < min_quality:
            continue
        if free_left <= 0:
            continue
        eligible.append(p)
    if not eligible:
        return None
    eligible.sort(key=lambda p: (p['cost'], -p['quality'], p['name']))
    return eligible[0]['name']