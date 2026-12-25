# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeCommonOverallConfigListResponseBody(DaraModel):
    def __init__(
        self,
        overall_list: List[main_models.DescribeCommonOverallConfigListResponseBodyOverallList] = None,
        request_id: str = None,
    ):
        # The list of configuration information for the main switches.
        self.overall_list = overall_list
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.overall_list:
            for v1 in self.overall_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['OverallList'] = []
        if self.overall_list is not None:
            for k1 in self.overall_list:
                result['OverallList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.overall_list = []
        if m.get('OverallList') is not None:
            for k1 in m.get('OverallList'):
                temp_model = main_models.DescribeCommonOverallConfigListResponseBodyOverallList()
                self.overall_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeCommonOverallConfigListResponseBodyOverallList(DaraModel):
    def __init__(
        self,
        auth_version_list: List[str] = None,
        config: str = None,
        total_count: int = None,
        type: str = None,
    ):
        # The list of asset authorization versions.
        self.auth_version_list = auth_version_list
        # The switch status. Valid values:
        # - **off**: Disabled.
        # - **on**: Enabled.
        self.config = config
        # The total number of main switch configurations queried.
        self.total_count = total_count
        # The configuration type. Valid values:
        # 
        # - **kdump_switch**: Proactive defense optimization.
        # - **threat_detect**: Adaptive threat detection.
        # - **suspicious_aggregation**: Alerting associate.
        # - **alidetect**: File detection.
        # - **USER-ENABLE-SWITCH-TYPE_38857**: High-risk operations executed by Linux entry services.
        # - **USER-ENABLE-SWITCH-TYPE_50858**: High-risk operations executed by Linux web services.
        # - **USER-ENABLE-SWITCH-TYPE_50859**: Suspicious operations executed by Linux entry services.
        # - **USER-ENABLE-SWITCH-TYPE_50862**: Advanced protection for Linux Cloud Assistant.
        # - **USER-ENABLE-SWITCH-TYPE_50867**: Malicious file implantation in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_50868**: Suspicious file implantation in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_64025**: Command execution by Linux entry services [Enhanced pattern].
        # - **USER-ENABLE-SWITCH-TYPE_51229**: High-risk operations executed by Windows browser services.
        # - **USER-ENABLE-SWITCH-TYPE_51230**: Suspicious operations executed by Windows entry services.
        # - **USER-ENABLE-SWITCH-TYPE_51232**: High-risk operations executed by Windows system processes.
        # - **USER-ENABLE-SWITCH-TYPE_51233**: High-risk operations executed by Windows Java services.
        # - **USER-ENABLE-SWITCH-TYPE_51234**: High-risk operations executed by Windows Office components.
        # - **USER-ENABLE-SWITCH-TYPE_51235**: High-risk operations executed by Windows web services.
        # - **USER-ENABLE-SWITCH-TYPE_52820**: Malicious file implantation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_52826**: High-risk operations executed by Windows entry services.
        # - **USER-ENABLE-SWITCH-TYPE_55251**: High-risk operations executed by Windows database services.
        # - **USER-ENABLE-SWITCH-TYPE_63725**: Suspicious script or binary file implantation by Windows entry services.
        # - **USER-ENABLE-SWITCH-TYPE_3277**: Suspicious process startup in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_50983**: Command obfuscation in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_51200**: Malicious file download and execution via Linux command line.
        # - **USER-ENABLE-SWITCH-TYPE_71131**: Suspicious behavior sequences executed by Linux entry services.
        # - **USER-ENABLE-SWITCH-TYPE_51225**: High-risk commands executed by Windows PowerShell.
        # - **USER-ENABLE-SWITCH-TYPE_51226**: Suspicious commands executed by Windows PowerShell.
        # - **USER-ENABLE-SWITCH-TYPE_52821**: Suspicious process startup in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_57242**: Malicious command execution in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_57340**: Malicious file download and execution via Windows command line.
        # - **USER-ENABLE-SWITCH-TYPE_39659**: Protection of sensitive registry keys in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_52816**: High-risk account manipulation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54365**: Service auto-start item creation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54366**: High-risk auto-start item creation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54367**: Scheduled node auto-start item creation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54368**: Registry auto-start item creation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54369**: WMI auto-start item creation in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_50869**: Unauthorized execution of high-risk commands in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_53272**: Privilege escalation by exploiting kernel vulnerabilities in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_54395**: Unauthorized reading and writing of sensitive files in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_57897**: Suspected privilege escalation in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_52825**: Unauthorized execution of high-risk commands in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_5507**: Malicious drivers in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_50876**: Security software evasion in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_53168**: Process debugging in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_54699**: Dynamic-link library hijacking in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_62981**: Security monitoring bypass in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_52815**: High-risk driver loading in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_52823**: High-risk ARK tool execution in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54373**: Security software evasion in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54374**: Intrusion trace clearing in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54265**: PAM module hijacking in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_54953**: HashDump attacks in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_54383**: MimiKatz credential theft in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54384**: HashDump attacks in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_50861**: Information probing in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_52818**: Information probing in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_54034**: Internal network scanning in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_51228**: High-risk lateral movement tools in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_50870**: Reverse shells in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_50873**: Command execution by webshells.
        # - **USER-ENABLE-SWITCH-TYPE_51236**: Reverse shells in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_50877**: Malicious program communication in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_50884**: Suspicious worm script behavior in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_50885**: Malicious script behavior in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_51201**: Ransomware virus in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_51202**: Suspicious ransomware behavior in Linux.
        # - **USER-ENABLE-SWITCH-TYPE_52827**: Ransomware virus in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_52828**: Suspicious ransomware behavior in Windows.
        # - **USER-ENABLE-SWITCH-TYPE_52829**: System backup delete behavior in Windows.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_version_list is not None:
            result['AuthVersionList'] = self.auth_version_list

        if self.config is not None:
            result['Config'] = self.config

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthVersionList') is not None:
            self.auth_version_list = m.get('AuthVersionList')

        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

