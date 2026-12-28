# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyNoticeConfigRequest(DaraModel):
    def __init__(
        self,
        biz_type: str = None,
        client_token: str = None,
        dry_run: bool = None,
        focus_level: str = None,
        project: str = None,
        resource_directory_account_id: int = None,
        route: int = None,
        source_ip: str = None,
        time_limit: int = None,
    ):
        # The notification configuration type. Default value: SMS, email, and internal message. Valid values:
        # 
        # - **cms**: CloudMonitor push notification.
        self.biz_type = biz_type
        # The client token that is used to ensure the idempotence of the request. Use different tokens for different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to only precheck the request. Valid values:
        # - true: Only prechecks the request without performing the actual operation.
        # - false: Performs the actual operation.
        self.dry_run = dry_run
        # The focus level. Separate multiple levels with commas.
        # 
        # When Project is **yundun_soar_incident_generate** or **yundun_soar_incident_update**, valid values:
        # 
        # - **CRITICAL**: Critical.
        # - **HIGH**: High.
        # - **MEDIUM**: Medium.
        # - **LOW**: Low.
        # - **INFO**: Info.
        # 
        # When Project is **yundun_sas_antiransomware_task**, valid values:
        # 
        # - **Success**: Execution succeeded.
        # - **Failed**: Execution failed.
        self.focus_level = focus_level
        # ### Project identity
        # 
        # #### When the BizType field is empty: Valid values
        # - **yundun_security_Weekreport**: Security weekly report (email only).
        # - **sas_healthcheck**: Baseline check.
        # - **yundun_defennce_antiRansomware_overflow**: Anti-ransomware storage quota exceeded.
        # - **yundun_sas_cloudsiem_log**: Threat analysis log quota exceeded reminder.
        # - **sas_suspicious**: Security alert.
        # - **yundun_aegis_AV_true**: Precision defense.
        # - **yundun_sas_ak_leakage AccessKey**: AccessKey leak intelligence.
        # - **yundun_sas_config_alert**: Cloud platform configuration check.
        # - **yundun_sas_vul_Emergency**: Emergency vulnerability intelligence.
        # - **yundun_webguard_event**: Web tamper-proofing.
        # - **yundun_sas_cloud_native_firewall**: Container firewall anomaly alert notification (email only).
        # - **yundun_sas_cloud_native_firewall_Defense**: Container firewall proactive defense notification (email only).
        # - **yundun_IP_Blocking**: Malicious IP blocking alerting notification.
        # - **yundun_sas_anti_virus_config**: Virus scan notification.
        # - **yundun_sas_log**: Log quota exceeded.
        # - **yundun_honeypot_alarm**: Cloud honeypot alerting.
        # - **aliyun_rasp_alarm**: Application protection alerting.
        # - **yundun_soar_incident_generate**: New security event.
        # - **yundun_soar_incident_update**: Updated security event.
        # > **yundun_security_Weekreport** is used to send a weekly report to notify you of unhandled vulnerabilities.
        # 
        # ---
        # 
        # #### When the BizType field is cms: Valid values
        # - **Vul_event**: Vulnerability result details.
        # - **Hc_summary**: Baseline check result summary.
        # - **Cspm_summary**: Cloud Security Posture Management (CSPM) result summary.
        # - **Vul_summary**: Vulnerability result summary.
        # - **Agentless_event**: Agentless detection result details.
        # - **Filedetect_event**: Malicious file SDK result details.
        # - **Rasp_event**: Application protection result details.
        self.project = project
        # The ID of the member account in the resource folder (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # ### Notification methods
        # 
        # #### When BizType is empty
        # - 0: Disabled.
        # - 1: SMS notifications enabled.
        # - 2: Email notifications enabled.
        # - 4: Internal message notifications enabled.
        # - 3: SMS and email notifications enabled.
        # - 5: SMS and internal message notifications enabled.
        # - 6: Email and internal message notifications enabled.
        # - 7: SMS, email, and internal message notifications enabled.
        # 
        # #### When BizType is cms
        # - 0: cms push notifications disabled.
        # - 1: cms push notifications enabled.
        self.route = route
        # The source IP address.
        self.source_ip = source_ip
        # ### Notification time limit
        # 
        # #### When the BizType field is empty: Valid values
        # - **0**: No limit.
        # - **1**: Send notifications between 08:00 and 22:00.
        # 
        # #### When the BizType field is cms: Description
        # Specifies the push frequency limit in seconds. The minimum value is **60**.
        self.time_limit = time_limit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.focus_level is not None:
            result['FocusLevel'] = self.focus_level

        if self.project is not None:
            result['Project'] = self.project

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.route is not None:
            result['Route'] = self.route

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.time_limit is not None:
            result['TimeLimit'] = self.time_limit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('FocusLevel') is not None:
            self.focus_level = m.get('FocusLevel')

        if m.get('Project') is not None:
            self.project = m.get('Project')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Route') is not None:
            self.route = m.get('Route')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('TimeLimit') is not None:
            self.time_limit = m.get('TimeLimit')

        return self

