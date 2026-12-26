# WebAdmin map (14.3.0.16)

Generated from the WebAdmin application files: for each screen (internal name) its English labels and the server properties its code reads or writes.
Search for a label to find the screen, then for the property. Label and property order do not match one to one: confirm a pair with `tool.sh get` before writing.
Short names such as `c_...` belong to the system, `d_` domain, `u_` user, `g_` group, `m_` mailing list, `s_` resource, `r_`/`t_` route and static objects.

### frm_main
Labels: results
Properties: c_accounts_global_domains_usediskquota, c_accounts_global_domains_usedomainlimits, c_accounts_global_domains_useexpiration, c_license_ismultitenant, c_webmail_url

### obj_accountcard
Labels: General | Enter the account's information. All data presented here will be shown also in the user's GAL contact. Users can edit the fields in My Details dialog in WebClient. All fields are optional. | First Name | Last Name | Birthday | Gender | Anniversary | Company | Department | Job | Manager | Assistant | Phone | Enter the user's phone number(s). | Email | Enter the user's email address(es). | Website | Enter the user's website address. | Note | Note to a contact (this field is usually edited by a user). | Address | Enter a street address or place of work. | Work address | Street | City | ZIP | State / County | Country | Home address

### obj_accountemail
Labels: Forwarder | Set where messages are to be forwarded or copied, separate several by semicolon. Alternate email is used during password retrieval. Incoming/outgoing copy cannot be modified by user. | Forward to | Alternate email | Copy incoming mail | Copy outgoing mail | Responder | Select the responder mode for this account. Other fields are enabled depending on this mode. | Anti-Spam | Select whether this user will receive spam reports, will receive reports as set in Anti-Spam - Action - Reports, reports with new spam items listed or reports with all spam items listed. Also select whether a spam folder is to be used. | Spam reports mode | Spam folder mode
Properties: u_alternateemail, u_donotforwardspam, u_forwardto, u_mailin, u_mailout, u_quarantinereports, u_spamfolder

### obj_accountemail_message
Labels: From | Subject | Text

### obj_accountgroups
Properties: u_groups

### obj_accountinfo
Labels: This account is disabled. | General | First Name | Last Name | Username | Description | Remote address | Conferences | Recording | ActiveSync | Desktop Client | Last time logged | at | from | unknown IP | Aliases | Enter aliases for this account. Messages sent to all these addresses will be delivered to this mailbox. | Change user plan | Quotas | Overview of limits for number of messages sent per day and disk space occupied by this account. | Numbers of emails sent | Storage usage | Permissions & rights | Select whether this user is a regular email account or a server administrator or a domain administrator. Click Features to enable or disable services for this user individually. | Subscription plan | Account type | Account state | Select whether this account will be fully functional, partially disabled (user cannot login, but messages are accepted), disabled (user cannot login, messages are rejected) or will work as a spam trap. | Two-factor authentication | Disabled | List of memberships | Shared folders | Account features | Digital certificates | Full-text index status | Email | Archive | GroupWare | Client Applications | Manage the user's mobile devices, Outlook Sync and Desktop Client applications. | Mobile Devices | Manage settings of connected mobile devices. | Outlook Sync | Download Outlook Sync installer and remotely manage the settings and licensing. | Download | Download Desktop Client installer and manage the licensing.
Properties: d_connectorsupport, d_desktopsupport, d_saas_plan, r_activity, r_activityvalue, r_externaldomain, r_externalfilter, r_externalfilterfile, r_externalfiltertype, r_filterfile, r_saveto, u_2f_enabled, u_activesyncsupport, u_alias, u_blackwhitefilter, u_comment, u_description, u_desktopsupport, u_domainadmin, u_domainadmin_rights, u_fulltext_status, u_isguestaccount, u_meetingsupport, u_name, u_recordingsupport, u_remoteaddress, u_saas_plan, u_spamadmin

### obj_accountinfo_changepwd
Labels: Password | Password cannot contain username or alias | Minimal password length: | Number of numeric characters in password [0-9]: | Number of non alpha-numeric characters in password [!@#$%...]: | Number of alpha characters in password [a-z][A-Z] | Number of uppercase alpha characters in password [A-Z] | Confirm password
Properties: c_accounts_policies_pass_alpha, c_accounts_policies_pass_digits, c_accounts_policies_pass_enable, c_accounts_policies_pass_expiration, c_accounts_policies_pass_minlength, c_accounts_policies_pass_nonalphanum, c_accounts_policies_pass_upperalpha, c_accounts_policies_pass_useralias

### obj_accountinfo_features
Labels: Conferences | Secure Conferences support up to 200 participants and run in the browser without installing anything. | Recording | Record your conference calls and share the captured videos with colleagues who couldn’t make it. | ActiveSync | Mobile synchronization of personal and public/group data including emails, contacts, calendars, tasks or notes. Exchange ActiveSync is the gold standard, supported by nearly every mobile platform including iOS and Android. | Desktop Client | Complete desktop suite for Windows and MacOS. You won’t need any additional 3rd party tools. Users can easily work with email, calendar, contacts, chat and conferences in one application. | Email | SMTP | System service for sending email needs to be enabled for proper functionality of WebClient and other email clients like Outlook, Thunderbird or Mail. | POP3/IMAP | System service for receiving emails needs to be enabled for proper functionality of WebClient and other email clients like Outlook, Thunderbird or Mail. | Archive | Archiving saves all incoming and outgoing email and text messages and provides users read-only access to the Archive folder to restore lost messages. | Security | Anti-Spam | Select whether this user will receive spam reports, will receive reports as set in Anti-Spam - Action - Reports, reports with new spam items listed or reports with all spam items listed. Also select whether a spam folder is to be used. | Anti-Virus | Enterprise Anti-Virus scans and validates every file going in or out of the account, be it email, calendar attachments, documents and file transfers. | Quarantine | Quarantine allows you to place suspect incoming messages in a pending queue awaiting manual authorization by administrators or users themselves. | Messaging | Instant Messaging | Real-time messaging or Chat enables instant communication among users, lets them share files and see each other's presence in the contact roster. | VoIP | Internet telephony lets users make Audio/Video calls and join conference calls from WebClient directly or using a SIP compatible phone or application. | Text Messaging | Built-in text messaging (SMS) lets users send text messages from WebClient, reply to received messages and manage them as emails in the Inbox. | TeamChat | TeamChat is a modern collaboration tool for teams & projects. It lets you get in touch with other people on the team, organize your conversations around one topic, share files or create ad-hoc meetings. | WebClient | GroupWare | GroupWare needs to be enabled for users to access their public information including Global Address List, Company Calendars, Files and Public Folders. | Web-based access to email, calendars, contacts, tasks, notes and documents. All information may be shared among users via shared and public folders. | Storage | Web Folders (WebDAV) | External access to user's own private cloud allows to map it as a network drive in Windows/Linux/Mac and store documents, photos and other files. | File Transfer (FTP) | FTP lets users transfer large files to a dedicated storage on the server. Using a standard FTP client, users can browse, manage, upload or download files. | WebDocuments | Online editors of Microsoft Office and OpenOffice file formats. Create documents with beautiful formatting, stunning presentations, spreadsheets with formulas, all without leaving the WebClient.

### obj_accountinfo_licenses
Labels: Description | Enter a descriptive text. | Allowed activation count | Activation key | Activation Key enables user to properly license selected client application. Once generated, it is available to user through WebClient interface or via SmartSync request from client application.
Properties: u_client_connector, u_client_desktop

### obj_accountinfo_os_manage
Labels: Login credentials | Login | Advanced | Synchronization | Turn on toggles of those advanced synchronization features you want to set for this user. Enter the appropriate values. | Enter maximum number of messages in the folder | Synchronization frequency | Enter time in minutes | Synchronization exceptions | Turn on toggles of those synchronization features you want to set for this user. Enter the appropriate values. | Appearance | Address books | Turn the toggle on and select the way how address book names are to be shown. | New mail options | Hide notification after (seconds) | Licence and updates | Updates | Logs | Delete after specified days
Properties: d_outlookpolicies

### obj_accountlimits
Labels: Limits | Turn the toggles on and enter the appropriate values for the account limits you want to set. | Send out data limit | Send out messages limit | Max message size | Expiration | Set expiration of the user's account. | Status | Expires if inactive for
Properties: u_accounttype, u_accountvalid, u_accountvalidtill_date, u_deleteexpire, u_deleteolder, u_deleteolderdays, u_inactivefor, u_localdomain, u_maxbox, u_maxboxsize, u_maxmessagesize, u_megabytesendlimit, u_numbersendlimit, u_spamdeleteolder, u_validityreport, u_validityreportdays

### obj_accountpicker
Properties: u_masterdomain

### obj_accountpicker_header
Labels: Name | Type

### obj_certificates_server_edit
Labels: Certificate failure | Last certificate attempt | Error | Verification failed for | This is a Certificate Signing Request (CSR). CSR needs to be provided to the certificate authority. Once the validation process is finished, bind the certificate received from authority to the original CSR. | Export CSR | Bind certificate | Issuer | Subject | Fingerprint | Bits | Expiration | Certificate domains

### obj_certificates_server_header
Labels: Type | Hostname | IP address | Expiration

### obj_certificates_server_wizard
Labels: Add existing | Choose if you already have an SSL server certificate ready. | Request IceWarp certificate | Purchase a trusted SSL server certificate from IceWarp in a few simple steps. Reissue if expiration is due or more domains are added. | Request authority certificate | Generate a certificate request for use with your favorite certificate provider. Reissue if expiration is due or more domains are added. | Free Let’s Encrypt certificate | Generate a free certificate from Let's Encrypt certification authority. Certificate is automatically reissued before expiration, reissue manually if domains need to be added or removed. | Free self-signed certificate | Generate a free certificate not verified by any certification authority. Use if security is not a big concern. Reissue as often as needed. | Reissue as IceWarp certificate | Reissue as authority certificate | Reissue as Let’s Encrypt certificate | Reissue as self-signed certificate | Hostnames | Key pair | Company details | Email | Organization | Unit | City | State | Country | Certificate settings | Validity | Bits

### obj_changepwd
Labels: Old password | New password | Confirm password | Password cannot contain username or alias | Minimal password length: | Number of numeric characters in password [0-9]: | Number of non alpha-numeric characters in password [!@#$%...]: | Number of alpha characters in password [a-z][A-Z] | Number of uppercase alpha characters in password [A-Z]

### obj_consoledialog_header
Labels: Name | Type | Value | Description

### obj_dashboard
Labels: SMTP connections | IMAP/POP3 connections | Web connections | Service | Time period | Category
Properties: c_gw_connectionstring

### obj_dashboard_cloudstats
Labels: Plan | Manage | Cluster | Total monthly costs | Next billing

### obj_dashboard_servicesitem
Labels: Uptime | Connections | Data

### obj_dashboard_topstats
Labels: Total storage used | Active users | Mail sent | Mail received

### obj_deviceinfo
Labels: Device is in quarantine | Device info | Review and/or edit the device properties, or block devices from accessing the server. | Account | Device name | OS | Type | Model | Registered | Last Sync | Remotely Wipe Device | Soft Wipe deletes only data downloaded from the server. Hard Wipe resets the device to factory settings, deleting data from device and SD cards.

### obj_devicesync
Labels: Item synchronization | Manage synchronization of GroupWare and email items. Where applicable, turn the toggle on and select the appropriate value from the list. These settings override the device settings. | Tasks synchronization type | Notes synchronization type | Folders Synchronization | Manage synchronization of default and special folders. Select from the appropriate list or turn the toggle on. | GroupWare folders (private) | Mail folders (private)

### obj_domainadmin_rights
Properties: u_domainadmin_rights

### obj_domainlimits
Labels: Domain limits | The following domain limits take precedence of any user-level limits. For example, if you have a Disk Quota limit on a domain set to 100MB and set a user Account Size to 500MB, it will be capped when the domain reaches 100MB. | Domain admin account limit (Accounts #) | Send out data limit | Send out messages limit | User limits | The following limits have lower priority than any user-level limits. For example, if you have 100 accounts in the domain and 98 should have the same limits, 2 should have different limits, specify the limit for 98 users here and only for 2 specify a different limit on the user level. | Account size | Max message size | Domain expiration | Define an expiration date for the domain. When a domain expires, only the login to the domain is disabled. If you choose to delete the domain, all accounts and their data will be deleted!
Properties: d_accountnumber, d_deleteexpired, d_disablelogin, d_diskquota, d_expires, d_expireson_date, d_notifybeforeexpires, d_notifyexpire, d_numberlimit, d_spamdeleteolder, d_usermailbox, d_usermb, d_usermsg, d_usernumber, d_volumelimit

### obj_domainlist_header
Labels: Name | Type | Users | Description

### obj_domainsettings
Labels: General | Name | Description | Type | Value | Verification | Password | Administrator email | Aliases | Enter aliases for this domain. Messages sent to all these addresses will be delivered to this domain's mailboxes. For these aliases you cannot set different rules than for the original domain. | Quotas | Click Domain Limits to limit domain size, number of messages sent, or maximum size of messages on the domain level, or to apply other limits for all accounts in the domain at once. | Number of Emails Sent | Storage usage | Permissions & Rights | Specify how to handle messages sent to accounts that are not defined on the server. Click Features to enable or disable services for all users of the domain. Features configured on user-level have higher priority. | Max allowed subscription plan | Unknown accounts | Target email | Domain features | DNS validation | DKIM | Client Applications | Manage the domain's mobile devices, Outlook Sync and Desktop Client applications. | Mobile Devices | Manage settings of connected mobile devices. | Outlook Sync | Download Outlook Sync installer and remotely manage the settings and licensing. | Download | Desktop Client | Download Desktop Client installer and manage the licensing.
Properties: c_domain_cannot_be_renamed, d_2f_enabled, d_adminemail, d_aliaslist, d_description, d_diskquota, d_domainvalue, d_im_roster_populated, d_messagessenttoday, d_mingerpassword, d_numberlimit, d_saas_plan, d_storageuse, d_type, d_unknownforwardto, d_unknownuserstype, d_verifytype

### obj_domainsettings_dkim
Labels: DKIM Wizard | DKIM is used by remote servers for verification that emails sent from this domain are not spoofed. In order to use DKIM, DNS TXT record &lt;Selector&gt;._domainkey.&lt;domainname&gt; has to be created. | Generating new key | Domain key selector | Any text, if you set DKIM for this domain on multiple servers, each server has to have unique selector. | Selector | Selector record | Configure your DNS server with the public key. You need to add the following entry into your DNS server for e.g. icecream._domainkey.www.icewarp.com. | Hostname
Properties: d_dkim_active, d_dkim_generateprivatekey, d_dkim_privatekey, d_dkim_retrieveselectordata, d_dkim_selector

### obj_domainsettings_dnsvalidation
Labels: Zone file | Please validate your DNS records | Example zone file for your domain can be downloaded below. | Download | Loading domain information | General | Name | Default alias | Email | User count | User limit | IP address | All available | Type | Expires on | Hostname | Current DNS records | Current DNS settings for your domain are listed below. Incorrect or missing entries are marked in red color.

### obj_features
Labels: Available features | Here is a list of features available to all your end users in the WebClient. You can choose which features to activate or deactivate based on your needs. | Features | Choose between the redesigned Files & Documents or Notes with a modern interface and secure cloud-based processing, or the legacy version with a classic look and fully local data handling. | Files & Documents | Notes

### obj_fulltext_search
Labels: Fulltext Search | Fulltext Search engine is <b>configured</b> | Fulltext Search engine is currently <b>not configured</b> | Fulltext Search scanner | Fulltext Search database | Index storage folder | Documents conversion service
Properties: c_system_services_fulltext_database_path, c_system_services_fulltext_database_url, c_system_services_fulltext_docconv_url, c_system_services_fulltext_enabled, c_system_services_fulltext_scanner_url

### obj_fulltext_search_wizard
Labels: Fulltext Search | IceWarp supports fulltext search that is available to users in WebClient interface, on mobile devices synchronized through ActiveSync and in desktop email clients that can search for emails through IMAP protocol. | Fulltext Search engine consists of three components, each of them can run locally on the same system as IceWarp, or remotely, to offload CPU and storage utilization. You should carefully consider which setup will be the best for your use case. The three components are: | Fulltext Search scanner (yoda-scan) | Fulltext Search database (yoda) | Documents conversion service (mundi) | Fulltext Search scanner configuration | Scanner service reads data from email storage, parses out text of emails and sends the text to the fulltext search database. Scanner service needs access (at least with read permission) to the email storage of IceWarp. If Scanner is deployed on a remote server, mount the email storage to the same mount point as on the IceWarp server (%s). | Local Scanner service port | Remote Scanner service URL | Fulltext Search database configuration | Database service maintains its own database for fulltext search metadata (index). The index is stored directly on filesystem and will occupy approximately 10-20% of the original size of IceWarp email storage (the actual size varies by the type of data). Database service operates on its own and does not need to have any access to email storage. | Note: If you are going to change local <i>Index storage folder</i>, you should also manually move the existing index data to the new location (this operation cannot be done automatically). | Local Database service port | Index storage folder | Remote Database service URL | Documents conversion service configuration | Documents conversion service is responsible for extracting text from email attachments and from documents stored in WebClient or FileSync locations. IceWarp provides a preconfigured virtual server with Documents conversion service that can be deployed externally from server where IceWarp runs [recommended]. Documents conversion service can also run locally on the same IceWarp system, however in such case it may not be able to convert some document types. Documents conversion service operates on its own and does not need to have any access to email storage. | Local Documents conversion service port | Remote Documents conversion service URL | Fulltext Search configuration summary | You have now finished configuration of Fulltext Search engine components. Below is summary of your current configuration. | Fulltext Search scanner | Fulltext Search database | Documents conversion service
Properties: c_system_services_fulltext_database_path, c_system_services_fulltext_database_url, c_system_services_fulltext_docconv_url, c_system_services_fulltext_enabled, c_system_services_fulltext_scanner_url, c_system_storage_dir_mailpath

### obj_groupinfo
Labels: General details | Manage general group properties. Use the Add button to add an alias. | Name | Description | Alias | Group sharing | Turn the toggle on if you want to create a public folder for this group. Enter the folder name and click the Permissions button to set access rights for group members. | You have to save the settings before setting permissions. | Setup permissions and rights | Group email delivery | Select how messages to the group members are to be delivered. Select whether messages are to be delivered also to group members with account limits exceeded. | Security | Set whether also non-members can post messages, whether sending a message to this group is to be password protected and set outgoing messages flow control. | Max number of messages to send out in 1 minute | TeamChat | Enables to create private and public chat rooms within this group. | Advanced settings | Manage Global Address List properties. | Turn the toggle on if you want to have GroupWare contacts for all group members created. | If applicable, turn the toggle on to use a remote GAL for a distributed domain. | Turn the toggle on if you want to have created a hierarchical folder structure where a subgroup name is used as a folder name.
Properties: d_type, g_checkmailbox, g_description, g_groupwareallowgalexport, g_groupwarecreateteamchat, g_groupwarehab, g_groupwarehabfolder, g_groupwaremaildelivery, g_groupwaremembers, g_groupwareshared, g_listbatch, g_name, m_membersonly, m_moderatedpassword, u_alias

### obj_grouplimits
Labels: Limits | Turn the toggles on and enter the appropriate values for the account limits you want to set. | Max file size
Properties: g_maxbox, g_maxboxsize, g_maxmessagesize

### obj_groupmembers
Labels: List of group members | Review group members, add new members or remove current ones. Tick the appropriate box and click Select Action button to remove a member.

### obj_iframe
Labels: Loading | Something went wrong. | Please reload content

### obj_input_date
Labels: January | February | March | April | May | June | July | August | September | October | November | December

### obj_loadable
Labels: items selected | Show all | Show selected

### obj_login_ip_restrictions
Labels: Address | Hosts | First restriction matched by the address is applied | Examples | And | This specifies that the user john@doe.com can login via any service only from IP addresses 127.0.0.1 and 192.168.*.*. | Other users can login from any IP address. | This specifies that the users from domain doe.com can login via any service only from IP addresses 192.168.*.*. | Only exception is user john@doe.com who can login from 127.0.0.1 only.

### obj_mailinglistinfo
Labels: General details | Manage general mailing list properties. Use the Add button where applicable. | Owner | Description | Alias | Members source | Select how/where mailing list members are defined. | Source | Security | Manage mailing list default member rights, password and other properties. | Password protection | Password | Default rights | Max number of messages to send out in 1 minute | Settings | Define rules for messages delivery and problematic addresses treatment.
Properties: m_checkmailbox, m_copytoowner, m_defaultrights, m_listbatch, m_membersonly, m_moderated, m_moderatedpassword, m_owneraddress, m_removedead, m_sendalllists, m_sendtosender, u_name

### obj_mailinglistmembers
Labels: List of mailing list members | Review mailing list members, add new members or remove current ones. Tick the appropriate box and click Select Action button to remove a member.

### obj_mailinglistmembers_header
Labels: Members | Rights

### obj_messageheader_header
Labels: Action | Header | Value

### obj_messageheader_item
Labels: Delete | Add / Edit

### obj_mobiledevices_header
Labels: Device | Last sync | Status

### obj_newaccount
Labels: Domain name | Plan selection | Group name | Resource name | Description | First name | Last Name | Alias | Source | Password | Password cannot contain username or alias | Minimal password length: | Number of numeric characters in password [0-9]: | Number of non alpha-numeric characters in password [!@#$%...]: | Number of alpha characters in password [a-z][A-Z] | Number of uppercase alpha characters in password [A-Z] | Upload comma-separated file if you want to bulk create users. | Expected format: primary-email,first-name,last-name,password | Example: john.doe@icewarp.com,John,Doe,sEcrEtpAssw0rd | (if password is not defined, it will be generated automatically) | If you want to process more columns from comma-separated file, please define which API variable each column stands for. First four columns are reserved for basic user settings. | Example (column 5 stands for "Forward to address" and column 6 stands for "Mailbox size limit"):
Properties: c_accounts_policies_pass_alpha, c_accounts_policies_pass_digits, c_accounts_policies_pass_enable, c_accounts_policies_pass_expiration, c_accounts_policies_pass_minlength, c_accounts_policies_pass_nonalphanum, c_accounts_policies_pass_upperalpha, c_accounts_policies_pass_useralias, d_saas_plan, u_mailbox, u_password

### obj_oauth_header
Labels: Client ID | OAuth provider | Description | Redirect URI | Auth type

### obj_oauth_wizard
Labels: Client ID | OAuth provider | Description | Redirect URI | Auth type

### obj_permissions
Labels: Inbox | Allow other users in your company to read email or make changes in the default email folder. | Calendar | Allow other users in your company to see or create events in the default calendar folder. | Contacts | Allow other users in your company to list or change entries in the default contacts folder. | Files | Allow other users in your company to read or add documents in the default files folder.

### obj_permissions_header
Labels: Name | Permissions

### obj_policies
Labels: Login policy | Block user login for | Login policy mode | Users login with their | Outlook Sync | Download Outlook Sync installer and remotely manage the settings and licensing. | Password policy | General | Password format | Minimal password length | Number of numeric characters in password [0-9] | Number of non alpha-numeric characters in password [!@#$%...] | Number of alpha characters in password [a-z][A-Z] | Number of uppercase alpha characters in password [A-Z] | Password expiration | Password expires after | Admin autologout timeout
Properties: c_accounts_policies_login_attempts, c_accounts_policies_login_block, c_accounts_policies_login_blockperiod, c_accounts_policies_login_convertchars, c_accounts_policies_login_enable, c_accounts_policies_login_iprestriction, c_accounts_policies_login_loginsettings, c_accounts_policies_pass_alpha, c_accounts_policies_pass_digits, c_accounts_policies_pass_enable, c_accounts_policies_pass_encrypt, c_accounts_policies_pass_expiration, c_accounts_policies_pass_expireafter, c_accounts_policies_pass_minlength, c_accounts_policies_pass_nonalphanum, c_accounts_policies_pass_notification, c_accounts_policies_pass_notifybefore, c_accounts_policies_pass_upperalpha, c_accounts_policies_pass_useralias, c_gui_requireauth

### obj_resourceinfo
Labels: This account is disabled. | General | Alias | Name | Type
Properties: s_allowconflicts, s_manager, s_notificationtomanager, s_type, s_unavailable, u_alias, u_name

### obj_resourcemembers
Labels: List of resource members | Review resource members, add new members or remove current ones. Tick the appropriate box and click Select Action button to remove a member.

### obj_rulecard
Labels: Copy to folder | Move to folder | Email address | Action | Flags | String | Custom flags | String condition | Function | Sender / Recipient | Member of | DNSBL Server | RegEx | Score | Than | Message size | Message priority | Time criteria | Anti-Virus | executable | type | DB Connection | SQL statement | Fix RFC2822 violation

### obj_rulepopup
Labels: From | To | Subject | Action | Header | Value

### obj_rulesdialog
Labels: Conditions | Actions | Title | Result | How to create a rule: | 1. First select one or more conditions | 2. Add some actions to your conditions | 3. Add a title to distinguish the rule

### obj_smartdiscover
Labels: SmartDiscover | Public Hostname | Parent domain | SMTP | POP3 | IMAP | XMPP | SIP | MobileSync (ActiveSync) | WebDAV & SmartAttach | WebClient | WebAdmin | Free / Busy | Internet Calendar | SMS | Anti-Spam Reports | Install | TeamChat | Collaboration API URL | Conference URL
Properties: c_smartdiscover_activesync_url, c_smartdiscover_collaboration_api_url, c_smartdiscover_conference_api_url, c_smartdiscover_freebusy_url, c_smartdiscover_general_hostname, c_smartdiscover_imap, c_smartdiscover_imaptype, c_smartdiscover_install_url, c_smartdiscover_internetcalendar_url, c_smartdiscover_pop3, c_smartdiscover_pop3type, c_smartdiscover_sip, c_smartdiscover_siptype, c_smartdiscover_smsservice_url, c_smartdiscover_smtp, c_smartdiscover_smtptype, c_smartdiscover_spamchallenge_url, c_smartdiscover_teamchat_api_url, c_smartdiscover_webadmin_url, c_smartdiscover_webdav_url, c_smartdiscover_webmail_url, c_smartdiscover_xmpp, c_smartdiscover_xmpptype, d_parentdomain, d_smartdiscover_activesync_url, d_smartdiscover_collaboration_api_url, d_smartdiscover_conference_api_url, d_smartdiscover_freebusy_url, d_smartdiscover_general_hostname, d_smartdiscover_imap, d_smartdiscover_imaptype, d_smartdiscover_install_url, d_smartdiscover_internetcalendar_url, d_smartdiscover_json, d_smartdiscover_pop3, d_smartdiscover_pop3type, d_smartdiscover_sip, d_smartdiscover_siptype, d_smartdiscover_smsservice_url, d_smartdiscover_smtp, d_smartdiscover_smtptype, d_smartdiscover_spamchallenge_url, d_smartdiscover_teamchat_api_url, d_smartdiscover_webadmin_url, d_smartdiscover_webdav_url, d_smartdiscover_webmail_url, d_smartdiscover_xmpp, d_smartdiscover_xmpptype

### obj_spamqueues_add
Labels: Sender | Owner

### obj_spamqueues_blackwhitelist_header
Labels: Sender | Date | Owner | Domain

### obj_spamqueues_quarantine_header
Labels: Sender | Subject | Date | Owner | Domain

### obj_staticrouteinfo
Labels: This account is disabled. | General | Description | Aliases | Enter aliases for this account. Messages sent to all these addresses will be delivered to this mailbox. | Rules | Action | Value | Forward to

### obj_stats
Labels: Account Statistics | Range | From | To | Filter | Max items

### obj_subscription
Labels: Active users overview | Next billing | Billing period: | Your free period ends on | Last invoices | Payment information | Order information | Order ID | Company name | Billing address | Card details | Card number | Expiration date | Datacenter, storage & support | Support | You can contact our support within 24/7 hours per day | Technical support | Business support

### obj_topbar
Properties: c_license_manage_url

### obj_userlist
Properties: u_alias

### obj_userlist_guest_header
Labels: Name | Account

### obj_userlist_header
Labels: Type | Usage | Plan | Services

### obj_userlist_item
Labels: Alias | of

### obj_whitelabeling
Labels: Background | Select the perfect background for your login page, WebClient and mobile apps. | Wallpapers | Wallpaper size | Interface colors | Automatically generated color from the selected background. | Login screen skin | Set up how the login page looks. | Login logo | Change the logo shown on your login page. Supported image formats: JPG, PNG, GIF, SVG. Maximum file size: 20 MB. | Favicon | Change icon shown in the browser tab. Supported image format is PNG. Image should be square. | Preview | Server language | Set language preferences for your users. | Login page options | Choose which elements of login page you want to show or hide. | Provide link to search engine of your choice where %%query%% will be replaced by search phrase entered by users. Example: https://www.google.com/search?q=%%query%%+site:icewarp.com. | Custom sign up fields | Select which vCard fields will be required during sign up. | Sign up verification | Select verification method when users sign up. | Social integrations | Set up links to social media. | WebClient skin | Set up how WebClient looks on the inside. | Page title | Change the text your users see in the window title. | Skin style | Skin | WebAdmin skin | Set up how WebAdmin looks on the inside. | Choose the primary color of WebAdmin. | Banner ads | Place banner ads on your login screen and into WebClient. | Enter your AdSense customer ID. | Login page | Use mobile alternative and full resolution images as ad banners or connect to an advertising network. | Full resolution (728x90 px) | Insert URL of a static image to be used as a banner. | Insert custom AdSense slot ID provided by the AdSense provider. | Mobile resolution (300x100 px) | WebClient | Place ads for various screen resolutions on the login page or at the bottom of the instant messaging contact list. | Top Banner | Insert URL for banner click action. | Right Banner | Conferencing | Change the look of the conferencing app. | Conferencing logo | Change the logo shown on the conferencing page. Supported image formats: JPG, PNG, GIF. Maximum file size: 20 MB. | Redirect URL | URL to which the user will be redirected after hanging up the conference
Properties: c_system_server_language

### obj_whitelabeling_preview_login
Labels: EN | Sign in to WebClient | Password | Keep me signed in | Sign in | Not you? | Choose a different account | Contact us | Search | Powered by IceWarp © 2026

### obj_accountdetail (code only)
Properties: c_accounts_global_domains_useuserlimits, m_sendalllists, u_isguestaccount, u_mailbox

### obj_domaindetail (code only)
Properties: c_accounts_global_domains_usediskquota, c_accounts_global_domains_usedomainlimits, c_accounts_global_domains_useexpiration, c_accounts_global_domains_useuserlimits
