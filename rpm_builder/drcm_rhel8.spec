BuildArch: x86_64
Name: drcm_server
Version: 1.50
Release: 1.el8
Summary: Datareel Cluster Manager RPM        
Group: System Environment/Daemons
License: GPL       
Distribution: Datareel Open Source
URL: http://datareel.com/drcm
Vendor: Datareel Open Source
Requires: libpthread.so.0()(64bit)
Requires: libstdc++.so.6()(64bit)
Requires: libm.so.6()(64bit)
Requires: libgcc_s.so.1()(64bit)
Requires: libc.so.6()(64bit)
Requires: ld-linux-x86-64.so.2()(64bit)
Requires: systemd
Requires: /bin/sh  
Requires: /bin/bash
Requires(pre): shadow-utils

%description
The DataReel cluster manager (DRCM) software is used to build high
availability Linux server clusters. High availability clusters manage
system resources with automatic fail over in event of one or more
server failures. 

%install
tar xvf drcm_server.tar.gz -C $RPM_BUILD_ROOT

%files
%config(noreplace) %dir %attr(0755, root, root) "/etc/drcm"
%config %attr(0644, root, root) "/etc/drcm/cm_2_node_example.cfg"
%config %attr(0644, root, root) "/etc/drcm/cm_4_node_example.cfg"
%config(noreplace) %dir %attr(0755, root, root) "/etc/drcm/file_system_sync"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/backup_to_shared_storage.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_cifs.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_file_system_include.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_mysql.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_nfs.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_other.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_pgsql.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_testfs.sh"
%config %attr(0755, root, root) "/etc/drcm/file_system_sync/sync_www.sh"
%config(noreplace) %dir %attr(0755, root, root) "/etc/drcm/utils"
%config %attr(0755, root, root) "/etc/drcm/utils/calc_runtime.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/drsm_report_check.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/clean_rsync_procs.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/cm_stat"
%config %attr(0755, root, root) "/etc/drcm/utils/fs_has_failedover.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/internet_check.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/is_backup_fs.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/is_primary_fs.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/manual_fs_failover.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/process_lock_net.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/process_lock.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/send_alert.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/test_process_lock_net.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/test_process_lock.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/watch_cluster.sh"
%config %attr(0755, root, root) "/etc/drcm/utils/watch_service.sh"
%config(noreplace) %dir %attr(0755, root, root) "/etc/drcm/my_cluster_conf"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/my_cluster_conf/my_cluster_info.sh"
%config %attr(0755, root, root) "/etc/drcm/my_cluster_conf/my_cluster_info_example1.sh"
%config %attr(0755, root, root) "/etc/drcm/my_cluster_conf/testfs_sync_list.sh"
%config(noreplace) %dir %attr(0755, root, root) "/etc/drcm/resources"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/aws_ipv4addr.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/cifs.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/crontab.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/crontab_fs_guard.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv4addr.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv4addr_multi.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv4addr_copy_config.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv4addr_nmcli.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv4addr_copy_nmcli.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv4addr_copy_config_nmcli.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/ipv6addr_nmcli.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/nfs.sh"
%config(noreplace) %attr(0755, root, root) "/etc/drcm/resources/service.sh"
%config(noreplace) %dir %attr(0755, root, root) "/etc/drcm/crontabs"
%config(noreplace) %attr(0644, root, root) "/etc/drcm/crontabs/apps_package1"
%config(noreplace) %attr(0644, root, root) "/etc/drcm/crontabs/apps_package2"
%config(noreplace) %attr(0644, root, root) "/etc/drcm/crontabs/apps_package3"
%config(noreplace) %attr(0644, root, root) "/etc/drcm/crontabs/apps_package4"
%config(noreplace) %attr(0644, root, root) "/etc/drcm/crontabs/system_crons"
%config(noreplace) %attr(0644, root, root) "/etc/drcm/crontabs/user_crons"
%config(noreplace) %dir %verify(not user group mode) %attr(0750, root, drcm) "/etc/drcm/.auth"
%dir %verify(not user group mode) %attr(2775, root, drcm) "/var/log/drcm"
%dir %attr(0755, root, root) "/var/spool/drcm"
%dir %attr(0755, root, root) "/var/run/drcm"
%dir %verify(not user group mode) %attr(2775, root, drcm) "/var/lib/drcm"
%attr(0755, root, root) "/usr/sbin/drcm_server"
%config %attr(0755, root, root) "/etc/sysconfig/drcm_server"
%docdir %attr(0755, root, root) "/usr/share/doc/drcm"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/README.txt"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/COPYING"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/version.txt"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/drcm.html"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/drcm.txt"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/drcm_white_paper.html"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/drcm_white_paper.txt"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/CHANGELOG.md"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/AGENTS.md"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/GEMINI.md"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/CLAUDE.md"
%doc %attr(0644, root, root) "/usr/share/doc/drcm/drcm_preflight.sh"
%doc %attr(0644, root, root) "/usr/share/man/man1/drcm_server.1.gz"
%doc %attr(0644, root, root) "/usr/share/man/man8/drcm_server.8.gz"
%attr(0644, root, root) "/usr/lib/systemd/system/drcm_server.service" 

%pre -p /bin/sh

# The drcm group: its members (the backup user) run the client and write the failback sync flags
# (/var/lib/drcm) and the sync logs (/var/log/drcm), both setgid 2775 root:drcm
getent group drcm >/dev/null 2>&1 || groupadd -r drcm || :

# rpm sets these folders to the %%files owner, group and mode on every
# install, upgrade and swap. A folder that a site changed from the old
# package default (root:root 700 for .auth, 755 for the others) keeps the
# site's owner, group and mode: save it here, %%posttrans puts it back. A
# folder still at the old default gets the new root:drcm layout.
S=/var/lib/rpm-state/drcm_server
mkdir -p $S 2>/dev/null || :
: > $S/dir_perms 2>/dev/null || :
for d in /etc/drcm/.auth /var/log/drcm /var/lib/drcm ; do
    if [ -d "$d" ] && [ ! -L "$d" ] ; then
        old=755 ; [ "$d" = /etc/drcm/.auth ] && old=700
        cur=$(stat -c '%%u %%g %%a' "$d" 2>/dev/null)
        if [ -n "$cur" ] && [ "$cur" != "0 0 $old" ] ; then
            echo "$cur $d" >> $S/dir_perms 2>/dev/null || :
        fi
    fi
done
exit 0

%post -p /bin/sh

# The other RHEL 8 build (drcm_server / drcm_server-openssl35) installed in
# the same transaction is a swap (dnf install --allowerasing or dnf swap):
# leave the service as it is
drcm_other_build() { rpm -q drcm_server drcm_server-openssl35 2>/dev/null | grep -v -e 'not installed' -e "^%{name}-%{version}-%{release}" | grep -q . ; }
if [ $1 -eq 1 ] ; then 
    # Initial installation 
    drcm_other_build || systemctl preset drcm_server.service >/dev/null 2>&1 || : 
fi

%preun -p /bin/sh

drcm_other_build() { rpm -q drcm_server drcm_server-openssl35 2>/dev/null | grep -v -e 'not installed' -e "^%{name}-%{version}-%{release}" | grep -q . ; }
if [ $1 -eq 0 ] && ! drcm_other_build ; then 
    # Package removal, not upgrade or a swap to the other RHEL 8 build 
    systemctl --no-reload disable drcm_server.service > /dev/null 2>&1 || : 
    systemctl stop drcm_server.service > /dev/null 2>&1 || : 
fi

%postun -p /bin/sh

systemctl daemon-reload >/dev/null 2>&1 || : 
if [ $1 -ge 1 ] ; then 
        # Package upgrade, not uninstall 
        systemctl try-restart drcm_server.service >/dev/null 2>&1 || : 
fi

%posttrans -p /bin/sh

# Put back the owner, group and mode saved in %%pre
S=/var/lib/rpm-state/drcm_server/dir_perms
if [ -f $S ] ; then
    while read u g m d ; do
        case "$d" in
            /etc/drcm/.auth|/var/log/drcm|/var/lib/drcm) ;;
            *) continue ;;
        esac
        if [ -d "$d" ] && [ ! -L "$d" ] ; then
            chown "$u:$g" "$d" && chmod "$m" "$d" || :
        fi
    done < $S
    rm -f $S
fi
exit 0

%changelog
* Mon Nov 30 2026 Datareel <datareel.com>
- Release 1.50: installs, upgrades and swaps keep the owner, group and
  mode a site set on /etc/drcm/.auth, /var/log/drcm and /var/lib/drcm;
  folders still at the old root:root default get the root:drcm layout
  of 1.49-2

* Sun Nov 29 2026 Datareel <datareel.com>
- Release 1.49-2: the drcm group made in %%pre; /var/lib/drcm and
  /var/log/drcm are %dir 2775 root:drcm (the backup user writes the failback
  sync flags and logs: 755 root:root refused them on the 11/29 fail over);
  /etc/drcm/.auth 750 root:drcm (cm_stat for drcm group members)

* Wed Nov 18 2026 Datareel <datareel.com>
- Release 1.49: post-quantum TLS key exchange (tls_groups, default
  X25519MLKEM768:X25519 with OpenSSL 3.5, tls_pq_only), negotiated
  group logged per peer, OpenSSL version in --version; RHEL 8 ships two
  packages: drcm_server (system OpenSSL 1.1.1) and drcm_server-openssl35
  (static OpenSSL 3.5, post-quantum TLS)

* Wed Nov 18 2026 Datareel <datareel.com>
- Release 1.48: RPM Release tag no longer repeats the architecture
  (file names were drcm_server-<version>-1.elN.x86_64.x86_64.rpm);
  no program changes from 1.47

* Tue Nov 17 2026 Datareel <datareel.com>
- Release 1.47: remote standby (--command=standby -n"node") from
  another cluster node, allow_remote_standby per node; bundled
  DataReel library files from DataReel 6.4.1 (thread, socket and
  timed wait fixes)

* Thu Oct 29 2026 Datareel <datareel.com>
- Release 1.46: timed standby (--command=standby --time=2h), the node
  returns to service by itself when the time is up

* Thu Oct 29 2026 Datareel <datareel.com>
- Release 1.44: unstandby without a restart now waits for the peers to
  stop their backup copies

* Thu Oct 29 2026 Datareel <datareel.com>
- Release 1.43: node standby (drcm_server --client --command=standby
  and unstandby) for maintenance and application failover testing

* Sun Oct 25 2026 Datareel <datareel.com>
- Release 1.42: authenticated v2 cluster protocol, TCP + TLS transport,
  NetworkManager floating IPs by default, IPv6 floating IP script

* Sat Oct 24 2026 Datareel <datareel.com>
- Native systemd unit (Type=simple) installed to /usr/lib/systemd/system;
  dropped the SysV init wrapper; hardened build flags; modernized scripts

* Mon Feb 05 2024 Datareel <datareel.com>
- Added NMCLI resource scripts

* Thu Dec 21 2023 Datareel <datareel.com>
- Added resource scripts

* Sat Oct 01 2016 Datareel <datareel.com>
- Initial RPM build 
