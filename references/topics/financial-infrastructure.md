# Financial Infrastructure

Identify feed guarantees, ordering, clock assumptions, hot paths and deterministic replay requirements.

## Candidate starting points

- [FIX Protocol](https://www.fixtrading.org/standards/) covers electronic financial messaging standards.
- [ITCH](https://www.nasdaqtrader.com/Trader.aspx?id=DPSpecs) covers market data message family.
- [OUCH](https://www.nasdaqtrader.com/Trader.aspx?id=DPSpecs) covers order entry message family.
- [Chronicle Queue](https://github.com/OpenHFT/Chronicle-Queue) covers persistent low-latency message queue.
- [QuestDB](https://questdb.com/) covers time-series database.
- [PTP](https://standards.ieee.org/ieee/1588/6825/) covers precision time synchronization protocol.

## Acceptance evidence

Verify sequence gaps, snapshot recovery, timestamp precision, and tail jitter. Confirm version, license, deployments, and measured capacity from current sources when applicable.
