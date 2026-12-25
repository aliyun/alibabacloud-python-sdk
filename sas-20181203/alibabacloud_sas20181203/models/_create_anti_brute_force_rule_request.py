# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class CreateAntiBruteForceRuleRequest(DaraModel):
    def __init__(
        self,
        default_rule: bool = None,
        fail_count: int = None,
        forbidden_time: int = None,
        name: str = None,
        protocol_type: main_models.CreateAntiBruteForceRuleRequestProtocolType = None,
        resource_directory_account_id: int = None,
        resource_owner_id: int = None,
        source_ip: str = None,
        span: int = None,
        uuid_list: List[str] = None,
    ):
        # Specifies whether the anti-brute-force rule is set as the default rule. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        # 
        # > If an asset is not covered by other rules, the default rule is applied.
        self.default_rule = default_rule
        # Specifies the threshold for the number of account logon failures. Unit: times. Valid values: 2, 3, 4, 5, 10, 50, 80, and 100.
        # 
        # This parameter is required.
        self.fail_count = fail_count
        # Specifies the duration for which an account is prohibited from logging on, in minutes. Valid values:
        # 
        # - **5**: 5 minutes
        # - **15**: 15 minutes
        # - **30**: 30 minutes
        # - **60**: 1 hour
        # - **120**: 2 hours
        # - **360**: 6 hours
        # - **720**: 12 hours
        # - **1440**: 24 hours
        # - **10080**: 7 days
        # - **52560000**: Permanent (100 years)
        # 
        # This parameter is required.
        self.forbidden_time = forbidden_time
        # The name of the anti-brute-force rule.
        # 
        # This parameter is required.
        self.name = name
        # The protocol types supported for interception by the anti-brute-force rule.
        self.protocol_type = protocol_type
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        self.resource_owner_id = resource_owner_id
        # The source IP address.
        self.source_ip = source_ip
        # Specifies the time threshold for failed account logons, in minutes. Valid values:
        # 
        # - **1**: 1 minute
        # - **2**: 2 minutes
        # - **5**: 5 minutes
        # - **10**: 10 minutes
        # - **15**: 15 minutes
        # 
        # > The Span, FailCount, and ForbiddenTime parameters combine to form an anti-brute-force rule. This rule specifies that if the number of failed account logons exceeds the specified threshold within the specified time span, the account is prohibited from logging on for the specified duration.
        # 
        # This parameter is required.
        self.span = span
        # The array of UUIDs of the servers to which the anti-brute-force rule applies.
        # 
        # This parameter is required.
        self.uuid_list = uuid_list

    def validate(self):
        if self.protocol_type:
            self.protocol_type.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_rule is not None:
            result['DefaultRule'] = self.default_rule

        if self.fail_count is not None:
            result['FailCount'] = self.fail_count

        if self.forbidden_time is not None:
            result['ForbiddenTime'] = self.forbidden_time

        if self.name is not None:
            result['Name'] = self.name

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type.to_map()

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.span is not None:
            result['Span'] = self.span

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultRule') is not None:
            self.default_rule = m.get('DefaultRule')

        if m.get('FailCount') is not None:
            self.fail_count = m.get('FailCount')

        if m.get('ForbiddenTime') is not None:
            self.forbidden_time = m.get('ForbiddenTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProtocolType') is not None:
            temp_model = main_models.CreateAntiBruteForceRuleRequestProtocolType()
            self.protocol_type = temp_model.from_map(m.get('ProtocolType'))

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Span') is not None:
            self.span = m.get('Span')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

class CreateAntiBruteForceRuleRequestProtocolType(DaraModel):
    def __init__(
        self,
        rdp: str = None,
        sql_server: str = None,
        ssh: str = None,
    ):
        # Specifies whether to enable the RDP interception method. Default value: on. Valid values:
        #   - **on**: Enabled.
        #   - **off**: Disabled.
        self.rdp = rdp
        # Specifies whether to enable the SQL Server interception method. Default value: off. Valid values:
        #   - **on**: Enabled.
        #   - **off**: Disabled.
        self.sql_server = sql_server
        # Specifies whether to enable the SSH interception method. Default value: on. Valid values:
        #   - **on**: Enabled.
        #   - **off**: Disabled.
        self.ssh = ssh

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rdp is not None:
            result['Rdp'] = self.rdp

        if self.sql_server is not None:
            result['SqlServer'] = self.sql_server

        if self.ssh is not None:
            result['Ssh'] = self.ssh

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Rdp') is not None:
            self.rdp = m.get('Rdp')

        if m.get('SqlServer') is not None:
            self.sql_server = m.get('SqlServer')

        if m.get('Ssh') is not None:
            self.ssh = m.get('Ssh')

        return self

