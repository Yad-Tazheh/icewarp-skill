# Remote Console map (14.3.0.16)

Generated from the console's own menu and English label files, so it lists every label that exists in the program.
Some dialogs or options are hidden at run time by licence, platform or version. `[ ]` checkbox, `( )` radio, `<btn>` button.
Search this file for a label to find the dialog and tab that hold it.

## Navigation tree

- Advanced
  - Domains & Accounts
    - Management  (search words: user,mailing list,group,resource,list server,executable,remote account,static route,notification,catalog,limits,disk quota,ip,hostname,template,dkim,rules,service,domain pop)
    - Global Settings  (search words: disk quota,dkim,templates,subdomain,domain cluster,ldap)
    - Policies  (search words: disk login policy,password policy)
    - Guest Accounts  (search words: guest,teamchat,invite)
  - System
    - Services  (search words: service,smtp,pop3,imap,control,ftp,groupware,instant messaging,voip,socks,ldap,smartdiscover)
    - Connection  (search words: hostname,dns,network)
    - Logging  (search words: syslog,maintenance,debug,account statistics,smtp,ldap,pop3,imap,control,ftp,groupware,instant messaging,voip,socks,webclient,push,activesync,webdav,sms,antispam,anti-spam,antivirus,anti-virus,reports)
    - Tools
      - System Backup
      - Service Watchdog  (search words: smtp,pop3,imap,instant messaging,sip,groupware,control)
      - System Monitor  (search words: memory,cpu,disk,space)
      - Tasks & Events
      - Remote Watchdog
      - SSL Tunnel
      - Server Migration
      - Database Migration  (search words: db)
      - SQL Manager  (search words: db,sql,manager)
    - Storage  (search words: directory,directories,accounts,database,file system,path,load balancing,cluster)
    - Certificates  (search words: certificate,ssl,tls,security,ca)
    - Advanced  (search words: ssl,tls,snmp,daytime,change password,multithread,multicpu)
  - Mail
    - General  (search words: dns,relay,max message size,delivery,ndr,routing,imap,smtp)
    - Security  (search words: authentication,trusted,dns,dnsbl,rdns,spf,srs,blackhole,intrusion prevention,tarpitting,blocked ips,smtp)
    - Rules  (search words: smtp,content filters,rules,external filters)
    - Archive  (search words: mail,message,backup)
    - ETRN Download  (search words: extended turn)
  - VoIP
    - General  (search words: sip,gateway,call, call forwarding,phone,call transfer,rtp,nat,proxy)
    - Dial Plan  (search words: dial,plan,rule,incoming,call,forwarding,transfer,rtp,nat,proxy)
    - Trunks  (search words: trunk,gateway)
    - Extensions  (search words: device,extension,queue,group)
  - SMS  (search words: gateway,clickatel,phone)
  - Web  (search words: web site, rewrite, fastcgi,isapi,php,fastisapi,w3c logging,webdav,mime,directory alias,http,proxy,authentication,antivirus)
  - FTP  (search words: file)
  - GroupWare
    - General  (search words: sharing,push,rename folders,udp)
    - Public Folders  (search words: sharing, public folders,ldap,acl,gal)
    - WebClient  (search words: webmail,login,pdo,database,authentication)
    - ActiveSync  (search words: exchange)
    - WebDAV  (search words: caldav,carddav,groupdav,webfolders,ical)
    - Outlook Sync  (search words: outlook,connector,sync)
    - TeamChat Plugins  (search words: teamchat,team,plugin)
  - Anti-Virus  (search words: virus,avast,kaspersky,extension filters,quarantine,external antivirus)
  - Anti-Spam
    - General  (search words: antispam, outgoing messages, mode, unknown accounts,spam)
    - Action  (search words: spam, quarantine, refuse, spam folder,reports,spam reports, quarantine reports)
    - Quarantine  (search words: quarantine,challenge response,spam)
    - SpamAssassin  (search words: surbl,spf,razor2,dkim,report,rbl,blackhole,spam)
    - Anti-Spam Live  (search words: spam,virus,live)
    - Black & White List  (search words: keyword, trusted,ban,spam)
    - Greylisting  (search words: spam)
    - Learning Rules  (search words: spam)
    - Miscellaneous  (search words: content, charset, sender,spam)
  - Status
    - Message Queue  (search words: outgoing,outbound,incoming,inbound,mda,sms)
    - Spam Queues  (search words: spam,quarantine,blacklist,whitelist,greylisting,tarpitting,intrusion prevention)
    - Traffic Charts  (search words: peak,graph,load,flow,processing,smtp,pop3,imap,control,ftp,groupware,instant messaging,services)
    - Logs  (search words: debug,problem,logging,services,smtp,pop3,imap,control,ftp,groupware,instant messaging,im,voip,sip,socks,ldap,webclient,webmail,push,activesync,webdav,sms,antispam reports,anti-spamreports,antivirus,anti-virus,maintenance)
    - Statistics  (search words: service,smtp,pop3,imap,control,ftp,groupware,instant messaging,im,sip,voip,memory)
    - Sessions  (search words: active,history,services,smtp,pop3,imap,instant messaging,im,voip,sip,call,ssl tunel,webclient,webmail)
    - Account Statistics  (search words: chart,flow,sent,received,message)
    - Volume  (search words: space,system,domain,account,size)
- Basic
  - Domains & Accounts
  - System
  - Mail
  - Instant Messaging
  - VoIP
  - SMS
  - Web
  - FTP
  - GroupWare
  - Anti-Virus
  - Anti-Spam
    - General
    - Action
    - SpamAssassin
    - Anti-Spam Live
  - Status
    - Message Queue
    - Spam Queues
    - Traffic Charts
    - Statistics
    - Account Statistics

## Dialogs

### IceWarp Server Administration (TConfigForm)

**Tab: Accounts**

**Tab: Domains Accounts**

**Tab: Global Settings**

**Tab: Domains**
- _Limits_
  [ ] Use domain disk quota; [ ] Use domain limits; [ ] Use domain expiration; [ ] Override global limits; [ ] Use account limits
- _Options_
  [ ] Enable domain literals; [ ] Enable DKIM
- _Other_
  Warn users when account size exceeds quota (%); Warn domain administrator when domain size exceeds quota (%); User quota warning message repeat period (Hours); <Disk Quota...>; [ ] Use domain hostname for outgoing connections; [ ] Use domain IP address for outgoing connections; <Default Admin Rights...>; [ ] Use soft disk quota (messages can be received but sending is prohibited)

**Tab: Templates**

**Tab: Domain Clusters**
  Main Domain Slave Domains; <Edit...>; <Add...>; <Delete>

**Tab: Advanced**
- _Console_
  Max number of accounts in a domain to display; Database account display start position; Domain list display mode; Account list display mode; Domain Description + Domain Domain + Description; Email Alias Name
- _LDAP User Synchronization_
  LDAP Host; Base DN; User DN; Password; [ ] Active; <Synchronize All Users to LDAP Now...>; <B>

**Tab: Welcome Message**
  Domain Message; <Delete>; <Edit...>; <Add...>
- _Welcome Message_
  [ ] Use welcome messages for new accounts; <Edit File...>

**Tab: Policies**

**Tab: Login Policy**
- _Login Policy_
  Block user login for (Min); Login policy mode; [ ] Block user login for accounts that exceed a number of failed login attempts; [ ] Require administrator authentication to access the system settings; Do not block but delay authentication process Block account for specified amount of time Block account for specified amount of time (strict); [ ] Allow 2-factor authentication bypass; <Edit file...>
- _Login Settings_
  [ ] Convert % and / to @ in usernames; ( ) Users login with their usernames; ( ) Users login with their email addresses
- _Login IP Restriction_
  [ ] Use account login IP restriction; <Login Restriction...>

**Tab: Password Policy**
- _Password Expiration_
  Password expires after (Days); [ ] Active; [ ] Notify before expiration (Days); <Custom Notification Message File...>; [ ] Disable access to all services when password expires
- _General_
  [ ] Active; [ ] Password cannot contain username or alias
- _Password Format_
  Number of numeric characters in password [0-9]; Minimal password length; Number of non alpha-numeric characters in password [!@#$%...]; Number of alpha characters in password [a-z][A-Z]; Number of uppercase alpha characters in password [A-Z]

**Tab: System**

**Tab: Services**

**Tab: General**
  <Start>; <Stop>; <Properties...>; <Restart All Modules>; Name Status Logging Module Running Time Connections Memory; None Summary Debug Extended

**Tab: SmartDiscover**

**Tab: Other**
- _SOCKS_
  SOCKS server IP; [ ] Active
- _LDAP_
  Open LDAP configuration file; [ ] Active; <slapd.conf...>
- _Minger_
  [ ] Active

**Tab: Connection**

**Tab: General**
- _DNS_
  DNS server; DNS query timeout (Sec); DNS query cache items limit (Items); [ ] Use DNS query cache; [ ] Use DNSSEC

**Tab: Advanced**
- _Connection_
  <Execute Program...>; <Dial-up Settings...>; <Connect Now>; <Global Schedule...>; ( ) Network connection; ( ) Dial on demand router; ( ) Dial-up connection; <Test DNS Server>; <DNS Tool...>

**Tab: Logging**

**Tab: General**
- _General_
  Delete log files older than (Days); Log file cache; Rotate log files when size exceeds; kB MB GB; kB MB; [ ] Archive deleted logs to file
- _Database_
  [ ] Active; <Settings...>
- _Syslog_
  [ ] Send logs to system log function (syslog); [ ] Send logs to server (syslog protocol)
- _System_
  System maintenance log; Authentication log; None Summary Debug Extended; None Summary Debug Extended

**Tab: Debug**
- _Debug_
  System performance (Log actions exceeding time in seconds); SQL logs; AD sync logs; Kerberos logs; Directory Cache logs; WCS logs; API logs; Mail flow, queue and processing logs; None Log all SQL Log only failed SQL Log connections maintenance; None Summary Debug Extended; None Summary Debug Extended; [ ] DNS logs; None Summary Debug Extended; None Summary Debug Extended; None Summary Debug Extended; None Summary Debug Extended; <Logs...>

**Tab: Tools**

**Tab: System Backup**

**Tab: Service Watchdog**
- _Service Watchdog_
  Interval; [ ] SMTP; [ ] POP3 / IMAP; [ ] Instant Messaging / VoIP; [ ] GroupWare; Minute(s) Hour(s); [ ] Web / RCP

**Tab: System Monitor**
- _System Monitor_
  Alert email address; [ ] Active
- _Memory Space Monitor_
  Alert if available physical memory drops below; kB MB GB
- _Disk Space Monitor_
  Alert if free disk space drops below; Select additional disk paths to be monitored; <Paths...>; MB GB
- _CPU Utilization Monitor_
  CPU utilization threshold (%); Alert if CPU usage exceeds threshold for (Min)
- _Threadpools Utilization Monitor_
  Alert if maximal Web Threadpool waiting time exceeds (s)

**Tab: Task Schedule**

**Tab: Remote Server Watchdog**

**Tab: SSL Tunnel**
- _SSL Tunnel_
  [ ] Active

**Tab: Server Migration**

**Tab: Database Migration**
- _Database_
  Source DSN; Destination DSN; Database; Groupware service isn't running.; <Source DB...>; <Destination DB...>; Accounts Anti-Spam GroupWare Directory Cache WebClient ActiveSync Spam reports; [ ] Repair UTF-8 character set; <Start...>
- _Status_
  Status

**Tab: SQL Manager**

**Tab: Storage**

**Tab: Accounts**
- _General_
  Database settings and database maintenance; <DB Settings...>

**Tab: Directories**
- _Directories_
  Mail path; Temp path; Log path; Archive path
- _Mailbox Path_
  Number of characters from alias in path prefix; Number of grouped characters in path prefix; [ ] Use mailbox path alphabetical sorting; [ ] Do not start services if mailbox path unavailable

**Tab: Load Balancing**

**Tab: Fulltext Search**

**Tab: Certificates**

**Tab: Advanced**

**Tab: Protocol**
- _Extensions_
  [ ] Enable Change password protocol; [ ] Enable Daytime server (Port); [ ] Enable IPv6 protocol; [ ] Enable SSL/TLS; [ ] Enable Daytime clock synchronization
- _Special_
  [ ] Multi CPU support; [ ] Multithreaded DB Access (Thread pooling)
- _Simple Authentication And Security Layer (SASL)_
  [ ] Disable plain authentication for all services; [ ] PLAIN; [ ] LOGIN; [ ] DIGEST-MD5; [ ] CRAM-MD5; [ ] NTLM; [ ] GSSAPI

**Tab: Patterns**

**Tab: Directory Cache**
- _Status_
  Status
- _Indexed Directories_
- _System directories_
- _External directories (from config\externaldirs.dat)_
- _General_
  Database settings and database maintenance; Full refresh of database contents; 0000-00-00 00:00; Next run; <DB Settings...>; <Schedule...>; <Run Now>
- _Journal_

**Tab: OAuth Providers**
  <Strings Translation...>

**Tab: Mail**

**Tab: General**

**Tab: Delivery**
- _NDR (Non-Delivery Reports)_
  Report alias; Report name; Undeliverable after; Warning after; Bad mail; Bounce back messages; [ ] Send information to administrator; [ ] Return truncated message; Minute(s) Hour(s) Day(s); Minute(s) Hour(s) Day(s); All senders Local senders only Disabled Validated senders only; <Retry Intervals...>; <B>
- _General_
  Public Hostname; ( ) Use relay server; ( ) Use DNS lookup; [ ] Deliver messages via relay server when direct delivery fails; [ ] Max message size; kB MB GB; [ ] Delivery reports; [ ] Verify DANE

**Tab: Routing**

**Tab: Advanced**
- _Header / Footer_
  [ ] Active; <Header / Footer...>
- _SMTP_
  Maximum SMTP hop count; Maximum SMTP server recipients; Maximum SMTP client recipients; [ ] Use TLS/SSL (Secured delivery); [ ] Hide IP address from Received: header for all messages; [ ] Dedupe email messages; [ ] Add rDNS result to Received: header for all messages; [ ] Add Return-Path: header to all messages; <Exceptions...>; [ ] Enforce TLS/SSL on secondary SMTP port; <Exceptions...>; [ ] Max number of messages sent to one domain (per minute); [ ] Max number of messages sent from one domain (per minute); <Exceptions...>
- _MDA Queue_
  Maximum number of simultaneous threads; [ ] Process incoming messages in MDA queue; [ ] Use MDA queue for internal message delivery
- _IMAP_
  [ ] Enable full text search

**Tab: Security**

**Tab: General**
- _General_
  [ ] POP before SMTP (Min); [ ] Reject if originator's domain is local and not authorized; <B>; Minute(s) Hour(s) Day(s)
- _Trusted IPs  Hosts_

**Tab: DNS**
- _General_
  [ ] Use DNSBL (DNS blackhole list); <B>; [ ] Close connections for DNSBL sessions
- _SRS (Sender Rewriting Scheme)_
  SRS secret key; [ ] Enable SRS (Sender Rewriting Scheme); <B>; [ ] Use SRS NDR (Non-Delivery Report) Validation
- _DNS_
  [ ] Reject if originator's domain does not exist; [ ] Reject if originator's IP has no rDNS; <B>; <B>
- _IP Reputation_
  [ ] Use IP Reputation; <B>

**Tab: DMARC**
- _SPF_
  "Soft fail" action if no DMARC; "Hard fail" action if no DMARC; [ ] Use SPF; None Mark as spam Refuse; None Mark as spam Refuse
- _DKIM_
  "Invalid DKIM" action if no DMARC; [ ] Use DKIM; None Mark as spam Refuse
- _DMARC_
  "DMARC quarantine" action; "DMARC reject" action; [ ] Use DMARC; Mark as spam Refuse; Mark as spam Refuse; [ ] Send DMARC reports to domain owners

**Tab: Intrusion Prevention**
- _General_
  [ ] Process SMTP; <B>; [ ] Block IP address that establishes number of connections in 1 minute; [ ] Block IP address that exceeds number of failed login attempts; [ ] Process POP3 / IMAP
- _Action_
  Amount of time for IP address to be blocked; [ ] Close blocked connection; [ ] Refuse blocked IP address; [ ] Cross session processing; <Blocked IPs...>; Minute(s) Hour(s) Day(s); [ ] Immediately close all other connections from the blocked IP address
- _SMTP Specific Rules_
  [ ] Block IP address that gets denied for relaying too often; [ ] Block IP address that exceeds message size; [ ] Block IP address that exceeds RSET session count; [ ] Block IP address that exceeds message spam score; [ ] Block IP address that gets listed on DNSBL (DNSBL); kB MB GB; [ ] Block IP address that exceeds unknown user delivery count; <Exceptions...>; [ ] Max number of parallel connections

**Tab: Advanced**
- _Other_
  <SMTP Policy Banner...>; <Server Title...>
- _Advanced_
  Perform a greeting delay for new SMTP connections (Sec); Use HELO/EHLO Filter; [ ] Relay only if originator's domain is local; [ ] Require HELO/EHLO; <Edit File...>; <B>; <B>; [ ] Reject if SMTP AUTH different from sender; <B>; [ ] Use global level POP before SMTP

**Tab: Rules**

**Tab: Content Filters**
- _General_
  Thread pooling; [ ] Active

**Tab: Rules**
- _General_
  [ ] Active

**Tab: Auto Clean**

**Tab: External Filters**

**Tab: Archive**

**Tab: ETRN Download**
- _General_
  [ ] Active

**Tab: WebClient**

**Tab: General**
- _General_
  SMTP Server; IMAP Server; URL; IM Server; [ ] Login with email address; [ ] Active; [ ] Use SMTP authentication; [ ] Allow SSO login only
- _Database_
  <DB Settings...>

**Tab: WebDocuments**
- _WebDocuments Service_
  [ ] Enabled; WebDocuments server connection; <Test Connection>; Install the WebDocuments server on external virtual/physical machine and enter its connection details. Deployment instructions and software downloads are available on the info page.; <Info Page>; WebDocuments service is provisioned automatically.; <Start>; <Stop>

**Tab: Anti-Spam**

**Tab: General**

**Tab: Action**

**Tab: Quarantine**

**Tab: SpamAssassin**

**Tab: Anti-Spam Live**

**Tab: Bayesian**

**Tab: Black  White List**

**Tab: Greylisting**

**Tab: Learn Rules**

**Tab: Miscellaneous**

**Tab: Anti-Virus**

**Tab: Web**

**Tab: General**

**Tab: Proxy**

**Tab: FTP**

**Tab: GroupWare**

**Tab: General**

**Tab: General**
- _General_
  Database settings and database maintenance; Shared account prefix; Keep deleted items for (Days); Automatically move unused files from Upload folder to Trash (days); [ ] Active; <DB Settings...>
- _Notification_
  Notification sender; Notification from
- _GAL Synchronization_
  <Synchronize all GAL folders now>; <Backup Data...>; <Restore Data...>; <Delete Data...>; <Rename Folders...>; <Start>; <Stop>; <Restore From DB...>

**Tab: Public Folders**

**Tab: General**

**Tab: LDAP**
- _LDAP Synchronization_
  LDAP Host; Base DN; User DN; Password; [ ] Active; <Synchronize selected groups to LDAP now...>

**Tab: ActiveSync**

**Tab: ActiveSync**
- _ActiveSync_
  URL; [ ] Active; <DB Settings...>

**Tab: Devices**
  <Start>; <Stop>

**Tab: WebDAV**

**Tab: WebDAV**
- _WebDAV_
  URL; [ ] Active; <Start>; <Stop>

**Tab: Outlook Sync**

**Tab: Outlook Sync**
- _Outlook Sync_
  <Policies...>

**Tab: TeamChat Plugins**

**Tab: Plugins**

**Tab: Global subscriptions**

**Tab: Group subscriptions**

**Tab: Folder subscriptions**

**Tab: SMS**
  `

**Tab: VoIP**

**Tab: General**

**Tab: General**
- _General_
  [ ] Active; [ ] Require authentication; <B>
- _Routing_
  Local network; Local interface host; External interface host
- _Calls_
  Max number of simultaneous calls; [ ] Log all calls to file; [ ] Log user calls to user's mailbox

**Tab: Advanced**
- _Other_
  Contact: registration expiration (Sec)
- _NAT Traversal_
  Local RTP port range to; Local RTP port range from; [ ] Use RTP NAT Traversal proxy and streaming server
- _Advanced_
  [ ] Use Telephone/E164 Number Mapping (ENUM); [ ] Use extended DNS lookup (NAPTR and SRV)
- _Call Dialer Agent_
  Alias; Name; <Start>; <Stop>

**Tab: Dial Plan**

**Tab: Trunks**

**Tab: Devices**

**Tab: Devices**

**Tab: Extensions**

**Tab: Queues**

**Tab: Status**

**Tab: Message Queue**

**Tab: Spam Queues**

**Tab: Traffic Charts**

**Tab: Counters**

**Tab: Sessions**

**Tab: Logs**

**Tab: Account Statistics**

**Tab: Volume**

**Tab: Other**

**Tab: Children Nodes**

**Tab: Wizard**

**Tab: URL**
  <Apply>; Search; <ToolButton3>; <New>

### Remote Server (TConnectForm)
  <Connect>; <Connect>

**Tab: Connection**
- _Connection_
  Server; Administrator; Password; Quick ID; Description; [ ] Save password

**Tab: Proxy**
- _Proxy_
  Host; Port; Username; Password; [ ] Use proxy server

### Schedule (TScheduleForm)
  Scheduling; <Add...>; <Edit...>; <Delete>; [ ] Force dial connection

### Schedule Task (TScheduleTaskForm)
- _Schedule Day_
  [ ] Su; [ ] Mo; [ ] Tu; [ ] We; [ ] Th; [ ] Fr; [ ] Sa; ( ) Days in week; ( ) Days in month; ( ) Disabled
- _Schedule Time_
  [ ] Between; Minutes Hours; ( ) Once At; ( ) Every

### ETRN/ATRN Settings (TETRNForm)
  <Add...>; <Edit...>; <Delete>; <Schedule...>; <Download Now>; <Copy...>; Description Hostname Domain User ATRN

### Import Windows Users (TWinNTUsers)
  Windows NT users; Import users; Server name; User authentication mode; <Add ->>; <<- Remove>; <Select All>; <Import>; <Load>; Logon Name Name; Logon Name Name

### External Filter (TAVExternalForm)
- _Item_
  Application; Parameters; Type; ( ) Check for file deletion; ( ) Use return value; Executable StdCall Library Cdecl Library

### Content Filter (TContentFilterForm)
  <Add...>; <Edit...>; <Delete>; <Export...>; <Import...>; [ ] Select / deselect all; <Copy...>; <B>; <Run Now>

### System Backup (TBackupForm)
- _Options_
  Skip backup of emails if larger than; Skip backup of emails if older than (Days); Additional directories to backup; [ ] Backup user settings; [ ] Backup emails (use with caution due to large backups); [ ] Backup logs; MB GB; [ ] Backup GroupWare attachments (use with caution due to large backups)
- _General_
  Backup to file; Delete backup files older than (Days); Password protection; <Schedule...>; [ ] Active; <Backup Now>
- _Database_
  <Destination...>; [ ] Backup Accounts database to; [ ] Backup Anti-Spam database to; <Destination...>; [ ] Backup GroupWare database to; <Destination...>; [ ] Backup Directory Cache database to; <Destination...>

### Other Connection Options (TOtherConnForm)
- _Other_
  Connect if number of messages in the outgoing queue exceeds; Connect if there is a message waiting for more than (Minutes); [ ] Connect if a message with this header and value arrives
- _Dial-up Settings_
  Login name; Password; Disconnect after maximum idle time; Connection; Minutes Hours; <Schedule...>

### Database (TODBCForm)
- _Database_
  Syntax; Driver; History; <Test Connection>; <Create Tables>; <Drop Tables>; MySQL SQLite Microsoft SQL Oracle Firebird InterBase Microsoft Access Postgre SQL; ODBC MySQL SQLite Firebird Unicode ODBC Oracle Postgre SQL
- _Primary Connection_
  Database; Username; Password; Server
- _Backup Connection_
  Database; Username; Password; Server; InfoLabel

### Server Monitor (TStatisticsForm)

**Tab: Service Statistics**
  <Refresh>
- _Statistics_
  Running Time; x; x; Server Connections (Count / Peak); Server Data In; x; x; Client Connections (Count / Peak); Client Data In; x; Client Data Out; x; x; Client Data Transferred; Server Data Out; x; x; Server Data Total; Connections Total; x
- _Memory_
  Working Set Size; x; Working Set Size Peak; x
- _Messages_
  Received; x; x; Sent; Failed; x; x; Intrusion Prevention; DNS; x; x; External Filter; Rules; x; x; Content Filter; Virus; x
- _Anti-Spam_
  Spam Marked; x; x; SpamAssassin; Anti-Spam Live (Bulk); x; Refused; x; x; x; Greylisting; Anti-Spam Live (Spam); x; Quarantine
- _SIP_
  Packets Received; x; x; RTP Packets Received; x; RTP Packets Sent; Packets Sent; x; Calls (Count / Peak); x; Calls Total; x
- _Service Statistics_
  Service; SMTP POP3 IMAP Instant Messaging VoIP Web FTP GroupWare; SMTP POP3 IMAP Instant Messaging VoIP Web FTP GroupWare

**Tab: Traffic Charts**
  <Refresh>; <Save as Image...>
- _Chart_
  Service; Category; From (yyyy/mm/dd); To (yyyy/mm/dd); SMTP POP3 IMAP Instant Messaging Web FTP GroupWare; Connections # Server Data MB Client Data MB Received # Sent # Failed Delivery # Spam Quarantine # Spam Marked # Spam Refused # Virus # Content Filter # DNS # Intrusion Prevention # External Filter # Greylisting #; 1 Day 1 Week 1 Month Interval; SMTP POP3 IMAP Instant Messaging Web FTP GroupWare; Legend; Total; 0; 0; Average; Peak; 0

**Tab: Volume Statistics**
- _System_
  Number of domains; 0; Number of users; 0; Free space; Used space (mail dir); 0 kB; 0 kB; Total number of files; 0; 0 kB; Outgoing queue size; Outgoing queue messages; 0; Free space / Total space; Total space; 0 kB; <Refresh>
- _Domain_
  Input domain; Domain; Number of users; 0 kB; 0; 0; Total number of files; Used space; Domain used space / Total space; <Refresh>
- _Account_
  Input email; Email; 0 kB; 0; Total number of files; Used space; Used space / Domain used space; <Refresh>; <Save as Image...>

**Tab: Sessions**
  Protocol ID IP Host Time Duration Size Value
- _Sessions_
  Service; IP; Value; Type; Session; Status; SMTP POP3 IMAP Instant Messaging VoIP VoIP Calls Web FTP GroupWare WebClient SSL Tunnel Conferences All; Active History; All Server Client; All Success Warning Error; SMTP POP3 IMAP Instant Messaging VoIP VoIP Calls Web FTP GroupWare WebClient SSL Tunnel Conferences All; <Refresh>; <Kill>; <Display Log...>; <Save To File...>

**Tab: Message Queue**
  Created On Size From To Subject Status; <Refresh>; <Delete>; <Send Now>; <Bounce Back>; <Blacklist>; <Whitelist>
- _Message Queue_
  Queue; Max Items; Filter; Outgoing Incoming MDA SMS Retry; Outgoing Incoming MDA SMS Retry

**Tab: Logs**
- _Display Logs_
  Log; Date; From; To; Filter; Local timezone; +0200; Server timezone; +0000; Communication SMTP POP3 IMAP Instant Messaging Instant Messaging Archive Instant Messaging Presence VoIP VoIP Calls VoIP Conferencing SMS Web FTP SOCKS Minger LDAP Collaboration GroupWare GroupWare Notification TeamChat WebDocuments WebClient WebDAV Conferences Security Anti-Spam Anti-Spam Reports Anti-Virus Mobility ActiveSync System Maintenance Authentication Debug Mail Flow Fulltext Search SQL API Performance AD Synchronization Kerberos DNS Directory Cache WS / WCS PHP Error Error; Communication SMTP POP3 IMAP Instant Messaging Instant Messaging Archive Instant Messaging Presence VoIP VoIP Calls VoIP Conferencing SMS Web FTP SOCKS Minger LDAP Collaboration GroupWare GroupWare Notification TeamChat WebDocuments WebClient WebDAV Conferences Security Anti-Spam Anti-Spam Reports Anti-Virus Mobility ActiveSync System Maintenance Authentication Debug Mail Flow Fulltext Search SQL API Performance AD Synchronization Kerberos DNS Directory Cache WS / WCS PHP Error Error; <Refresh>; <Save To File...>; <Clear>; <Find...>; <Explore...>; <Load>; <Delete>

**Tab: Account Statistics**
- _Account Statistics_
  Filter (Eg: <example>); Category; From (yyyy/mm/dd); To (yyyy/mm/dd); Max Items; Accounts Domains; Received Messages # Received Amount MB Sent Messages # Sent Amount MB Sent Out Messages # Sent Out Amount MB; Selection 1 Month 2 Months 1 Quarter 2 Quarters 3 Quarters 1 Year; [ ] Enable account statistics logs; <Refresh>; <Export To File...>; <Save as Image...>

**Tab: Chart**
  Received Messages; 0 kB; Received Amount; Sent Messages; Sent Amount; 0 kB; Sent Out Messages; Sent Out Amount; Last Received; 0 kB; 0 kB; Files Amount; Last Login; Last Sent; Files Count; Created

**Tab: List**
  ID Last Login Last IP Last Host Files # Files Quota Received # Received Sent # Sent Sent Out # Sent Out Created

**Tab: Spam Queues**

**Tab: Quarantine**
  Sender Subject Date Owner Domain
- _General_
  Sender; Owner; Domain; Max Items; <Refresh>; <Add...>; <Whitelist>; <Blacklist>; <Deliver>; <Delete>

**Tab: Whitelist**

**Tab: Blacklist**

**Tab: Greylisting**
  Value Owner Status Date; <Refresh>; <Authorize>; <Delete>
- _General_
  Max Items; Status; Owner; Value; Pending Authorized Expired All

**Tab: Intrusion Prevention**

### Anti-Virus (TAntivirusSettingForm)

**Tab: General**
- _General_
  [ ] Active
- _Updates_
  <Update Now>; [ ] Su; [ ] Mo; [ ] Tu; [ ] We; [ ] Th; [ ] Fr; [ ] Sa; ( ) Once At; ( ) Every (Hours); ( ) Disabled
- _Information_
  Last update date; Last update size; Engine version; Engine type

**Tab: Action**
- _Mail_
  Mode; ( ) Reject infected messages; ( ) Remove infected attachments; ( ) Delete infected messages; [ ] Apply extension filters; [ ] Apply external filters; [ ] Enabled; [ ] Apply antivirus to outgoing messages; [ ] Apply extension filters to archives; ( ) No action (specific content filter needed); [ ] Notify administrator when account is blocked; [ ] Block account who sent virus message
- _GroupWare_
  [ ] Apply extension filters; [ ] Apply external filters; [ ] Enabled; [ ] Apply extension filters to archives
- _FTP_
  [ ] Apply extension filters; [ ] Apply external filters; [ ] Enabled; [ ] Apply extension filters to archives
- _SOCKS / Proxy_
  [ ] Enabled

**Tab: Extension Filters**
- _Extension Filters_
  <Add...>; <Edit...>; <Delete>; Attachment name Action Archived in Sender Recipient

**Tab: External Filters**
- _External Filters_
  <Add...>; <Edit...>; <Delete>; Application Parameters

**Tab: Advanced**
- _Advanced_
  Thread pooling; Maximum file size to process with antivirus; Antivirus bypass file; kB MB GB; <Edit...>; [ ] Reject password protected files; [ ] Disable internal engine
- _Quarantine_
  [ ] Quarantine infected messages to email/directory; ( ) Quarantine infected messages; ( ) Quarantine only infected attachments
- _Notification_
  [ ] Administrator; <Customize...>; <B>; <B>; <Customize...>; [ ] Recipient; [ ] Sender; <B>; <Customize...>
- _Stream Settings (SOCKS, Proxy)_
  Size of data to hold in memory before using large files mode; Percentage of data size to send in large files mode (%); Bypass extension types; kB MB GB; <Start>; <Stop>; <Send EICAR Virus Test Message>

### Rule (TContentFilterItemForm)
  Conditions; Actions; Description; Title; xx

### Executable (TContentExecutableForm)
  Executable; Type; Executable StdCall Library Cdecl Library URL

### And/Or (TContentBool)
  ( ) AND (All conditions must be true); ( ) OR (Some conditions must be true)

### Message Size (TContentSize)
  than; Message size; Lower Greater; kB MB GB

### String Condition (TContentHeader)
- _Condition_
  Function; String; Contains a value from a list (semicolon separated) Contains Matches (RegEx) Starts with Ends with Equals Contains a value from a file or pattern; [ ] NOT; [ ] Match case; [ ] Match whole word only; [ ] Parse XML
- _Multiple Items Matching_
  ( ) All items match; ( ) At Least one item matches; ( ) Convert to single string

### Message (TContentMessageForm)
- _Message_
  From; To; Subject; ( ) Text; <Message templates...>; ( ) Message file; Message type; Email Instant Messaging Email  Instant Messaging

### Edit Message Headers (TContentEditHeader)
- _Headers_
  Action; Header; Value; Add / Edit Delete; <Add>; <Edit>; <Delete>; Action Header Value; [ ] Regex

### Sender / Recipient (TSenderRecipientForm)
- _Sender / Recipient_
  ( ) Sender; ( ) Recipient; ( ) Local; ( ) Remote; Member of; ( ) Ignore; ( ) Account exists; ( ) Account does not exist

### Header/Footer (THeaderFooterForm)
  Header text file; Footer text file; Header HTML file; Footer HTML file; Condition; Top reply text file; Top reply HTML file; [ ] Local to local; [ ] Local to remote; [ ] Remote to remote; [ ] Remote to local; <Configure Top Reply Delimiters>

### TAccountDeleteForm (TAccountDeleteForm)
  <Yes>; <No>

### Export/Import (TContentExportImportForm)
  Filters; [ ] Select All

### Rules (TBWForm)
  Title; <Add...>; <Edit...>; <Delete>; <Edit File...>; <B>; [ ] Select / deselect all; <Copy...>

### Action (TContentActionForm)
- _Action_
  ( ) Accept; ( ) Reject; ( ) Delete; ( ) Spam; ( ) Quarantine

### Catalogs (TCatalogForm)
  Catalogs; <Add...>; <Edit...>; <Delete>

### Catalog Item (TCatalogItemForm)
  Name; Password; Catalog items; Item; Filename; ZIP file name; <Add>; <Edit>; <Delete>; [ ] Folder; [ ] Allow subdirectories; [ ] Folder ZIP file; Item Filename

### Remote Watchdog (TRemoteServerForm)
  <Add...>; <Edit...>; <Delete>; <Schedule...>; <Check Now>; <Copy...>
- _General_
  Report email address; Server is down if unreachable for more than (Min); [ ] Active; [ ] Notify when server is back online; Description Server / URL / DNS Email

### Tasks & Events (TTaskScheduleForm)
  <Add...>; <Edit...>; <Delete>; <Run Now>; <Copy...>; Description Application Parameters

### Permissions (TAccessControlListForm)
  <Apply Changes>
- _Accounts_
  Account; Permissions; <Add...>; <Delete>; Account Access; <Copy...>; None Read Write Owner All Full Custom; <Add...>
- _Access Control_

**Tab: GWAccessSheet**
  Items; [ ] Read; [ ] Write; [ ] Modify; [ ] Delete; Folder; [ ] Read; [ ] Write; [ ] Delete; Admin; [ ] Administer; [ ] Hidden GAL

**Tab: TeamchatAccessSheet**
  Items; [ ] Read; [ ] Write; [ ] Modify; [ ] Delete; Folder; [ ] Read; [ ] Write; [ ] Rename; Admin; [ ] Administer; [ ] Edit Documents; [ ] Delete; [ ] Remove; [ ] Invite

**Tab: IMAPAccessSheet**
  Items; [ ] Read; [ ] Insert; [ ] Write; [ ] Delete; Folder; [ ] Lookup; [ ] Create; [ ] Delete; Admin; [ ] Administer; [ ] Post; [ ] Keep Seen; <Inherit>

### Proxy Server Settings (TProxyForm)

**Tab: General**
- _General_
  Parent proxy; [ ] Active
- _Logging_
  Format; Type; Logging path; Delete logs older than (Days); [ ] Logging; Standard W3C extended; Standard Day

**Tab: Security**
- _Authentication_
  Users (username:password); [ ] Require user authentication
- _Filters_
  <Proxy Filter...>; <Proxy Tunnel Filter...>

### Add Text (TAppendFile)
  Filename; Text; [ ] Always create a new file

### RFC2822 Message Violation (TRFC822ViolationForm)
  [ ] Bare LFs; [ ] EOF inside of the message; [ ] CRLF.CRLF inside of the message; [ ] 0x00 inside of the message; [ ] Change MIME-Version to 1.0

### Antivirus (TContentAVForm)
  [ ] Message contains a virus; [ ] Message does not contain a virus; [ ] Message contains a password protected file; [ ] Message contains attachment with blocked extension

### TCommentForm (TCommentForm)
  Comment

### Extract Attachments (TExtractAttach)
  Directory; [ ] Extract ZIP archives; [ ] Overwrite existing files

### Find Accounts (TAccountSearchForm)
  <Find>
- _Find Accounts_
  Domain: (Name, Description); Account: (Alias, Name, Description); Account type; User Group Resource Mailing List List Server Executable Notification Static Route Catalog Remote Account Any

### Anti-Spam (TSpamEngineForm)
  Reset to template; <Start>; <Stop>; Low Medium High; <Reset>

**Tab: General**

**Tab: General**
- _General_
  Database settings and database maintenance; [ ] Active; <DB Settings...>
- _Updates Schedule_
  At; <Update Now>; [ ] Su; [ ] Mo; [ ] Tu; [ ] We; [ ] Th; [ ] Fr; [ ] Sa; [ ] Enable
- _Information_
  Last update date; Last update version; Last update size

**Tab: Other**
- _Outgoing Messages_
  ( ) Process with full Anti-Spam; ( ) Do not process with Anti-Spam; ( ) Process with Anti-Spam Live! only
- _Other_
  Anti-Spam mode; Local users mode; [ ] Process unknown accounts; User Domain System; Do not quarantine / whitelist / blacklist local users Quarantine / whitelist / blacklist all local users Quarantine / whitelist / blacklist local users from other domains
- _Advanced_
  Thread pooling; Maximum message size to process with antispam; Anti-Spam engine bypass file; kB MB GB; <B>

**Tab: Action**

**Tab: Action**
- _General_
  [ ] Score required to classify message as spam; [ ] Score required to quarantine message; [ ] Score required to refuse incoming message; [ ] Score required to refuse outgoing message; [ ] Score required to block sender of spam message
- _Spam_
  Delete spam messages from spam folders when older than (Days); Default spam folder mode; [ ] Integrate spam folder with IMAP folder; [ ] Add text to Subject of spam message; Use Spam folder Do not use Spam folder
- _Refusal_
  Refuse incoming message action; Archive refused messages to account; Refuse outgoing message action; Delete Reject; Delete Reject; [ ] Notify administrator when account is blocked

**Tab: Reports**
- _Reports_
  From; Sender; Report mode; URL; Log level; Skin; [ ] Enable quarantine reports by default; New items All items; [ ] Enable spam folder reports by default; None Summary Debug Extended; <DB Settings...>
- _General_
  [ ] Active; <Schedule...>; <Run Now>

**Tab: Quarantine**

**Tab: Quarantine**
- _General_
  [ ] Active; <Quarantine...>
- _Options_
  Remove pending messages after (Days); [ ] Deliver expired messages to mailbox as spam
- _Challenge Response_
  Sender; Customization; <Message...>; [ ] Send challenge response email for messages to be quarantined

**Tab: SpamAssassin**

**Tab: SpamAssassin**
- _General_
  SpamAssassin configuration file (local.cf); <Configuration File...>; [ ] Use SURBL; [ ] Active; [ ] Use Razor2
- _Reporting_
  ( ) Report is added to headers and/or subject of the original message; ( ) Generate report message (attach original message to report); ( ) Convert original message to text and attach to report message; [ ] Enable reporting functions
- _Statistics_
  Log daily statistics to file

**Tab: RBL**
- _RBL (Real-time Blackhole List)_
  [ ] Active

**Tab: Anti-Spam Live**

**Tab: Anti-Spam Live**
- _General_
  Score bulk and suspected spam messages; Score confirmed spam messages; Score non-spam messages; [ ] Active
- _Zero-Hour Anti-Virus_
  Suspected virus message action; Confirmed virus message action; Add spam score Delete Reject; Add spam score Delete Reject

**Tab: Black  White List**

**Tab: Blacklist**
- _General_
  Action for blacklisted messages; <Blacklist...>; [ ] Enable blacklist; ( ) Mark as spam; ( ) Delete; ( ) Reject
- _Keywords_
  Score messages containing the specified keywords; Keyword; <Add...>; <Edit...>; <Delete>; [ ] Match whole words only

**Tab: Whitelist**
- _General_
  <Whitelist...>; [ ] Enable whitelist
- _Keywords_
  Keyword; <Add...>; <Edit...>; <Delete>; [ ] Match whole words only
- _Advanced_
  [ ] Whitelist trusted IPs and authenticated sessions; [ ] Whitelist local domain senders; [ ] Whitelist senders in groupware address books; [ ] Whitelist senders in instant messaging server rosters; [ ] Auto whitelist trusted email recipients to database

**Tab: Greylisting**

**Tab: Greylisting**
- _General_
  Allow new session authorization after (Seconds); Expire pending sessions after (Hours); Require new re-authorization of sessions after (Days); Bypass file; SMTP Response; Greylisting mode; Owner mode; [ ] Active; <B>; IP Sender Sender+IP IP+HELO/EHLO; <Greylisting...>; Email Domain; [ ] Adaptive Mode

**Tab: Learning Rules**

**Tab: Learning Rules**
- _General_
  Account Folder Process As; <Add...>; <Edit...>; <Delete>; <Process Now>; <Settings File...>

**Tab: Miscellaneous**

**Tab: Content**
- _Content_
  [ ] Score HTML messages with external images; [ ] Score HTML messages with no text content; [ ] Score HTML messages with different html and text parts; [ ] Score messages containing blank subject and blank body; [ ] Score messages delivered with no intermediary server

**Tab: Charset**
- _Charsets_
  Forbidden charsets; [ ] Score messages with forbidden charsets; [ ] Score messages with missing charsets and non US-ASCII characters

**Tab: Sender**
- _Sender_
  [ ] Score messages where originator's domain does not exist; [ ] Score messages where HELO host does not resolve to remote IP; [ ] Score messages where SMTP callback verification fails

### Time Criteria (TContentTimeForm)
  [ ] Su; [ ] Mo; [ ] Tu; [ ] We; [ ] Th; [ ] Fr; [ ] Sa; [ ] Between times (hh:mm); [ ] Weekdays; [ ] Between dates (yyyy/mm/dd)

### License (TLicenseDialog)
  Type Status Seats Used Seats Renewal Period Recommended; <Activate License...>
- _Information_
  Name; Company; Date; Email; Status; Order ID; Previous Order ID; Reference ID; Address; License Version; <Manage License...>; <Request Support...>

### Task/Event (TTaskScheduleItemForm)
- _General_
  Description; <Schedule...>; ( ) Scheduled Task; ( ) Event; Server started Server stopped Settings changed
- _Action_
  Value; Parameters; Type; Executable StdCall Library Cdecl Library URL; [ ] Send email message; <Message...>; [ ] Perform on master server only

### Remote Item (TRemoteServerWatchdogItemForm)
- _General_
  Report address; Schedule (Leave empty to use the global schedule); Description; <Schedule...>; [ ] Active
- _Server Monitor_
  Server down if unreachable for more than (Min); Server port; Server send string; Server result regex; Server
- _URL / DNS Watcher_
  Download to file; URL / DNS

### ETRN / ATRN Item (TETRNClientForm)
- _ETRN / ATRN Item_
  Description; Hostname; Domain; User; Password; [ ] ATRN

### Service (TServiceItemForm)

**Tab: Properties**
- _Service IP Addresses_
  IP Address Port SSL Certificate; <Add...>; <Edit...>; <Delete>
- _Ports_
  Basic port; SSL Port; 2nd basic port; Service; Module Startup; Name (Module); Automatic Manual
- _All Services_

**Tab: SOCKS**

**Tab: LDAP**

**Tab: Logging**
- _Traffic Logging_
  [ ] Active

**Tab: Access**
- _All Services_
  [ ] Restrict access to all services
- _Access_
  Access type; Deny Grant; IP Address; <Add...>; <Delete>

**Tab: Other**
- _Other_
  Server thread cache; Maximum number of outgoing connections; Maximum number of incoming connections; Maximum transfer bandwidth (kB/s)
- _Monitor_
  Alert if service data transferred increased by (Multiplier); Alert if service connections increased by (Multiplier)

### IP Address (TIPAddressForm)
- _IP Address_
  IP Address; Port; Certificate; CA File (optional); [ ] SSL; [ ] Require and verify peer certificate

### Patterns (TPatternsForm)
  <Add...>; <Edit...>; <Delete>; Minutes Hours; Pattern Items

### OAuth Providers (TOAuthProvidersForm)
  <Add...>; <Edit...>; <Delete>; Client ID OAuth Provider Description Redirect URI Auth Type

### Pattern (TPatternItemForm)
- _Pattern_
  Name; Items

### OAuth Provider Wizard (TOAuthProviderItemForm)
  Please enter the details of an external Application (OAuth Provider) that should be granted access to IceWarp Server API automatically via OAuth.; OAuth Provider; Description; Redirect URI; Auth Type; Standard Mobile SinglePage

### OAuth Secret (TOAuthProviderSecretForm)
  The Client ID and Client Secret need to be configured in the Application (OAuth Provider) that is being granted access to IceWarp Server API.; Please copy the ID and Secret via clipboard now to keep them safe. They cannot be displayed any more.; Client ID; Client Secret

### Web Service (TWebServiceForm)
- _General_
  <Add...>; <Edit...>; <Delete>; <Edit File...>; <Copy...>; Web Site Description Path Default Settings; <Start>; <Stop>

### Web Site (TWebHostForm)

**Tab: Web Site**
- _Web Site_
  Host; Description; Home directory; IP Address; ( ) Use default settings; ( ) Use custom settings; [ ] Active
- _W3C Logging_
  Logging file path; Delete logs older than (Days); [ ] Enable W3C logging

**Tab: Options**
- _Security_
  [ ] Run scripts; [ ] Directory content listing; [ ] Read; [ ] Write; [ ] Execute; [ ] WebDAV
- _Options_
  Maximum connections

**Tab: Access**
- _Access_
  URI IP Username Access; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Scripting**
- _Scripting_
  Extension Application Parameters; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: MIME**
- _MIME_
  Extension MIME Compress; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Documents**
- _Default Documents_
  Document; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Error Responses**
- _Error Responses_
  Error Source Regex Value; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: HTTP Header**
- _Expiration_
  ( ) None; ( ) Immediate; ( ) After minutes (Min)
- _Custom HTTP Header Items_
  Header Value; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Rewrite**
- _Rewrite_
  Source Destination RegEx; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Directory Aliases**
- _Directory Aliases_
  Alias Path; <Add...>; <Edit...>; <Delete>; <Copy...>

### Input (TInputFieldsForm)
- _Group_
  Item; Value; Select; [ ] Checkbox

### Members (TListMembersForm)
  Member Parameters; <Add...>; <Edit...>; <Delete>; <Text File...>

### Member (TMemberItemForm)
- _Member_
  <Select...>
- _Access_
  [ ] Default; [ ] Post; [ ] Digest; [ ] Receive
- _Parameters_

### Routing (TRedirectForm)
  Source Destination Hostname; <Add...>; <Edit...>; <Delete>; <Edit File...>; <Copy...>

### External Filters (TExternalFiltersForm)
  Title Module; <Add...>; <Edit...>; <Delete>; <B>

### External Filter (TExternalFilterItemForm)
- _External Filter_
  Title; Module; Message; SMTP Message; [ ] Enabled

### Relay IPs (TIPRelayForm)
  IP Address Comment; <Add...>; <Edit...>; <Delete>; <Edit File...>

### SSL Tunnel (TSSLTunnelForm)
  Source Source Cert Destination Dest. Cert Description; <Add...>; <Edit...>; <Delete>; <Edit File...>; <Copy...>

### Generate Password (TPassGenForm)
- _Password_
  Password; <Generate>

### Certificates (TCertificatesForm)

**Tab: Server Certificates**
  Type Hostname IP Expiration; <Add/Create...>; <Properties...>; <Delete>; <Reissue...>; <Set as Default>

**Tab: CA Certificates**
  Organization Unit Organization Subject Expiration Country Bits Fingerprint; <Add...>; <Delete>

**Tab: Secure Destinations**
  Hostname Subject Issuer Fingerprint; <Delete>; <Add...>; <Edit...>

### Domain Alias (TSubDomainsForm)
  Domain Alias; <Add...>; <Edit...>; <Delete>

### Load Balancing (TLoadBalanceForm)

**Tab: Load Balancing**
- _Directories_
  Config; Anti-Spam; GroupWare
- _General_
  Server ID; Master host; Slave hosts; [ ] This server operates in master mode; [ ] Automatically check if configuration has been changed and reload
- _Other_
  Remote logon; IP binding; Hostname; <Settings File...>

### Fulltext Search (TFulltextSearchForm)

**Tab: Fulltext Search**
- _General_
  [ ] Enable fulltext search in IceWarp
- _Scanner service_
  ( ) Run Scanner service locally on port; ( ) Connect to remote Scanner service
- _Database service_
  Index storage folder; ( ) Run Database service locally on port; ( ) Connect to remote Database service
- _Documents conversion service_
  ( ) Run Documents conversion service locally on port; ( ) Connect to remote Documents conversion service; ( ) Disable Documents conversion service

### Tarpitted IPs (TTarpitForm)
  IP Host Reason Expires; <Remove>; <Remove All Expired>; <Remove All>; <Add...>; <Refresh>
- _General_
  IP

### FTP Services (TFTPServicesForm)

**Tab: General**
- _Sites_
  <Add...>; <Edit...>; <Delete>; <Copy...>; FTP Site Description Path
- _General_
  System account settings; [ ] Active; <Settings...>

**Tab: Synchronization**
  Name Count List; Name Source Type Source Path Destination Type Destination Path; <Add...>; <Edit...>; <Delete>; <Sync Now>; <Copy...>; <Logs...>; ( ) Items; ( ) Groups; <Start>; <Stop>

### FTP Service (TFTPServiceItemForm)

**Tab: FTP Site**
- _FTP Site_
  Site; Description; Home directory; IP Address; [ ] Active
- _W3C Logging_
  Logging file path; Delete logs older than (Days); [ ] Enable W3C logging

**Tab: Users**
- _Users_
  User Name Group; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Groups**
- _Groups_
  Group Description; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Options**
- _Welcome Message_
- _Options_
  Maximum connected users; Passive port range from; Passive port range to; Maximum connections from single IP address; Passive mode external IP address (If not supported by firewall); Passive mode local network (Local IP address will be used); [ ] Require OTP authentication (S/KEY password encryption)

**Tab: Access**
- _IP Access_
  IP Access; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Aliases**
- _Directory Aliases_
  Alias Path; <Add...>; <Edit...>; <Delete>; <Copy...>

### User (TFTPUserForm)
  <Inherit>

**Tab: User**
- _General_
  Username; Name; Type; Password; Account; Group; Local System Anonymous; Home directory

**Tab: Group**
- _General_
  Name; Description; Home directory
- _System Integration_
  Restrict to; [ ] Integrate with system accounts

**Tab: Permissions**
- _Permissions_
  Path Permissions; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Options**
- _Options_
  Download speed limit (kB/s); Upload speed limit (kB/s); Download amount limit (kB/Day); Upload amount limit (kB/Day); Upload / download ratio

### Path Permissions (TFTPPermissionsForm)
- _Path_
  Relative; Full (optional); [ ] Apply to subfolders
- _Read_
  [ ] Get; [ ] Access directory; [ ] List
- _Write_
  [ ] Put; [ ] Rename; [ ] Append; [ ] Make directory
- _Delete_
  [ ] Remove directory; [ ] Delete
- _Size_
  Maximum directory size; kB MB GB

### Domain Admin Rights (TDomainAdminForm)
- _Account Management  Rights_
  [ ] User; [ ] Mailing list; [ ] List server; [ ] Executable; [ ] Notification; [ ] Remote account; [ ] Static route; [ ] Catalog; [ ] Disable mailbox view; [ ] Group; [ ] Spam queue; [ ] Resource; [ ] Restricted privileges; <Advanced...>

### Connections Manager (TConnMgrForm)
  <Add...>; <Edit...>; <Delete>; <Connect>; <Quick Connect...>; <Close>; <Import...>; <Export...>; Description Server Username Quick ID

### Migration (TMigrateForm)

**Tab: General**
- _General_
  Source host; Migration account; Log file; Access Mode; TLS/SSL; Post migrate script; [ ] Do not use X-Envelope-To header; [ ] Do not process Received header; ( ) Extended recipient resolving; ( ) Standard; [ ] Multi domain migration (Requires unique domain IP binding); POP3 IMAP Both; ( ) Username; [ ] Migrate passwords only; Detect TLS/SSL Direct TLS/SSL Disable TLS/SSL

**Tab: Manual**
- _Manual_
  Username; Password; Bulk file; Domain; Migrate accounts and their messages; Migrate messages for existing accounts; ( ) Single user; ( ) Bulk user; <Migrate Messages>; <Migrate Accounts>

**Tab: Statistics**
- _Statistics_
  Total number of migrated mailboxes; Number of aliases created; Number of messages migrated; Start of migration; Last migrated mailbox; 0; 0; 0; 0; Number of migration errors

**Tab: Logs**
- _Logs_
  <Reload>; <Clear>; <Finish Migration>; <Start>; <Stop>

### Synchronization (TFTPSyncForm)
- _General_
  Description; Log File; Synchronization; Group; [ ] Recursive (Synchronize subdirectories); One-way Simple One-way Clone (Exact image) Two-way
- _Source_
  Type; Directory; Server; Username; Password; Ignore List; File Check; FTP Directory
- _Destination_
  Directory; Ignore List; File Check; Type; Server; Username; Password; FTP Directory
- _Schedule_
  [ ] Su; [ ] Mo; [ ] Tu; [ ] We; [ ] Th; [ ] Fr; [ ] Sa; ( ) Once At; ( ) Every; ( ) Disabled; Minute(s) Hour(s) Day(s)

### SIP Tabs (TSIPRulesForm)

**Tab: Dial Plan**
  <Add...>; <Edit...>; <Delete>; <Copy...>; <Export Numbers To CSV...>; Description Number Type Target Forwarding Time Forwarding Target

**Tab: Devices**
  Name Login User Caller ID Location; <Add...>; <Edit...>; <Delete>

**Tab: Extensions**
  Number Name Location; <Add...>; <Edit...>; <Delete>

**Tab: Queues**
  Number Name Location Members; <Add...>; <Edit...>; <Delete>

### Rule (TSIPRuleForm)

**Tab: Rule**
- _General_
  Description; Number; Target; Type; [ ] Active; Hunt Groups (Simultaneous) Circular Hunting (Round Robin) Set Call Forwarding Redial Last Number Call Pickup DTMF Relay Call Cancel; Equals Matches (RegEx) Starts with Ends with Contains; [ ] Strip number from target
- _Forward_
  Forward After (Sec); Forward To

**Tab: Advanced**
- _Advanced_
  Time Filter; Trunk; [ ] Apply if URI not registered in the location service; None Call from trunk Call not from trunk

### SIP Trunks (TSIPGatewaysForm)
  Title Server User Registered; <Add...>; <Edit...>; <Delete>; <Save...>; <Load...>; <Copy...>

### SIP Trunk (TSIPGatewayForm)

**Tab: General**
- _General_
  Title; Domain; Username; Password; Proxy; [ ] Active
- _Options_
  Expiration (Sec); Max number of simultaneous calls; Contact header; [ ] Rewrite From header with; [ ] Rewrite To header; [ ] Do not REGISTER this trunk (registration is not required); [ ] Do not use NAT Traversal for this trunk; [ ] Rewrite Contact header

**Tab: Outgoing**
- _Rules_
  Description Number Target; <Add...>; <Delete>; <Edit...>; <Copy...>
- _Users_
  User; User; <Add...>; <Delete>; [ ] Restrict to registered users

**Tab: Incoming**
- _Incoming_
  Number; Number; <Add...>; <Delete>

### Select Item (TAccountSelectForm)
- _Item_
  <Select Domain>; <Select Account>; Item Name; Domain; Account type; Search/Filter; User Group Resource Mailing List List Server Executable Notification Static Route Catalog Any; <X>; <Add Remote Group>

### Secure Connection (TSecuredConnForm)
- _Secure Connection_
  Hostname; Subject; Issuer; Fingerprint; <Import...>

### Route (TRouteForm)
- _Route_
  Source; Destination; Hostname; [ ] Local recipients only; [ ] Skip rules; [ ] Sender must be authenticated; [ ] Local sender only; [ ] Match sender instead of recipient (Sender is Source)

### Public Folders (TGlobalGWForm)
  Name Account; <Edit...>; <Delete>

### Public Folder (TGWAccountForm)

**Tab: Public Folder**
- _Public Folder_
  Folder name; Root IMAP Folder; [ ] The Root IMAP Folder is only a folder container and cannot be selected

**Tab: Permissions**

### Groups (TUserGroupsForm)
  Item Parameters; <Add...>; <Delete>; <Edit...>; ( ) Groups; ( ) Mailing Lists

### Mail Archive (TMailArchiveForm)
- _General_
  Archive to directory; Directory trailer path; [ ] Active; [ ] Integrate archive with IMAP folder
- _Options_
  Archive messages; Forward archived messages to; Received and sent messages to Inbox and Sent folder Received messages to Inbox folder Received and sent messages to root folder Received messages to root folder Deleted messages; [ ] Do not archive spam; [ ] Do not archive RSS
- _Backup  Expiration_
  Delete backup files older than (Days); Password protection; Delete messages from archive older than (Days); [ ] Backup deleted messages to file

### Mail Archive customization for domain (TMailArchiveDomainForm)
- _General_
  [ ] Use custom archive settings; [ ] Integrate archive with IMAP folder
- _Options_
  Archive messages; Forward archived messages to; Received and sent messages to Inbox and Sent folder Received messages to Inbox folder Received and sent messages to root folder Received messages to root folder Deleted messages; [ ] Do not archive spam; [ ] Do not archive RSS
- _Backup  Expiration_
  Delete messages from archive older than (Days); <Save>

### Folders (TContentMoveToFolderForm)
  <Reset Global Address List (GAL) Flag>; <Permissions...>; <Set as Global Address List (GAL)>; <Folder Synchronization>; <Auto subscribe>; <TeamChat plugins>; Folder

### Hosts (TDNSBLHostForm)
  Host; <Add...>; <Delete>

### DNSBL (TDNSBLHostItem)
- _DNSBL_
  Host

### Message Priority (TContentPriorityForm)
- _Priority_
  Priority; Highest High Normal Low Lowest

### Spam Administrator Mailboxes (TSpamMailboxesForm)
  <Add...>; <Delete>; Account / Domain

### Learning Rule (TASQueueItemForm)
- _Learning Rule_
  Account; Folder; Process as; Blacklist Whitelist Bayes - Add - Spam Bayes - Add - Genuine Bayes - Change - Spam->Genuine Bayes - Change - Genuine->Spam

### Bypass (TBypassForm)
  <Add...>; <Edit...>; <Delete>; Type Item Comment; <Text File...>

### Bypass Item (TBypassItemForm)
- _Item_
  Type; Value; Comment; All Sender Recipient Local Sender Trusted Session DNS A IP / Pattern DNSWL File Local Port

### Delivery Retry Intervals (TRetryIntervalForm)
- _Intervals_
  # Minutes; <Add...>; <Edit...>; <Delete>

### Account Templates (TAccountTemplateForm)
  <Add...>; <Edit...>; <Delete>; <Copy...>; Name Type Default

### Template (TTemplateItemForm)
  <Clear>; <Clear All>
- _Template_
  Name; Type; [ ] Default

### Message Flags (TContentMessageFlags)
- _Flags_
  Custom flags (use "," as a separator); [ ] Flagged; [ ] Seen; [ ] Junk; [ ] NonJunk; [ ] Label1; [ ] Label2; [ ] Label3; [ ] Label4; [ ] Label5; [ ] Label6

### Forward To (TContentForwardTo)
- _Forward To_
  Email Address; [ ] Forward as attachment

### Access (TWebAccessForm)
- _General_
  IP; URI; Access; Deny Grant; [ ] Not; [ ] Basic HTTP Authentication; [ ] Kerberos / SSO HTTP Authentication; ( ) User is authenticated independently; ( ) User is authenticated against system accounts; [ ] Require client certificate
- _System related_
  User condition; [ ] User is administrator; [ ] User is domain administrator
- _Independent_
  Username; Password; Kerberos service; Kerberos keytab

### Push (TSyncMLPushForm)
- _General_
  [ ] Active
- _Devices_
  Number Carrier Active; <Add...>; <Edit...>; <Delete>

### Device (TSyncMLPushDeviceForm)
- _Folders_
  Folder Folder Type Sync Type; <Edit...>; <Send Config SMS>
- _Device_
  Transport; Number; Client; [ ] Active; SMS TCP; Funambol Nokia Sony Ericsson Synthesis; [ ] SSL

### SMS Service (TSMSGatewaysForm)

**Tab: General**
- _General_
  URL; System account settings; [ ] Active; <Settings...>
- _Gateways_
  ID Description Type; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Users**
- _Accounts_
  Account Description Limit Sent Last Sent Previous Month Expires; <Add...>; <Edit...>; <Delete>; <Copy...>

**Tab: Outgoing Messages**

**Tab: Incoming Messages**
- _Delivery_
  Keep the records for; Conflict message sent back to sender when more than one record exists; [ ] Deliver according to #email# in received messages; [ ] Deliver to original sender of received reply message (keep a list of sent messages); Minute(s) Hour(s) Day(s); <Start>; <Stop>

### SMS Gateway (TSMSGatewayForm)
  Description; Type; Device; PIN / Password; SMS Center; ID; E-mail From; Template; GSM Modem HTTP Request; COM1 COM2 COM3 COM4 IceWarp HTTP Gateway Clickatell HTTP Gateway New Clickatell HTTP Gateway (text only) Routo HTTP Gateway O2 CZ HTTP Gateway O2 SK (smstools.sk) MDtech HTTP Gateway SMSCEL - BR (<example>.br) Human - BR (<example>.br) GTX-Messaging HTTP Gateway; [ ] Active

### SSL Tunnel (TSSLTunnelDialog)
- _SSL Tunnel_
  Description; Destination Certificate; Source Certificate; Rules; Source; Destination; CA File (optional); SSL; SSL; [ ] Active; [ ] Require and verify peer certificate; SSL

### Limits (TSmtpLimitsForm)
  <Add...>; <Edit...>; <Delete>; Domain Value

### Folders (TSubFolderACLForm)
- _Account_
  Description; Password; User; [ ] Active; <Inherit>
- _Options_
  Expire; Monthly messages limit; Number of sent messages this month (Auto adjusted); Gateway; Number of sent messages previous month (Auto adjusted); Last sent; xxx

### SmartAttach (TContentSmartAttachForm)
- _SmartAttach_
  Account; Files Folder; Expiration (Days); Insert email attachments to GroupWare, strip them from email and add a header / footer with links to attachments in GroupWare (SmartAttach).; <Header / Footer...>

### File Manager (TFileManagerForm)
  >; <F10 Quit>; <F3 View...>; <F4 Edit...>; <F5 Copy...>; <F8 Delete>; x; File Size Date; x; File Size Date; <F6 Move...>; <F7 Create...>; Output Panel; <Close>; <Clear>

### ActiveSync Devices (TActiveSyncDevicesForm)
- _Filters_
  Account; Model; Type; OS; Protocol; Status; All 2.5 12.0 12.1 14.0 14.1 16.0 16.1; All Allowed Blocked Quarantined; <Clean>; <Refresh>
- _Policies_
  ---; Use server rules Allow Block Quarantine; Account Device Name Device Type Device Model Device OS Protocol Version Registered Last Sync Remote Wipe Status; <Manage Device...>; <Allow Device>; <Block Device>; <Delete Device>; <Rule for similiar devices...>

### ABQ (TActiveSyncRulesForm)
- _Rules_
  Global Rule; <New Device Settings...>; Allow Block Quarantine; Characteristic Value Description Settings; <Add...>; <Edit...>; <Delete>

### Rule (TActiveSyncRuleForm)
- _General_
  Description; Action; Value; Characteristic; Allow Block Quarantine; [ ] Active; Device Type Device Model Operating System
- _Settings_
  (not defined); <New Device Settings...>

### Policies (TActiveSyncPoliciesForm)
  <Save>; <Apply Higher Level Policies>

**Tab: Security**
  [ ] Require password on device; [ ] Minimum password length (characters); [ ] Require both numbers and letters; [ ] Inactivity time (Minutes); [ ] Wipe device after failed (attempts); [ ] Refresh settings on the device (Hours); [ ] Allow access to devices that do not support security settings; [ ] Require encryption on device; [ ] Require encryption on storage card; [ ] Disable simple password; [ ] Enable password recovery; [ ] Enforce password history (items); [ ] Password expiration (Days); 1 2 3 4; [ ] Minimum number of character sets

**Tab: Synchronization**
- _Mail_
  [ ] Past Mail items; [ ] Truncate Mail size to; [ ] Disable HTML-formatted Mail; [ ] Disable attachments to be downloaded to device; [ ] Maximum attachment size; All One day Three days One week Two weeks One month; kB MB; kB MB
- _General_
  [ ] Disable Direct Push when roaming
- _Calendar_
  [ ] Past Calendar events; All Two weeks One month Three months Six months

**Tab: Device**
  Actual protocol version; Disable; 2.5 12.0 12.1 14.0 14.1 16.0 16.1; [ ] Bluetooth; [ ] Camera; [ ] Desktop synchronization; [ ] Infrared; [ ] Internet sharing from device; [ ] POP/IMAP mails; [ ] Remote desktop from device; [ ] Removable storage; [ ] Text messaging; [ ] Wi-Fi; Completely Allow hands-free profile; [ ] Maximum allowed protocol version; [ ] Maximum number of devices per user

**Tab: Device Applications**
  Disable; [ ] Browser; [ ] Consumer email; [ ] Unsigned applications; [ ] Unsigned installation packages

### Device Settings (TActiveSyncSettingsForm)
  <Save>

**Tab: Folders**
- _Special Folders_
  [ ] Archive; [ ] Public folders; [ ] Shared folders
- _Private folders_
  GroupWare Folders; Mail Folders; Default folders only All folders All with GroupWare as email; Default folders only All folders

**Tab: Synchronization**
- _Mail_
  [ ] Past Mail items; All One day Three days One week Two weeks One month
- _Calendar_
  [ ] Past Calendar events; All Two weeks One month Three months Six months
- _Tasks_
  Synchronization type; [ ] Sync Tasks as Calendar events; All tasks Incomplete tasks only; New calendar folders Merge to default calendar folder
- _Notes_
  Synchronization type; [ ] Sync Notes as; Events Tasks Tasks  Notes (Android app); New folders Merge to default folder

**Tab: Device**
- _Info_
  Device Id; Device Model; <Logs...>
- _Remote Wipe_
  <Soft Wipe>; <Hard Wipe>; <Device Policies...>; <Reset>

### Directory service (TGALSyncLDAPForm)
- _Server_
  Server lookup type; Hostname; Username; Password; Backup hostname; Use hostname Use DNS SRV lookup Use DNS SRV lookup + SSL; <Test Connection...>; <Synchronize Now>
- _Advanced_
  DN; Filter; LDAP server type; user; Active Directory Generic LDAP

### Rename Default Folders (TGWFolderWizardForm)
  Accounts; Language; Domains; <Select...>; <Rename Folders>; <Close>; <Select...>
- _GroupWare default folders_
  Documents; Journals; Notes; Tasks; Contacts; Calendar
- _WebClient default folders_
  Drafts; Sent; Trash

### License server unreachable (TLicenseOfflineForm)
  Reference ID; License retrieval error; <Close>; <Export License...>; The license server http://<example>/ is unreachable. Please check your DNS settings, internet connection and firewall. If problems still persist export the license to a file and follow the instructions on our website. In order to export your license, click "Export License" and visit IceWarp website, navigation Home>Purchase>Online License Retrieval. Once you have obtained your new license from our website, use "Activate License."; Unknown license error: [%s] The version of IceWarp Server is too old. License cannot be processed online, please visit the IceWarp website, navigation Home>Purchase to finish this process offline, or contact your IceWarp representative. Order ID is not valid, please use another one which you have obtained during license purchase or from your IceWarp representative. It is not possible to activate your license any more. All allowed activations have already been processed. IceWarp Server license is in trial mode or has not been activated yet. Online license processing cannot be finished. Activation process cannot be finished. The product which you have tried to activate is not included within the license of your IceWarp Server. Your license retrieval exceeds maximum allowed tries. Check status at IceWarp website navigation Home>Purchase>Online License Retrieval and contact your license supplier. Your license was not approved for delivery and can not be retrieved. Check status at IceWarp website navigation Home>Purchase>Online License Retrieval or contact your license supplier.

### License (TLicenseForm)

**Tab: License**
  This product is properly registered. License subscription expires on %s.; License subscription for this product has ended. You may only access your data off-line, synchronization and sending is disabled. Once the subscription is renewed, restart the application in order to continue using the product without limitations, including all your previous data and settings. Please contact system administrator for a new license or refer to this knowledge base article on how to renew the license: http://<example>/; This product is properly registered. License subscription never expires.; You can get free upgrades till %s.; This product is running in 30-day trial. The evaluation expires in %s days.; This product is running in 30-day trial. The evaluation has expired.; License subscription is no longer valid for this product version.

**Tab: Online Activation**
  Activation Key; Identification Key; 1. Acquire your activation key from WebClient by going to [Options - Licenses] or contact your server administrator. 2. In order to obtain the license, enter the activation key into the below field and press "Activate License."; <Activate License>

**Tab: Online Activation**
  Order ID; In order to complete the online activation, please enter your Order ID below and click the "Activate License" button. This Order ID was provided to you upon completion of your license purchase via email and has the following format: Example order ID: USA20091006-155703-33335 If you do not have your Order ID you can contact your license supplier to have it sent again.; <Activate License>

**Tab: Enter License Offline**
  If you have already generated a license.xml file through the web site you may enter it here to activate the license. To enter the license.xml file click the "Enter License File" button below and browse to the license.xml file.; <Enter License File...>

**Tab: Activation Keys**
  Activation Key; License; Description; Allowed activation count; Activation Key enables user to properly license selected client application. Once generated, it is available to user through WebClient interface or via SmartSync request from client application.; Outlook Sync Desktop Client; <Generate Key>; <Send Key To User By Email>
- _Mail Labels_
  Activation Key for %0:s; Please find the Activation Key for %0:s below. You can download %0:s and its documentation from %1:s. This Activation Key is required to activate %0:s and you are allowed to use this key for activation of the product on %2:s computer(s). %3:s If you are not connected to the Internet or Online Activation fails for any reason, you can activate your %0:s using "Enter License Offline" option. License file required for this method can be obtained at: http://<example>/license/activate_client_license.php Activation Key: %4:s; a) Install IceWarp Outlook Sync to the desktop computer with Microsoft Outlook. b) Open menu "Help" in Microsoft Outlook and select "IceWarp License". c) Paste the Activation Key below into the tab "Online Activation".; a) Install IceWarp Desktop Client

### Administrator Login (TConfigLoginForm)
  Administrator; Password

### SQL Manager (TSQLManagerForm)
- _SQL_
  SQL History; Database; Accounts Anti-Spam GroupWare Directory Cache ActiveSync Spam Reports WebClient; <Database...>; <Execute>; <Apply>; <Update>; <Delete>; <SQL...>; <Export...>; <Analyze SQL Logs...>

### DNS Tool (TDNSToolForm)

**Tab: Query**
  Name TTL Class Type Length Result
- _Query_
  Query; Type; Host address (A) IPv6 Host address (AAAA) Mail exchange (MX) Text entries (TXT) Domain name pointer (PTR) Name server (NS) Start of a zone of authority (SOA) Canonical name (CNAME) Naming authority pointer (NAPTR) Location of services (SRV) DNSSEC public key (DNSKEY) DNSSEC signature (RRSIG) DNSSEC delegation signer (DS) TLS authentication (TLSA) All records (ALL); <Lookup>; <To Clipboard>

**Tab: Test**
- _Test_
  Rounds; <Test>; <Stop>
- _DNS Settings_
  DNS; Timeout (Sec); [ ] Cache; [ ] DNSSEC

### Extension / Queue (TSIPExtensionForm)
- _User_
  Name; Number; Email; Location; Caller ID; Call Forwarding; Members

### Device (TSIPDeviceForm)
- _Device_
  Name; User; Location; Caller ID; Login; Password; IP; Note

### API Console (TAPIListForm)
  Filter; Name Type Value Comment; <Export...>; <Import...>

### Select Folder (TContentCopyMoveToFolderDialogForm)
  Full path; Relative path; Account; Relative path; ( ) Specific folder on disk; ( ) Folder in mailbox of each local recipient; ( ) Folder in mailbox of specific account; [ ] Apply recursively

### Policies (TOutlookSyncProvisionsForm)
  Policy inherited from domain settings

**Tab: Login credentials**
- _Login_
  [ ] Line security; Plain STARTTLS SSL; [ ] Authentication method; Cram MD5 Plain; [ ] Login port; [ ] Do not show login errors; [ ] Do not show connection errors

**Tab: Advanced**
- _Synchronization_
  [ ] Folder synchronization threshold (messages in folder); [ ] Threshold for full download (MB); [ ] Download files fully; Custom Headers Full; [ ] Skip trash folder startup check; [ ] Disable TNEF

**Tab: Synchronization**
- _Synchronization frequency_
  [ ] Synchronize selected priority folders after N minutes; [ ] Synchronize selected standard folders after N minutes; [ ] Synchronize folder structure after N minutes
- _Synchronization exceptions_
  [ ] Synchronize content of the selected folders immediately after local change is detected; [ ] Synchronize GAL automatically; [ ] Do not show progress; [ ] Automatically revert changes in read only folders

**Tab: Appearance**
- _Address Books_
  [ ] Display Address Book names as; Numbered structure Folder name only Full folder path Outlook native
- _New mail options_
  [ ] Show desktop notification; [ ] Play default sound; Hide notification after (seconds)

**Tab: License and updates**
- _Updates_
  [ ] Check for updates

**Tab: Logs**
- _Logs_
  [ ] Logging level; Errors only Debug; [ ] Delete logs; Delete after specified days; <Apply Higher Level Policies>; <Save>; ( ) Force settings; ( ) Set as default

### TDialogLogForm (TDialogLogForm)
  ---; <Yes>; <No>; ---

### Extension Filters (TAvExtensionFilterExceptionForm)
  Attachment Name (Mask); [ ] Archived in (Mask); [ ] Sender/ Recipient; ( ) Sender All Local Remote; ( ) Recipient All Local Remote; ( ) Action Block Not Block

### WelcomeMessageEditorForm (TWelcomeMessageEditorForm)
- _Welcome Message_
  Domain; Message; Path; [ ] Enabled

### Max Parallel Connections Exceptions (TMaxParConBypassForm)
- _Bypass_
  IP / Range Max Connections; <Add...>; <Edit...>; <Delete>

### Create/Add Certificate (TCertificateWizardForm)
  ( ) Add Existing Certificate; Choose if you already have an SSL server certificate ready.; Generate a certificate request for use with your favorite certificate provider. Reissue if expiration is due or more domains are added.; A free certificate from Let's Encrypt certification authority. Never expires and needs a reissue only if new domains are added.; A free certificate not verified by any certification authority. Use if security is not a big concern. Reissue as often as needed.; Common name (FQDN); Email; Organization; Organization unit; City; State (e.g. California); Country (e.g. US); Email; Certificate validity (Days); Bits; CN; Choose existing SSL certificate; Choose where to store the created S/MIME certificate; ( ) Generate Private/Public key pair; ( ) Reuse Private/public key pair; <Next>; <Back>

### Certificate Properties (TCertificateInfoForm)

**Tab: CSR**
  This is a Certificate Signing Request (CSR). CSR needs to be provided to a certificate authority. Once the validation process is finished, bind the certificate received from the authority with the original CSR.; Export CSR; <Export>; Bind certificate; Bind CA certificate

**Tab: IP Binding**
  IP Address; ( ) All IP addresses; ( ) Selected IP addresses; <Add>; <Delete>

**Tab: Details**
  Fingerprint; Bitness; Expiration; Subject; 1 2 3 4; Issuer; 1 2 3 4

**Tab: Domains**
  Certificate Domains

**Tab: Errors**
  Certification Failure; Verification failed for; Last Certification Attempt; Error

**Tab: Export**
  Export Certificate; <Export>; Export Private Key; <Export>; <Save>

### TeamChat Plugins (TTeamChatPluginsForm)
  Plugin Version Status Description; <Add...>; <Edit...>; <Delete>; <Disable>; <Reload plugins>

### TeamChat Plugins (TTeamChatPluginsSubscriptionForm)
  Plugin Language Configuration User configuration Account; <Add...>; <Delete>

### TeamChat Plugins (TTeamChatPluginsSubscriptionForm)
  Plugin Group Language Configuration User configuration Account; <Add...>; <Delete>

### TeamChat Plugins (TTeamChatPluginsSubscriptionForm)
  Plugin Group Folder Language Configuration User configuration Account; <Add...>; <Delete>

### TeamChat Plugins (TTeamChatPluginsSubscriptionForm)
  Plugin Group Folder Language Configuration User configuration Account Inherited; <Add...>; <Delete>

### Global configuration (TTeamChatConfigsForm)
  Configuration; <Add...>; <Edit...>; <Delete>; Language; Account; <Everyone>

### TeamChatPluginAddWizard (TTeamChatPluginAddWizard)
  << Back>; <Next >>

**Tab: Page1PluginType**
  Plugin type; Executable StdCall Library Cdecl Library URL

**Tab: Page2BasicConfig**

**Tab: Page2Page1Exe**
  Path to executale; Optional parameters

**Tab: Page2Page2Dll**
  Path to library

**Tab: Page2Page3Url**
  Plugin URL

**Tab: Page3DetailConfig**
  Plugin name; Description; Working directory

**Tab: Page4ServerToken**
  Server token; Associated user; <example>; <Generate...>; <Validate>

**Tab: Page5DefaultConfig**
  It's necessary to create a default plugin configuration.; Default plugin configuration name; <Create>

**Tab: Page6EditConfig**
  Plugin configurations

**Tab: Page7Final**
  Setup of the TeamChat plugin is now complete. Press Finish to save it.; You can add more folder subscriptions and configurations via the group's Permissions dialog.; The new plugin is currently disabled.; [ ] Enable plugin

### TeamChat plugin subscription (TTeamChatPluginSubscriptionWizard)
  << Back>; <Next >>

**Tab: Page1Subscribe**
- _Group subscription details_
  ( ) Subscribe to all group rooms; ( ) Subscribe just to one room
- _Plugin subscription type_
  ( ) Subscribe plugin to all rooms on server; ( ) Subscribe to group; Plugin name

**Tab: Page2Configuration**

### Sent directly to user (TContentDirectMessageForm)
  [ ] User is the only recipient; [ ] Check user in To header; [ ] Check user in Cc header; [ ] Check user in Bcc header; <Ok>

### Account limits per plan (TPlanAccountLimitsForm)
  <Ok>
- _Plan Details_
  Upper limit of users; No limit set

### Form1 (TSmartDiscoverForm)
  <Set All to New Domain Name...>; Public Hostname
- _URL_
  MobileSync (ActiveSync); Anti-Spam Reports; SMS; Internet Calendar; Free / Busy; WebAdmin; WebClient; WebDAV  SmartAttach; Install; TeamChat API URL; Collaboration API URL; Conference API URL
- _Services_
  SMTP; Standard SSL 2nd basic port (no SSL) 2nd basic port (STARTTLS); XMPP; Standard SSL STARTTLS; IMAP; Standard SSL STARTTLS; POP3; Standard SSL STARTTLS; SIP; Standard SSL
- _Network_
  Hostname; IP Address

### Accounts (TFrameAccounts)

**Tab: Group**
- _Group_
  Alias; Description; Name; Owner
- _Public Folder_
  Folder Name; [ ] Create a public folder; [ ] Deliver mail to shared folder (Mail is not sent to members); <Permissions...>; [ ] Create TeamChat
- _Global Address List_
  [ ] Add Group to GAL as; [ ] Organize GAL into hierarchical address book (HAB); [ ] Allow GAL export for other servers within distributed domain; [ ] Populate Global Address List (GAL) with all members; Distribution List Simple Email; [ ] Populate GAL from external source; <Directory service...>

**Tab: Members**

**Tab: Message**
- _From: Header_
  Value; Action; No change Set to sender Set to value
- _Reply-To: Header_
  Action; Value; No change Set to sender Set to value
- _Message_
  Add to Subject; Edit headers; Originator; <Header / Footer...>; Blank Sender Owner

**Tab: Options**
- _Options_
  Max # of messages to send out in 1 minute; [ ] Password protection; [ ] Only members can post new messages; [ ] Do not deliver to members with quota exceeded; <Refresh Directory Cache>; <Recreate search index>
- _Member options multi-set_
  <Settings...>; <Apply Settings>
- _Limits_
  Max file size; [ ] Account size; kB MB GB; kB MB GB; [ ] Delete mail older than (Days)

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: List Server**
- _List Server_
  Alias; Description; Owner; List file; Subscription; Source; [ ] Command in subject; No confirmation User confirmed Owner confirmed; Mailing lists from text file All domain mailing lists
- _Allowed Commands_
  [ ] BL (BlackList); [ ] Join (Subscribe); [ ] Leave (Unsubscribe); [ ] WL (WhiteList); [ ] Lists; [ ] Which; [ ] Review; [ ] Vacation/NoVacation

**Tab: Lists**

**Tab: Options**
- _Options_
  Password; Originator; List server help; [ ] Moderated list server; Blank Sender Owner; [ ] Suppress command responses

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Mailing List**
- _Mailing List_
  Alias; Description; Owner; List file; Source; Members from text file Members from database All current domain users All system users All system domain administrators All system administrators
- _Database_
  SQL statements; <DB Settings...>; <Test SQL Query...>

**Tab: Members**

**Tab: Message**
- _Message_
  Add to Subject; Originator; Edit headers; Blank Sender Owner; [ ] Set recipient to To: header; <Header / Footer...>
- _Reply-To: Header_
  Action; Value; No change Set to sender Set to value
- _From: Header_
  Value; Action; No change Set to sender Set to value

**Tab: Security**
- _Security_
  Password; Allow subscribers; Password protection; Default rights; Max members count; [ ] Deny EXPN; [ ] Only members can post new messages; [ ] Max message size; Not password protected Server moderated Client moderated; Receive  Post Digest receive  Post Receive only Digest receive only Post only; kB MB GB

**Tab: Options**
- _Options_
  Join file; Leave file; Notify owner; Max # of messages to send out in 1 minute; [ ] Forward copy to owner; [ ] Send to sender; [ ] Process mailing list variables; <Join Message...>; <Leave Message...>; [ ] Digest mailing list; [ ] Join; [ ] Leave; [ ] Remove failed email addresses; [ ] Personalized mailing list - variable fields; [ ] Relay local messages; [ ] Update Date: header; [ ] Do not deliver to members with quota exceeded

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Remote Account**
- _Remote Account_
  Name; Server; Username; Password; Forward to; Server type; TLS/SSL; [ ] Log in using APOP; <Schedule...>; <Connect Now>; Detect TLS/SSL Direct TLS/SSL Disable TLS/SSL; ( ) POP3; ( ) IMAP4; [ ] Active

**Tab: Options**
- _Special_
  Forward extra copy to; [ ] Convert domain names; <Domains...>; [ ] Email address routing; <Routing...>
- _Options_
  Delete messages if more than (Messages); Delete message if older than (Days); [ ] Dedupe collected mail; [ ] Leave messages on server; [ ] Notify administrator of session problems (connection/authentication)

**Tab: Domain POP**
- _Domain POP_
  If email; [ ] Domain POP; [ ] Do not process Received: header; [ ] Parse these headers; <Headers...>; [ ] Real name address matching; [ ] Stop parsing if Received: yields a local address

**Tab: Rules**

**Tab: Static Route**
- _Static Route_
  Alias; Description; Value; Action; Forward to; Forward to address Forward to domain Forward to host Deliver to this domain Delete; [ ] Forward
- _Filter_
  Type; ( ) Filter; ( ) External; <Filters...>; ( ) All; Executable StdCall Library Cdecl Library URL

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Accounts**

**Tab: Notification**
- _Notification_
  Alias; Description; Notify to; Max message size (Bytes); Split to multiple messages (Messages)

**Tab: Options**
- _Message_
  [ ] Insert into subject; [ ] Date/Time; [ ] Body; [ ] Subject; [ ] From; [ ] To; <Message...>
- _Options_
  Originator; Forward to; Blank Sender From

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Resource**
- _Resource_
  Alias; Name; Type; [ ] Temporarily unavailable; [ ] Allow conflicts; Room Equipment Car; [ ] Send notification to user; <Permissions...>

**Tab: Users**

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Catalog**
- _Catalog_
  Alias; Description; Password; [ ] Command in subject; <Catalogs...>

**Tab: Options**
- _Options_
  Allowed commands; Originator; [ ] Get; [ ] Dir; [ ] SendTo; Blank Sender Owner

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Executable**
- _Executable_
  Alias; Description; Forward to; Application; Parameters; Password; Type; Executable StdCall Library Cdecl Library URL

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: User**
- _User_
  Alias; Name; Password; Phone #; Description; Username; SaaS plan; <Permissions...>
- _Warning_
  Account Blocked due to Login Policy; <Unblock>
- _Warning_
  Account Expired
- _Warning_
  Mailbox Limit Exceeded
- _Warning_
  Inbox Items Limit Exceeded
- _Warning_
  Password Expired
- _2-factor authentication_
  2-factor authentication; SMS authentication; 2-factor status; 2-factor phone; <Reset ...>

**Tab: Groups**

**Tab: Card**
  Company; Profession; Job; Department; Assistant; Manager; Web; Birthday; Gender; Anniversary; Unknown Male Female
- _Address_
  Street; City; ZIP; State; Country; Work Home
- _Phone_
  Work; Work Fax; Mobile; Home
- _Note_
- _Email_
  Email 1 Email 2 Email 3
- _Sorting_
  Sort string

**Tab: Limits**
- _Expiration_
  Notification file; Expires if inactive for (Days); State; [ ] Expires on (yyyy/mm/dd); [ ] Notify before expiration (Days); <Notification File...>; [ ] Delete account when expired; Enabled Disabled (Login) Disabled (Login, Receive) Spam trap
- _Limits_
  Send out data limit per day; Send out messages limit (#/Day); Max message size; Account size used; Effective account size; [ ] Account size; kB MB GB; kB MB GB; MB GB

**Tab: Policies**
- _System options_
  [ ] Anti-Virus Anti-Spam Quarantine; SyncML push settings; <SyncML Push Settings...>; SMS account settings; <SMS Settings...>; Activation keys; <Activation Keys...>; FTP account settings; <FTP Settings...>; Outlook Sync policies; <Policies...>; [ ] SMTP POP3 / IMAP Archive WebClient Instant Messaging VoIP FTP SMS; [ ] SMTP POP3 / IMAP Archive WebClient Instant Messaging VoIP FTP SMS; [ ] GroupWare WebDAV TeamChat Cisco Integration WebDocuments Outlook Sync - Activation Key; [ ] GroupWare WebDAV TeamChat Cisco Integration WebDocuments Outlook Sync - Activation Key
- _Services_
  [ ] Conferences Recording Exchange ActiveSync (EAS) Icewarp Desktop Client (IWDC) AI Agent Booking Conference followup Conference webinar External providers; [ ] Conferences Recording Exchange ActiveSync (EAS) Icewarp Desktop Client (IWDC) AI Agent Booking Conference followup Conference webinar External providers

**Tab: Devices**

**Tab: Options**
- _Options_
  [ ] ETRN/ATRN account (Required for ETRN domains); [ ] Add X-Envelope-To: header to all received messages; [ ] User can send mail to local domains only; [ ] Exclude from Directory Service Synchronization; [ ] Ignore password expiration
- _Anti-Spam_
  Spam folder mode; Spam reports mode; Delete spam messages from spam folders when older than (Days); Default Do not use Spam folder Use Spam folder; <Mailboxes...>; [ ] Spam administrator; Disabled Default New items All items
- _Account_
  Authentication; Permissions; Alternate email; Standard NT Domain LDAP / Active Directory; Standard Domain Administrator Web Administrator Administrator; <Rights...>; <Expire Password Now>
- _Mailbox_
  Type; POP3 IMAP IMAP  POP3; ( ) Mailbox path; ( ) Remote address; ( ) NULL; <Refresh Directory Cache>; <Recreate search index>

**Tab: Mail**
- _Mail_
  Copy incoming mail; Copy outgoing mail; Forward to; [ ] Delete mail older than (Days); [ ] Do not forward spam messages
- _Responder_
  Mode; Respond again after (Days); Respond only if between; Disabled Respond always Respond once Respond again after a period; <Message...>; [ ] Respond to messages sent to user's email address only; <No Responder For...>

**Tab: VoIP**
- _VoIP_
  Forward after (Sec); ( ) No call forwarding; ( ) Forward calls to

**Tab: Rules**
- _Rules_
  [ ] Active

**Tab: Aliases**
  Template; <Save>; <Save>

**Tab: Domain**
- _Domain_
  Name; Description
- _Administrator_
  E-mail; Default alias
- _2-factor authentication_
  [ ] Enable 2-factor authentication; [ ] Enable 2-factor via SMS gateway; Default
- _User plan_
  Max allowed SaaS plan; Any plan

**Tab: Limits**
- _Domain_
  Domain admin account limit (Accounts #); Disk quota; Send out data limit per day; Send out messages limit (#/Day); [ ] Disable login to this domain; kB MB GB; kB MB GB; [ ] Notify admin when Send out limit reached; [ ] Notify domain admins when Send out limit reached; <Plans>
- _Expiration_
  [ ] Expires on (yyyy/mm/dd); [ ] Notify before expiration (Days); [ ] Delete domain when expired
- _Users_
  Account size; Send out data limit per day; Send out messages limit (#/Day); Max message size; Notify when Send out limit reached; Notify when Account size limit reached; Admin; Domain admins; kB MB GB; kB MB GB; MB GB
- _Groups_
  Max file size; Account size; kB MB GB; kB MB GB

**Tab: Policies**
- _System options_
  [ ] Archive Instant Messaging VoIP FTP SMS; [ ] Anti-Virus Anti-Spam Quarantine; [ ] Archive Instant Messaging VoIP FTP SMS; Custom Archive settings; FTP account settings; <FTP Settings...>; SMS account settings; <SMS Settings...>; Outlook Sync policies; <Policies...>; <Settings...>; [ ] GroupWare WebDAV TeamChat WebDocuments Outlook Sync - Activation Key
- _Services_
  [ ] Conferences Recording Exchange ActiveSync (EAS) Icewarp Desktop Client (IWDC) AI Agent Booking Conference followup Conference webinar External providers; [ ] Conferences Recording Exchange ActiveSync (EAS) Icewarp Desktop Client (IWDC) AI Agent Booking Conference followup Conference webinar External providers

**Tab: Devices**

**Tab: Options**
- _Unknown Accounts_
  Action; E-mail; [ ] Send information to administrator; Reject mail Forward to (Catch-all) Delete mail
- _Type_
  Type; Value; Verification; Standard Domain alias Backup domain Distributed domain ETRN/ATRN queue; Default Use Minger with password Use VRFY command Use RCPT TO command
- _Options_
  Folder; Welcome msg; WelcomeMessageL; <Header/Footer...>; <Refresh Directory Cache>; <Configure...>
- _Anti-Spam_
  Delete spam messages from spam folders when older than (Days); [ ] Score required to classify message as spam; [ ] Score required to quarantine message; [ ] Score required to refuse message; [ ] Override global Anti-Spam thresholds

**Tab: Aliases**

**Tab: SmartDiscover**

**Tab: Templates**

**Tab: DKIM / ARC**
- _DKIM / ARC_
  Selector; Domain; Private key; Selector data; [ ] DKIM / ARC active; <Generate private key...>; <Retrieve selector data>

**Tab: Directory Service**
- _General_
  [ ] Synchronize users,groups and mailing lists with directory service
- _Server_
  Server lookup type; Hostname; Username; Password; Backup hostname; DN; Use hostname Use DNS SRV lookup Use DNS SRV lookup + SSL; <Test Connection...>; <Synchronize Now>; ( ) General Do not synchronize users and groups Synchronize users and groups with directory service Synchronize users and groups with external service
- _External Synchronization_
  Library name; <Configure...>; <Synchronize Now>; <Test Connection...>
- _Kerberos / GSSAPI / SSO_
  Service name; Remote account matching; Place keytab files under "config/_keytabs" directory; [ ] Enabled; Match with username Match with alias Match with user's AD connection string; <Manage Keytabs...>
- _Advanced_
  Domain; Local username source; AD login source; Custom AD property; Basic property; LDAP server type; AD Object; IceWarp Account; LDAP FIlter; [ ] Directory service domain is different from this domain name; Primary Alias of AD account Login of AD account CN of AD account; Use userprincipalname Use samaccountname Use DN; [ ] Add AD login to local alias; Active Directory Generic LDAP; [ ] User => User; [ ] Group => Group; [ ] Group => Mailing List; Group groupOfNames mailgroup ((objectClass=Group)(mail=*<example>*))

**Tab: Rules**

**Tab: Information**
- _Information_
  <Domain Information...>
