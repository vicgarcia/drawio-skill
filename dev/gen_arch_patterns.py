import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *

# a lying cylinder (direction=south) has its constraints in the unrotated frame (layout.md):
# the top side at fraction f is X=0;Y=1-f, the bottom side at f is X=1;Y=1-f
def bus_top(f): return f'entryX=0;entryY={round(1-f,3)};entryDx=0;entryDy=0;'
def bus_bottom(f): return f'exitX=1;exitY={round(1-f,3)};exitDx=0;exitDy=0;'

# page 1: event bus, producers above, consumers below
bus = Doc()
BX, BW = 220, 1000
bus.person('customer', 'Customer', 'web and mobile', 20, 100)
prod = [('orders', 'Orders API', 'Go · REST', 'OrderPlaced'), ('payments', 'Payments', 'Java · Stripe', 'PaymentCaptured'),
        ('inventory', 'Inventory', 'Go · gRPC', 'StockReserved')]
for i, (pid, name, tech, event) in enumerate(prod):
    x = 300 + i * 320
    bus.v(pid, label(name, tech), BOX + colors('service'), x, 100, 200, 60)
    bus.e('pub-' + pid, event, pid, 'bus', style=ASYNC, extra=EX('b') + bus_top((x + 100 - BX) / BW))
bus.e('e-order', 'REST', 'customer', 'orders')
bus.e('e-pay', 'charge', 'orders', 'payments')
bus.e('e-stock', 'reserve', 'payments', 'inventory')
bus.v('bus', label('domain-events', 'Kafka · 12 partitions · 7 days'), QUEUE + colors('queue'), BX, 260, BW, 60)
cons = [('notifier', 'Notifier', 'Python · email and push', 'OrderPlaced'), ('fulfillment', 'Fulfillment', 'Go · warehouse API', 'PaymentCaptured'),
        ('search', 'Search indexer', 'Kotlin · OpenSearch', 'StockReserved'), ('analytics', 'Analytics sink', 'Kafka Connect · S3', 'all events')]
for i, (cid, name, tech, event) in enumerate(cons):
    x = 240 + i * 250
    bus.v(cid, label(name, tech), BOX + colors('service'), x, 420, 200, 60)
    bus.e('sub-' + cid, event, 'bus', cid, style=ASYNC, extra=bus_bottom((x + 100 - BX) / BW) + EN('t'))
legend(bus, 220, 540, ['person', 'service', 'queue'])

# page 2: a monolith with a job queue and workers sharing its database
mono = Doc()
mono.v('prod', title('Production', 'one region · Render'), ZONE, 220, 120, 760, 340)
mono.person('customer', 'Customer', 'web browser', 20, 200)
mono.v('app', label('acme-shop', 'Rails 7 · web and API · Puma'), BOX + colors('service'), 260, 200, 220, 60)
mono.v('db', label('Main DB', 'PostgreSQL 16'), CYL + colors('store'), 640, 185, 160, 90)
mono.v('jobs', label('Job queue', 'Redis · Sidekiq'), QUEUE + colors('queue'), 290, 360, 160, 60)
mono.v('workers', label('Workers', 'Sidekiq · 3 processes · cron'), BOX + colors('service'), 610, 360, 220, 60)
mono.v('email', label('Email provider', 'SMTP · external'), BOX + colors('external') + 'dashed=1;', 1060, 360, 170, 60)
mono.v('stripe', label('Stripe', 'payments API · external'), BOX + colors('external') + 'dashed=1;', 1060, 40, 170, 60)
mono.e('e-web', 'HTTPS', 'customer', 'app', lx=-0.45)
mono.e('e-db', 'SQL', 'app', 'db')
mono.e('e-enqueue', 'enqueue', 'app', 'jobs', style=ASYNC)
mono.e('e-work', 'fetch', 'jobs', 'workers', style=ASYNC, extra='exitX=0.5;exitY=0;exitDx=0;exitDy=0;' + EN('l'))
mono.e('e-wdb', 'SQL', 'workers', 'db', extra=EX('t') + EN('b'))
mono.e('e-mail', 'send', 'workers', 'email', lx=0.62)
mono.e('e-pay', 'charge card', 'app', 'stripe', extra=EX('t') + EN('l'), lx=0.55)
legend(mono, 220, 500, ['person', 'service', 'store', 'queue', 'external'])

# page 3: several services sharing one database, each owning its tables
shared = Doc()
shared.v('gw', label('API Gateway', 'nginx · routes by path'), BOX + colors('network'), 20, 220, 200, 60)
svcs = [('orders', 'Orders', 'Go', 'SQL · orders.*'), ('billing', 'Billing', 'Python', 'SQL · invoices.*'),
        ('reports', 'Reporting job', 'Python · nightly', 'SQL · read only')]
for i, (sid, name, tech, rel) in enumerate(svcs):
    y = 100 + i * 120
    shared.v(sid, label(name, tech), BOX + colors('service'), 340, y, 200, 60)
    if sid != 'reports':
        shared.e('in-' + sid, '/' + sid, 'gw', sid, extra=(EX('t') if i == 0 else EX('r')) + EN('l'))
    shared.e('sql-' + sid, rel, sid, 'db', extra=EX('r') + EN('l', round((y + 30 - 90) / 300, 3)), lx=-0.1)
shared.v('db', label('Shared DB', 'PostgreSQL 16 · one schema per service'), CYL + colors('store'), 720, 90, 200, 300)
shared.v('note', 'Each service writes only its own schema.<br>Reporting reads all of them from a replica.', NOTE, 960, 180, 230, 60)
legend(shared, 20, 440, ['network', 'service', 'store'], edges=('sync',))

save_pages(sys.argv[1], [('event-bus', 'Event bus', bus), ('monolith', 'Monolith with workers', mono), ('shared-db', 'Shared database', shared)])
