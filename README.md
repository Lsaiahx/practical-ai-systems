# Isaiah Chambers-Plair

Grand Rapids, Michigan. I build practical systems that turn messy real-world decisions into repeatable calculations.

Incoming GRCC Pre-Cybersecurity student, Winter 2027. Headed toward a B.S. in Cybersecurity at GVSU.

## Projects

### Delivery-offer scoring workflow

Gross pay on a delivery offer screen hides mileage, time, stop count, shopping workload, and the drive back. I built an AI-assisted workflow that scores offers before I accept them.

- Deducts $0.35 per mile for operating cost
- Accepts only at $1.75 per mile or $19 per hour net
- Counts return deadhead outside my core delivery area
- Weighs stop count and distinct items on shopping orders

`spark_offer_scorer.py` is a small public version of the scoring logic. It contains no private financial data.

### Home Assistant homelab

I administer a Home Assistant setup with more than 20 devices using Docker, YAML and Jinja templates, Linux, networking, and Tailscale for secure remote access. I maintain the automations and troubleshoot device, integration, IP, and firmware problems myself.

### Daily money system

An AI-assisted daily spend number based on balances minus bills, card statement amounts still due, and weekly set-asides. It answers one question clearly: what is actually safe to spend today?

### First local-business project: auto repair customer updates

For independent auto repair shops without a customer-update system, customers could text the shop's AI number over regular SMS and ask about repair progress, work being done, parts status, or pickup timing. Mechanics could speak short progress notes into the shop computer instead of stopping to type. AI would turn the repair-order status and approved voice notes into a clear sentence or short update when the customer asks.

The AI would answer only from shop data, verify the customer against the phone number and repair order, and route price, diagnosis, safety, warranty, or repair-approval questions to a human. It would not diagnose vehicles, set prices, promise completion times, or approve repairs.

## Skills

Linux, networking, Python, shell scripting, Docker, YAML, Home Assistant, Tailscale, PC building, Windows and macOS troubleshooting, customer service, manufacturing quality checks, EV route and charging planning.
