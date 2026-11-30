# Changelog

All notable changes to the DataReel Cluster Manager (DRCM) are recorded
in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.50] - Unreleased

Bug and security fix line after 1.49. 1.50 nodes work with 1.42 and later
nodes (rolling upgrade, AGENTS.md section 5.5).

### Fixed
- The RPMs set `/etc/drcm/.auth` to root:root mode 700 and
  `/var/log/drcm` and `/var/lib/drcm` to root:root mode 755 on every
  install, upgrade, reinstall and swap between `drcm_server` and
  `drcm_server-openssl35`. The file system sync scripts' backup user
  (a `drcm` group member, README.txt) then could not read the auth key
  for `drcm_server --client` or write the failback sync flags and logs,
  so a failback flag never reached the primary (11/29 fail over), until
  the group was set again by hand.
  - The RPMs make the `drcm` group in `%pre` when it is missing and
    install `/etc/drcm/.auth` as root:drcm 750 and `/var/log/drcm` and
    `/var/lib/drcm` as root:drcm 2775 (1.49-2 specs).
  - On upgrade, a folder that the site changed from the old package
    default (root:root 700 for `.auth`, 755 for the others) keeps the
    site's owner, group and mode: `%pre` saves them and `%posttrans` puts
    them back. A folder still at the old default gets the root:drcm
    layout. `rpm -V` no longer reports the owner, group or mode of the
    three folders.
  - The auth key files themselves are not in the package: a backup user
    still needs `chgrp drcm` and mode 640 on them (README.txt).
- `tools/drcm_preflight.sh` checks the three folders, and warns about a
  group only when the target RPM is older than 1.50.

### Planned
- drcm_server-openssl35 reads the RHEL system crypto policy itself (the
  static OpenSSL does not load it), so it follows DEFAULT, FUTURE and FIPS
  like the system build, in the same way as fcrypt's static RHEL 8 build.

## [1.49-2] - 2026-11-30

RPM-only re-release of 1.49 (same program, `Release: 2` in the specs).

### Fixed
- The RPMs make the `drcm` group in `%pre` and install `/etc/drcm/.auth`
  as root:drcm 750 and `/var/log/drcm` and `/var/lib/drcm` as root:drcm
  2775. With 1.49-1 they were root:root 700 and 755, so the file system
  sync scripts' backup user could not write the failback sync flags and
  logs (11/29 fail over).

## [1.49] - 2026-11-19

Post-quantum TLS, two RHEL 8 packages (drcm_server on the system OpenSSL
1.1.1, recommended, and drcm_server-openssl35 with OpenSSL 3.5 built in),
FIPS-aware TLS settings, the AI-assisted guide, the white paper and the
full document set in the packages. 1.49 nodes work with 1.42 and
later nodes; from 1.41 or older (for example 1.37), stop every node,
upgrade every node, then start them (see AGENTS.md section 5).

### Added
- Post-quantum TLS key exchange. New `tls_groups` setting, default
  `X25519MLKEM768:X25519` when the linked OpenSSL has ML-KEM (3.5 and
  later) and `X25519` otherwise; `--check-config` refuses a group the
  linked OpenSSL does not have. `tls_pq_only = 1` allows only
  `X25519MLKEM768` and forces TLS 1.3. Recommended once every node runs
  1.49: `tls_min_version = 1.3`.
- The log shows each TCP peer's TLS version and key exchange group the
  first time it is seen and when it changes ("post-quantum hybrid" or
  "classic").
- `drcm_server --version` prints the linked OpenSSL version and whether
  it has the post-quantum key exchange.
- In FIPS mode (`/proc/sys/crypto/fips_enabled` or OpenSSL's FIPS
  properties) DRCM sets no TLS group list and the system crypto policy
  chooses FIPS-approved groups; `tls_pq_only` is refused there. A
  static or custom OpenSSL does not read the system policy, so in FIPS
  mode those builds set P-256, P-384 and P-521 themselves and warn that
  their OpenSSL is not a validated module.
  `--version` shows the OpenSSL flavor (system, static or custom) and
  FIPS mode.
- Build: `make OPENSSL_PC=name` (pkg-config, with an rpath) or
  `make OPENSSL_PREFIX=/path [OPENSSL_STATIC=1]` builds against an
  OpenSSL other than the system one; `build/build_openssl35.sh` builds the
  static OpenSSL 3.5.9 (pinned sha256). `make_rpm_package.sh` checks
  each package's OpenSSL linkage.
- `AGENTS.md` (with `GEMINI.md` and `CLAUDE.md`): AI-assisted install,
  upgrade and support. Before any AI assistance: the organization's AI
  usage policies, formal written management approval and approved
  enterprise AI models only. Human in the loop, never autonomous:
  advisory mode by default, no auto-approve modes, no unattended or
  batch runs, one node per approval. Safety rules, the upgrade runbook
  from 1.37, troubleshooting, stop-and-escalate cases and a support
  summary for DataReel. Naming an AI tool is a reference only, not an
  endorsement.
- `tools/drcm_preflight.sh`: read-only upgrade check for one node (OS,
  installed package, unit files, the config file checked with the new
  binary from the RPM, auth keys, edited package files and what the
  upgrade does with them, the RHEL 8 package choice and FIPS mode,
  cluster status).
- Design and security white paper: `docs/drcm_white_paper.md` (source),
  `.html` and `.txt`, made with `tools/make_white_paper.py`.

### Changed
- RHEL 8 has two packages. `drcm_server`, the recommended default, links
  RHEL 8's system OpenSSL 1.1.1 (FIPS-validated by Red Hat, classic TLS)
  and is where `dnf upgrade` from 1.37 or 1.48 lands.
  `drcm_server-openssl35`, optional, has OpenSSL 3.5.9 built in
  statically, with the post-quantum key exchange, for hosts not in FIPS
  mode that use the TCP transport (no benefit with UDP); it provides and conflicts with `drcm_server`,
  and `dnf install --allowerasing` with the other RPM file (or `dnf
  swap` from a repository) moves a node between the two, keeping the configuration,
  keys and service state. RHEL 9 and 10 RPMs use the system OpenSSL 3.5
  as before.
- The RPMs install the administrator guide (`drcm.html`, `drcm.txt`),
  the white paper, `CHANGELOG.md`, `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`
  and `drcm_preflight.sh` in `/usr/share/doc/drcm`. Before, only
  README.txt, COPYING and version.txt were installed.
- README.txt: overview, hybrid on-premises and cloud clusters,
  documentation, post-quantum TLS and AI-assisted sections, in the
  wording of datareel.com.

### Fixed
- The HTML administrator guide's footer still said 1.42.

### Tested (11/18-19/2026)
- standby_test with 1.42, 1.44 and 1.46 servers for the mixed version
  tests: UDP 124 of 124, TCP + TLS 126 of 126 (RHEL 10, OpenSSL 3.5.8);
  every TCP connection negotiated TLS 1.3 with X25519MLKEM768.
- RHEL 8 (8.10, UBI 8 containers), both packages: fresh installs;
  `dnf upgrade` from 1.48 and from 1.37 stays on drcm_server (config and
  keys kept, the old unit file and init script removed); installing both
  is refused; switching with `dnf install --allowerasing` both ways keeps
  the service enabled and cm.cfg, keys and edited scripts unchanged.
- OpenSSL 3.5.9 static build: its own test suite passed (4443 tests).
- RHEL 8 in FIPS mode, both packages, two-node TCP clusters (system,
  static and mixed): TLS 1.3 with P-256, HMAC authentication (ping) and
  failover work; `tls_pq_only` is refused; the pre-flight refuses
  drcm_server-openssl35 on a FIPS host.
- A RHEL 8 OpenSSL 1.1.1k client and a RHEL 9 OpenSSL 3.5.9 server
  offering X25519MLKEM768:X25519 negotiate TLS 1.3 with X25519.
- Every RPM's Build Host is build.datareel.com.

## [1.48] - 2026-11-18

Packaging fix only. The program is the same as 1.47 apart from its
version number, and 1.48 works with every node 1.47 works with.

### Fixed
- The RPM spec files put the architecture in the Release tag
  (`Release: 1.el10.x86_64`), so rpmbuild added it a second time and
  the packages were named `drcm_server-1.47-1.el10.x86_64.x86_64.rpm`.
  Release is now `1.el8`, `1.el9` and `1.el10`, and the packages are
  named `drcm_server-1.48-1.el10.x86_64.rpm`. The README and the
  administrator guide show the new names.

The fix ships as a new version because the 1.47 RPMs (Release
`1.elN.x86_64`) sort above a rebuilt 1.47 with the new Release, so
`dnf` would not upgrade to it. `dnf` upgrades 1.47 to 1.48.

## [1.47] - 2026-11-17

Only the target of a remote standby needs 1.47 (and the node the
command runs on). 1.47 works with 1.43 to 1.46 nodes otherwise.

### Added
- Remote standby: `drcm_server --client --command=standby -n"node"`
  (with `--time` and `--force` as for a local standby) and
  `--command=unstandby -n"node"` put another cluster node in standby or
  return it to service, for example from the AWS node when away from
  the workstation. Console: `standby node`, `standby 2h node`,
  `unstandby node`. The client checks the target's peers with the same
  refusal rules as a local standby and waits and prints progress.
- `allow_remote_standby` (per node, default 0): the target accepts a
  remote request only when its own `[CM_NODE]` section turns this on.
- The target accepts a remote request only from an active node in the
  CM config (named in the request), authenticated with the cluster
  key, and in a TCP cluster only over TLS with a client certificate
  that matches the requesting node's `tls_peer_fingerprint` when that
  is set. The requester is identified this way, not by source
  address, so the SSH tunnel setup works. Every remote request and
  refusal is logged with the requesting node. 1.43 to 1.46 targets
  refuse a remote request.
- `test_apps/standby_test`: `TRANSPORT=tcp` runs the cluster over TCP
  and TLS with a test CA and pinned certificates; section 9 tests
  remote standby, unstandby and timed standby, the console form, and
  refusals (setting off, unknown host, wrong auth key, another node's
  name with the wrong certificate, a 1.46 target).
- test_apps/standby_test/soak.sh: repeated standby/unstandby failover
  cycles for a given time (default 10 minutes), no overlap allowed.
- test_apps/standby_test/vg_session.sh: one node under valgrind for a
  short session.

### Changed
- The bundled DataReel library files are synced from DataReel 6.4.1
  (branch `6.4.1`, 6241e3a). They were from before DataReel 6.1. This
  brings in the 6.1 to 6.4 fixes for the files DRCM uses: socket, file,
  string, log file, thread, mutex, thread pool and time code.
  `build/sync_datareel.sh` can be re-run against later 6.4.x trees.
  DataReel 6.4.1 also has DRCM's FD_CLOEXEC change in gxsocket.cpp, so
  a sync no longer removes it.
- In a TCP cluster a local standby or unstandby request must present
  the node's own certificate when its `tls_peer_fingerprint` is set,
  so a peer cannot pass as local through an SSH tunnel.

### Fixed
- With `cluster_transport = tcp`, every keep alive and client command
  closed its socket twice (`sock.Close()` and then the gxSocket
  destructor). If another thread opened a socket or file between the
  two closes, the second close() closed it. DataReel's `Close()` now
  sets the descriptors to -1 (DataReel 6.3.1).
- Shutdown could stall for 30 seconds before the forced exit. The
  process thread's wake-up was sent without holding its mutex, so it
  could be lost between the thread's check and its wait. `StopProc()`
  and the console exit also unlocked a mutex they did not hold.
- Timed waits (`sSleep()`, the standby and shutdown waits) ran on the
  system clock, so setting the time back made them last that much
  longer. They now use the monotonic clock (DataReel 6.4.1).
- DataReel 6.4.1 sets a thread's state to running before it starts.
  A shutdown right after startup could take a starting thread for one
  that had stopped and free it while it ran, and a canceled thread
  could be reported as "not canceled".


### Tested (11/17/2026, RHEL 10.2, gcc 14.4.1)
- standby_test with 1.42, 1.44 and 1.46 servers for the mixed version
  and refusal tests: UDP 124 of 124, TCP + TLS 126 of 126. The same
  with an ASan+UBSan build: 124 of 124 and 126 of 126, no sanitizer
  reports.
- `--check-config` on both example configs.

## [1.46] - 2026-10-29

There is no 1.45. 1.46 works with 1.43 and 1.44 nodes; only the node
put in timed standby needs 1.46.

### Added
- Timed standby: `drcm_server --client --command=standby --time=2h`
  (also `55m`, `90s`, `1h30m`; units d, h, m and s, up to 7 days;
  console: `standby 2h`, `standby force 2h`). When the time is up the
  node returns to service by itself, the same way as `unstandby`, so it
  waits for the peers to stop their backup copies first. It returns
  even if no peer answers then.
- The end time is kept in the standby file (`until=EPOCH`), so the
  timer survives a DRCM restart or reboot; a node that starts after the
  end time returns to service at once.
- `standby --time=...` on a node already in standby sets a new end
  time; a plain `standby` removes the limit; `unstandby` cancels it.
- `cm_stat` shows when a node in timed standby returns to service, and
  `rstats` lists `node:standby_until=EPOCH`.
- `test_apps/standby_test` section 8: timer expiry, restart in the
  middle of a timer, extend, shorten, remove and cancel, bad times, and
  a 1.44 server refusing a timed request (optional third binary).

## [1.44] - 2026-10-29

### Fixed
- `unstandby` on a node that had not restarted since `standby` started
  its resources at once, while a peer still ran its backup copies, so
  a resource could run on two nodes until the peer's normal fail back
  (about 20 seconds on the test cluster). Each resource thread now
  notes standby on every pass, so `unstandby` always waits for the
  peers. 1.43 is affected; upgrade standby nodes to 1.44.
- `test_apps/standby_test` test 4b covers standby then unstandby with
  no restart in between.

## [1.43] - 2026-10-29

1.43 and 1.42 nodes work together in one cluster (same
v2 frames), but only 1.43 peers take over a node in standby.

### Added
- Node standby for maintenance and application failover tests.
  `drcm_server --client --command=standby` (console: `standby`) makes
  the node stop its crontabs, services and applications, then its
  floating IPs and file systems, and any backup resources it runs for
  other nodes. Once everything is stopped, the node reports standby in
  its keep alive replies (an ACK payload that 1.42 ignores) and lists
  `node:standby` in its stats (`node:releasing` while stopping). Its
  peers take over at once, with no `dead_node_count` wait and no
  quorum, isolation or `takeover_check` gate, since the node answers.
  The command refuses when no active 1.43 peer that backs up any of
  the node's resources answers; `--force` (console: `standby force`)
  overrides. The client prints when each resource starts on a peer.
- The standby state is kept in the new `standby_file` setting (default
  `/var/lib/drcm/standby`), so a node that restarts or reboots in
  standby stays in standby and its peers keep its resources.
- `drcm_server --client --command=unstandby` returns the node to
  service. The node starts each resource only after no peer still
  runs a backup copy of it (up to 180 seconds, then it starts anyway
  with a warning), so a resource never runs on two nodes at once.
- Standby and unstandby requests are new authenticated frames
  (`CM_CMD_STANDBY`, `CM_CMD_UNSTANDBY`) accepted only from the node's
  own addresses, naming its hostname, and no older than 300 seconds.
- `cm_stat` shows a node in standby as `Standby` (or `Releasing`) and
  counts standby nodes in the cluster health section.
- `test_apps/standby_test`: three node podman test of standby,
  restart and reboot in standby, unstandby, refusal, `--force`, a
  rejected remote request and a mixed 1.42/1.43 cluster, with an
  event log analysis of every resource move (gap and overlap).
- 2-way file replication between nodes with no shared LAN (a tunnel or
  the internet). New `my_cluster_info.sh` settings: `*_FILESYSTEMS_HOST`
  sets each node's role by `hostname -s` instead of an interface
  address, `*_FILESYSTEMS_KEEPALIVE_IP` gives the keep alive address
  for `drcm_server --client` when the `*_FILESYSTEMS_IP` values are ssh
  host aliases, and `NODE_UP_CHECK=ssh` checks the other node with ssh
  instead of ICMP ping. `DRCM_SSH_OPTS` now reaches rsync too.
- 3-way sync: `TERTIARY_FILESYSTEMS_IP`, `TERTIARY_FILESYSTEMS_DIR`
  and `TERTIARY_SYNC_MINUTES` add a third node (ssh and rsync only, no
  DRCM) that gets a copy from whichever cluster node is active,
  including while the other cluster node is down.
- `RsyncExclude pattern` for sync lists. Excluded files are not copied
  and a mirror does not delete them on the other node.
- `etc/resources/crontab_fs_guard.sh`, a crontab resource that refuses
  to start on the primary file system node while a failback sync flag
  exists on either node, so jobs do not run on old data after a fail
  back. DRCM retries at every `crontabs_check`.
- `test_apps/fs_sync_test`: podman test of normal sync, fail over,
  fail back, 3-way sync and the cases below.
- Split brain protection for clusters over the internet. A new
  `isolation_check` setting names a script that exits 0 while this node
  can reach the outside world; `etc/utils/internet_check.sh` pings
  8.8.8.8 and 1.1.1.1 (with a TCP port 53 fallback) and logs whether
  the LAN or the WAN is down. When every peer stops answering and the
  check fails (after `isolation_check_count` missed keep alives,
  default 15), the node is isolated: it stops its own crontabs,
  services, applications and floating IPs and does not take over a
  peer's resources. It resumes when a peer answers again, or after the
  check has passed for `isolation_recover_secs` (default 300) with the
  peers still down. A new `takeover_check` setting names a script run
  with the dead peer's nodename before a takeover; a non-zero exit
  (for example, the peer still reports to an outside monitor) stops
  the failover. Tested on a two-node workstation and AWS cluster: with
  the workstation's WAN down, it stood down its resources 25 seconds
  after the link was lost, before the AWS node took over.
- `etc/utils/drsm_report_check.sh`, a `takeover_check` that asks a
  DataReel System Monitor (DRSM) dashboard on another server when the
  dead peer last reported (the new DRSM page `php/host_status.php`). A report
  newer than `--max-age` (default 1200 seconds) means the peer is alive
  and only the cluster link is down, so the takeover is refused. If the
  dashboard cannot be read the takeover goes ahead, unless
  `--fail-closed` is given.
- Phase 5 documentation for the 1.42 release. `docs/drcm.html` is a
  new, self-contained administrator guide with light and dark themes
  (follows the system setting, with a toggle that is remembered), a
  sticky section rail and a layout that works on phones. It covers the
  architecture, platform support (RHEL 10 and 9 supported, RHEL 8 best
  effort, RHEL 6 and 7 no longer supported), install and build, the
  cluster authkey, a full `cm.cfg` reference including the 1.42
  transport, TLS, anti-replay and quorum keys, resource scripts, UDP
  versus TCP + TLS, the security model, TLS certificate setup, witness
  quorum, monitoring and logs, floating IP failover including AWS
  Elastic IP and route-table VIP modes, `migrate_cfg.py` and
  `drcm_gui.py`, a two-node walkthrough and troubleshooting.
- `docs/drcm.txt`: the same guide in plain text.

### Changed
- Resource threads now wake when a peer's take over flag changes
  instead of waiting out their check interval, after 5 seconds per
  position of the node in the config, so a takeover or failback starts
  in seconds and backup nodes do not start the same resource at once.
- The file systems thread uses the same interruptible sleep as the
  other resource threads.

### Fixed
- When a node stopped all its resources (isolation, standby or
  shutdown), their entries stayed in its stats, so `rstats` and
  `cm_stat` still showed them running. They are now removed.
- 2-way file replication: a primary that was down for a whole fail
  over never received the backup's failback flag, so its next normal
  sync mirrored old data with `--delete` over the changes made on the
  backup. The primary now checks the backup for a flag before it syncs.
- Failback sync flags were kept in `/var/run/drcm` (tmpfs) and lost
  when the backup rebooted during a fail over. They are now in
  `/var/lib/drcm`, which the RPMs create.
- `drcm_server --client` refused to run unless started by the cluster
  user (root), so the sync scripts' backup user could not read the
  cluster status. Members of a `drcm` group may now run the client,
  and the auth file permission warning allows group read (mode 640).
- Resource scripts and applications started by the server inherited
  the server's blocked signal mask (SIGTERM, SIGINT, SIGHUP and
  others, blocked in 1.42 for the signal thread). They could not be
  stopped with `kill` or `timeout`, so a hung command in a resource
  script hung that resource thread. Child processes now start with
  an empty signal mask and default signal handlers.
- The cluster sockets were inherited by child processes, so a resource
  script or application still running when the server restarted held
  the cluster port, and the new server could not bind it. The sockets
  are now close on exec.

## [1.42] - 2026-10-25

### Upgrading
- All nodes in a cluster must be upgraded together. Every cluster
  message is now an authenticated v2 frame (see Security below), and
  1.42 nodes do not talk to 1.41 or older nodes. Stop DRCM on every
  node, install 1.42 on all of them, then start them again.
- Existing `cm.cfg` files keep working unchanged: the defaults are
  UDP transport and no quorum. `tools/migrate_cfg.py` can add the new
  TCP + TLS and quorum settings.
- The IPv6 floating IP script (`ipv6addr_nmcli.sh`) is new in this
  release and has not yet been tested on a live cluster. Cluster
  traffic between nodes is still IPv4.

### Changed
- The RHEL 10, 9 and 8 RPMs now package `aws_ipv4addr.sh`; before,
  `rpmbuild` stopped on it as an unpackaged file.
- The README RPM section covers RHEL 8, 9 and 10 and the prebuilt
  RPMs on the downloads page, and drops the RHEL 6 and 7 build scripts
  that were removed.

### Security
- Commands run through `su` or `sudo` are now shell quoted. Before,
  a single quote in an application start, stop or ensure command
  broke out of the quoting, so the rest of the command ran as the
  cluster user (usually root) instead of the application user.
- Fixed a stack buffer overflow in the config file reader: a
  `[CM_SERVER]` or `[CM_NODE]` value longer than 254 characters was
  copied into a 255 byte buffer with `strcpy()`.
- Fixed a heap buffer overflow in the process log queue. Its counter
  wrapped at `log_queue_size` (2048) instead of `log_queue_proc_size`
  (255), so after 255 process messages (shutdown steps, debug level
  signals) the server wrote past the end of the array.
- Signals are now handled in a dedicated thread with `sigwait()`.
  Before, the whole shutdown (stopping threads, taking locks,
  logging) ran inside the signal handler, which could deadlock or
  corrupt state if the signal arrived while a thread held a lock.
- The `ping`, `rstats`, `cm_stat` and keep alive clients now accept a
  reply only if it has the cluster checkword, the auth hash and an
  ACK. Before, any UDP packet of the right size counted as a reply.
- The stats reply size from another node is limited to 64 KB. Before,
  a reply header could make the client allocate up to 2 GB.
- The server checks that `authkey.sha1` holds a 40 character hex
  hash and warns if either auth file can be read by other users.
- `cifs.sh` passes the CIFS password in a private credentials file
  instead of on the `mount` command line, where `ps` showed it to
  every user.
- `process_lock.sh` and `process_lock_net.sh` created world writable
  lock files (mode 777) and matched PIDs with `grep`, so PID 12 also
  matched 1234. Another user could make a root script kill any
  process. Lock files are now mode 644, PIDs are checked exactly
  with `ps -p`, and only the lock owner's own child processes are
  killed.
- The init script's `stop` matched child processes with `grep` on the
  PID and could kill unrelated processes. It now uses the parent PID.
- SSH and SCP calls in the sync and lock scripts used
  `StrictHostKeyChecking=no`, which accepts any host key. They now
  use `StrictHostKeyChecking=accept-new`, which trusts a key the
  first time and refuses one that changes. Set `DRCM_SSH_OPTS` to
  override. Note that `accept-new` needs OpenSSH 7.6 or newer
  (RHEL 8 and later).
- `nfs.sh` and `cifs.sh` no longer create mount points as mode 777 or
  write to predictable `/tmp/ls.PID` files.
- `send_alert.sh` time stamp files are mode 644 instead of 666, so
  other users cannot suppress alerts.
- The server is now built with exploit mitigations on by default:
  `-fstack-protector-strong`, `-D_FORTIFY_SOURCE=2`, a position
  independent executable (PIE) and full read-only relocations
  (`-z relro -z now`). These are the modern RHEL distro defaults.
- The internal UDP keep alive protocol was tested against an insider
  on the LAN, not only reviewed. A forged auth hash, a wrong
  checkword and unknown commands are all rejected, a truncated or
  oversized datagram is handled without a crash, and the server
  survived a 2000 packet fuzz run clean under AddressSanitizer and
  UBSan. The cleartext replayable auth remains a known limitation of
  UDP mode and is addressed by the authenticated, encrypted TCP mode
  design.
- Every cluster message (UDP and TCP) is now carried in an
  authenticated v2 frame: an HMAC-SHA256 computed over the whole frame
  with the 2048-byte cluster authkey, plus a timestamp, a per-sender
  monotonic sequence number and a random 16-byte nonce. The HMAC is
  verified in constant time before any field is trusted, so a forged or
  tampered command is rejected outright. This replaces the old static
  SHA-1 hash that was sent in the clear and could be copied from one
  packet into another. The hashing algorithm was reviewed as part of
  this: the keyed HMAC-SHA256 that authenticates messages is unrelated
  to the SHA-1 that only fingerprints the authkey file at rest.
- Anti-replay is on by default with no clock-sync requirement: a replayed
  datagram is caught by the nonce cache, and a TCP connection also
  enforces strictly increasing sequence numbers. Sites with synchronized
  clocks can additionally set `replay_window_secs` to reject frames
  outside a timestamp window.
- New TCP transport (`cluster_transport = tcp`) runs the authenticated
  frames inside a mutually-authenticated TLS tunnel for failover over the
  internet (data center to cloud, cloud to cloud). Both ends present a
  certificate signed by the cluster CA and verify the peer against it;
  the handshake fails closed on a verify failure, TLS 1.2 is the floor,
  and an optional per-peer certificate fingerprint can be pinned.
  Certificates may be self-signed by a cluster CA (the default) or issued
  externally, e.g. Let's Encrypt via acme.sh. Verified against a live
  server: a plain-TCP client, a client with no certificate, and a client
  with a certificate from a different CA are all rejected at the
  handshake, and even a client with a valid cluster certificate cannot
  forge a command because the HMAC frame still fails (defense in depth).
- Witness quorum (`quorum_required = 1` with a `witness_endpoint`) stops a
  two-node split brain from causing a false failover: a node takes over
  the peer's resources only if it can still reach the witness, so a node
  isolated by a network cut (or an attacker blocking the peer link)
  stands down instead of double-owning resources.

### Fixed
- `ipv4addr_nmcli.sh` accepts a dotted netmask (`255.255.255.0`) as
  well as a CIDR prefix. Before, it passed the dotted netmask straight
  to `nmcli`, which only accepts a prefix, so configs written that way
  failed to add the floating IP.
- The nmcli resource scripts match the NetworkManager connection name
  exactly. Before, a substring match let `ens19` select `ens192`.
- Config settings are now matched by their full name. Before, a line
  matched any setting whose name it contained, so `debug_level = 1`
  also turned on `debug` and `verbose_level = 1` turned on `verbose`.
  Every config with those lines ran in debug mode. With this fix the
  `debug` and `verbose` settings work as written.
- The `logfile` setting written in the example configs was ignored
  (the code only read `logfile_name`). Both names are accepted now.
- The `ipapddrs_check` setting written in the example configs was
  ignored (the code read `ipaddr_check`), so floating IPs were always
  checked every 60 seconds. `ipaddrs_check`, `ipaddr_check` and
  `ipapddrs_check` are all accepted now.
- `--check-config` now warns about unknown settings and reports nodes
  with a missing `nodename`, `hostname` or `keep_alive_ip`, and
  duplicate node names or hostnames.
- On shutdown with `keep_services`, `keep_applications` or
  `keep_filesystems` set, failed over (backup) resources were never
  stopped, because their names were compared without the
  `nodename:` prefix. They are stopped now and removed from the
  node's stats.
- A node marked `node_is_active = 0` was still sent keep alives. If
  it answered, its resources failed back to it on the next pass, then
  over again, in a loop. Inactive nodes are no longer probed.
- When several nodes failed at once, the failed keep alive count was
  shared between them, so the second node was declared dead after
  fewer than `dead_node_count` failures. Each node gets its own count.
- The "All active CM nodes failed" message never appeared. It now
  appears when every other active node fails the keep alive check.
- A keep alive timeout was reported as a read error.
- Each resource thread waited the default 60 seconds before its first
  check instead of the node's configured `*_check` time. The file
  system thread also used `applications_check` for its first wait.
- Failover checks matched resource names as substrings, so a node
  running `apps10` looked like it was running `apps1`.
- The stats list could return while holding its lock, which would
  hang every thread that used it.
- The server crashed if the log thread failed to start (it printed
  the error from the UDP thread, which did not exist yet) or if
  `$USER` was not set for a non-root cluster user.
- Command line arguments were processed once per argument.
- Memory from `new[]` in the stats clients was freed with `delete`.
- The UDP server no longer spins at full CPU on a repeating socket
  error.
- `service.sh reload` restarted the service instead of reloading it.
- `ipv4addr_nmcli.sh` always reapplied interface `enp1s0` instead of
  the configured one, and the copy config nmcli scripts printed
  `enp1s0` in their error messages.
- `cifs.sh` never computed password expiry (the test was inverted)
  and its stale handle recovery mounted without the CIFS options.
- `sync_file_system_include.sh`: `RsyncCopy` was missing `-e`, so
  rsync treated the ssh command as a source path. The script now
  exits with an error when a sync fails instead of always exiting 0.
- `manual_fs_failover.sh` named the wrong user in its error message.
- The SysV init script ignored `ARGS` from `/etc/sysconfig/drcm_server`
  (the test was inverted).

### Removed
- Dropped the RHEL 6 and RHEL 7 RPM builds (`drcm_rhel6.spec`,
  `drcm_rhel7.spec`, `make_rhel6_rpm.sh`, `make_rhel7_rpm.sh`). Both
  releases are past end of maintenance, cannot run in the cloud, and
  RHEL 7's OpenSSL 1.0.2 has no TLS 1.3. Supported targets are now
  RHEL 8, 9 and 10. The orphaned SysV init script (`system5_init/`,
  used only by the RHEL 6 package) was removed with them; all
  supported targets use the native systemd unit.
- Trimmed the bundled DataReel library to the components the DRCM
  server links against. `include/` went from 99 headers to 29 and
  `src/` from 79 source files to 16. The database, RDBMS, B-tree,
  serial port, HTTP/FTP/SMTP/POP3/telnet, XML/RSS, PostScript/HTML
  printing, terminal I/O and OpenSSL components are gone because DRCM
  never used them.
- Removed `build/makefile_ssl` and the `USE_OPEN_SSL` build option.
  DRCM does not use the DataReel SSL extensions.
- Removed compiler defines for the deleted components from
  `env/linux.env` (PostScript, HTML and text printing, database and
  B-tree cache, serial baud rates, terminal I/O, device cache, SSL and
  `__CONSOLE__`).
- Removed unused DataReel includes from the DRCM server sources
  (`gxconfig.h`, `gxtelnet.h`, `gxscomm.h`, `gxbstree.h`,
  `devcache.h`, `memblock.h`, `membuf.h`). `drcm_server.h` now
  includes `gxsocket.h` directly, which `gxtelnet.h` used to pull in.

### Added
- `etc/resources/ipv6addr_nmcli.sh`: IPv6 floating IP resource script
  for NetworkManager. It takes an IPv6 address and a prefix length and
  works like `ipv4addr_nmcli.sh`. It checks that IPv6 is enabled on
  the connection and matches the address however it is written. Cluster
  messages still use IPv4. The README has an IPv6 section with config,
  test and firewalld examples, and the example configs and the default
  config written by `drcm_server` include a commented IPv6 line.
- `build/sync_datareel.sh` copies the DataReel files DRCM uses from a
  DataReel source tree, so the bundled copy can be refreshed from the
  upstream repository.
- `CHANGELOG.md` (this file).
- `rpm_builder/drcm_rhel10.spec` and `rpm_builder/make_rhel10_rpm.sh`
  for building RHEL 10 RPMs. Like RHEL 8 and 9, the RHEL 10 package
  installs the native systemd unit to `/usr/lib/systemd/system` and
  ships no SysV init script. `make_rpm_package.sh` accepts `rhel10`.
- `drcm_server/m_crypto.{h,cpp}`: self-contained authenticated v2 frame
  and anti-replay layer (HMAC-SHA256, nonce/sequence/timestamp), with its
  own unit tests.
- `drcm_server/m_tls.{h,cpp}`: a small OpenSSL wrapper for the mutually
  authenticated TLS connections used by the TCP transport, plus a new
  `CM_TCP_ServerThread` that serves the authenticated frames over TLS.
- `etc/resources/aws_ipv4addr.sh`: AWS floating-IP resource script. It is
  a drop-in replacement for `ipv4addr.sh` that reassociates an Elastic IP
  (or re-points a VPC route-table VIP) to the active instance, for
  floating IPs in AWS where a local interface alias does not move.
- `tools/migrate_cfg.py`: migrates a pre-Phase-4 `cm.cfg` to the new
  format. It is additive and idempotent, keeps the cluster on UDP by
  default, and can switch it to TCP + TLS and scaffold the TLS and quorum
  settings.
- `tools/drcm_gui.py`: a small tkinter GUI to set up a new cluster
  (nodes, services, transport, TLS, quorum) and to migrate an existing
  config. The config generation is a pure function with a `--selftest`
  mode so it can run without a display.

### Changed
- NetworkManager is now the default for floating IP addresses. The
  README, the example configs (`cm_2_node_example.cfg`,
  `cm_4_node_example.cfg`) and the default config written by
  `drcm_server` use `ipv4addr_nmcli.sh` with a NetworkManager
  connection name (`ens192`) instead of `ipv4addr.sh` with an
  `eth0:1` sub-interface. The network-scripts (ifcfg) method is
  documented as legacy only, in its own README section.
- `ipv4addr.sh`, `ipv4addr_multi.sh`, `ipv4addr_copy_config.sh` and the
  `ifcfg-eth0_N` templates are marked as legacy (systems without
  NetworkManager). They still work unchanged for existing clusters.
- The README documents host firewall rules with firewalld only. The
  iptables commands were removed as legacy. The ping instructions no
  longer turn on ICMP block inversion, which blocked every ICMP type
  except ping; firewalld allows ping by default.
- RHEL 8 is documented as NetworkManager only; the RHEL 8
  network-scripts method is kept as a legacy reference. Example
  interface names use `ens192` instead of `eth0`.
- The `ifcfg-eth0:N` templates are now stored as `ifcfg-eth0_N`,
  because Windows does not allow `:` in file names. Each one notes the
  name to install it as.
- `build/makefile`, `env/glibobjs.mak` and `env/glibdeps.mak` now list
  only the 16 bundled library components. Dependency lists were
  regenerated with `g++ -MM`.
- The bundled DataReel files were refreshed from the upstream DataReel
  repository.
- `.gitignore` now ignores the `drcm_server/drcm_server` binary.
- The systemd unit is now a native service (`Type=simple`) that runs
  `drcm_server` directly, instead of a `Type=forking` wrapper around
  the SysV init script. It stops the service with `SIGTERM` and
  `KillMode=process` so DRCM runs its own resource stop scripts, gives
  shutdown up to 180 seconds (`TimeoutStopSec`), restarts on failure,
  and logs to the journal instead of the deprecated `syslog` target.
  The RPM for RHEL 7 and later installs this unit to
  `/usr/lib/systemd/system` and no longer ships the SysV init script;
  RHEL 6 still uses the SysV init script.
- `env/gnu_env.sh` no longer sets the verbose compile flag (`-v`), the
  Fortran/OpenMP variables DRCM does not use, or affinity settings. It
  now exports the hardening `CFLAGS`, `CXXFLAGS` and `LDFLAGS`
  described above.
- The `ping`, `rstats`, `cm_stat` and keep-alive clients now go through a
  single transport-aware exchange that speaks UDP or TCP + TLS according
  to `cluster_transport`, so the same commands work in both modes. The
  duplicate-instance check at startup uses the authenticated v2 protocol
  over the configured transport.
- New `[CM_SERVER]` settings: `cluster_transport`, `tls_ca_file`,
  `tls_cert_file`, `tls_key_file`, `tls_min_version`, `replay_window_secs`,
  `quorum_required`, `witness_endpoint`; and new `[CM_NODE]` settings:
  `peer_endpoints`, `tls_peer_fingerprint`, `floating_ip_provider`. In TCP
  mode `--check-config` also checks the TLS files exist and that a witness
  is set when quorum is required. Existing configs keep working unchanged
  (the defaults are UDP transport and no quorum).
- `service.sh` checks service state with `systemctl is-active` instead
  of grepping localized `systemctl status` output, and detects systemd
  by looking for the `systemctl` command.
- `nfs.sh` and `cifs.sh` check whether a share is mounted with
  `findmnt` (exact mount point match) instead of a substring `grep` of
  `/etc/mtab`, which could match the wrong mount.
- Resource and utility scripts source `~/.bashrc` only when it exists,
  so a missing file no longer aborts the script under `set -e`.
- The legacy `ipv4addr_copy_config.sh` and `ipv4addr_multi.sh` floating
  IP scripts now carry a notice that `network-scripts` is deprecated on
  RHEL 8 and later; use the NetworkManager (`nmcli`) scripts there.
