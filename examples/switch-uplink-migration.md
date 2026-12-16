# CHG-DEMO-001 · Switch uplink migration

**Scope:** Move the fictional access switch DEMO-ACCESS-01 uplink from Port 47 to Port 48.

## Before the change

- [ ] Confirm the current uplink is healthy and the destination port is available.
  - Evidence to attach: Timestamped interface status and error counters for Ports 47 and 48.
- [ ] Record the current VLAN and trunk settings.
  - Evidence to attach: Sanitized VLAN membership and trunk settings for the existing uplink.
- [ ] Establish a baseline for gateway reachability and packet loss.
  - Evidence to attach: Timestamped probe results from a fictional client VLAN before the move.

## After the change

- [ ] Confirm the new uplink negotiates at the expected speed and stays up.
  - Evidence to attach: Timestamped link status, speed, and error counters from Port 48.
- [ ] Verify the expected VLANs are present and the old uplink is inactive.
  - Evidence to attach: Post-change trunk status and interface status for both ports.
- [ ] Repeat the baseline reachability probes and compare packet loss.
  - Evidence to attach: Before and after probe results from the same fictional client VLAN.

## Rollback criteria

- Roll back if Port 48 does not come up within 2 minutes of the move.
- Roll back if the client VLAN cannot reach its gateway for 60 consecutive seconds.
- Roll back if packet loss exceeds 1 percent during the 5-minute observation window.
