# A471 Linux Baseline

Read-only workstation baseline review of selected Linux kernel settings. No root privileges or package dependencies; no changes to sysctl or files.

```bash
python baseline.py --fixture examples/sysctl.json
python baseline.py --local
python -m unittest discover -s tests -v
```

The fixture is synthetic. A review item indicates deviation from a non-router workstation baseline, not a vulnerability. Namespaces, firewall policy, kernel version and workload may change the appropriate values; forwarding, for example, is necessary on routers. Missing settings are marked unknown.

## Compartmentalization lab design
Separate development, general browsing and security experiments; transfer artifacts only through a deliberate, reviewed boundary. A dedicated disposable lab VM should use synthetic data and isolated networking. Test the isolation by confirming denied inter-VM flows and documented permitted transfers. Qubes OS/Whonix implementation and privacy properties are not tested by this utility; evidence requires a separate controlled platform-specific experiment.

Portfolio: https://crisgtz09.github.io/#proyectos
