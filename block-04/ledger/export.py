import csv
import io
from decimal import Decimal


def to_csv(summary):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['provider', 'gross_huf'])
    for provider in sorted(summary.keys()):
        gross = summary[provider]
        writer.writerow([provider, f'{Decimal(gross):.2f}'])
    return output.getvalue()