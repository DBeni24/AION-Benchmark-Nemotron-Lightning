from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from datetime import datetime


def summarize(rows, month, vat=0.27):
    if rows is None:
        raise ValueError('rows must not be None')
    if vat < 0:
        raise ValueError('vat must be non-negative')
    vat_decimal = Decimal(str(vat))
    try:
        datetime.strptime(month, '%Y-%m')
    except (ValueError, TypeError):
        raise ValueError('month must be in YYYY-MM format')
    result = {}
    seen_ids = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError('row must be a dict')
        required_keys = {'id', 'timestamp', 'provider', 'net_huf', 'status'}
        if not required_keys.issubset(row.keys()):
            raise ValueError('row missing required keys')
        row_id = row['id']
        timestamp = row['timestamp']
        provider = row['provider']
        net_huf = row['net_huf']
        status = row['status']
        if row_id is None:
            raise ValueError('id must not be None')
        if not isinstance(provider, str) or not provider:
            raise ValueError('provider must be a non-empty string')
        if status not in ('success', 'failed', 'cancelled'):
            raise ValueError('invalid status')
        if row_id in seen_ids:
            continue
        seen_ids.add(row_id)
        if status == 'cancelled':
            continue
        try:
            ts_date = datetime.strptime(timestamp, '%Y-%m-%d')
        except (ValueError, TypeError):
            raise ValueError('invalid timestamp format')
        if ts_date.strftime('%Y-%m') != month:
            continue
        try:
            net_decimal = Decimal(str(net_huf))
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError('net_huf must be convertible to Decimal')
        if net_decimal < 0:
            raise ValueError('net_huf must be non-negative')
        gross = net_decimal * (Decimal('1') + vat_decimal)
        if provider in result:
            result[provider] = result[provider] + gross
        else:
            result[provider] = gross
    for provider in result:
        result[provider] = result[provider].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    return result