# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSasLeftConditionRequest(DaraModel):
    def __init__(
        self,
        condition_type: str = None,
        filter_conditions: str = None,
        lang: str = None,
        source_ip: str = None,
    ):
        # The filter condition type. Valid values:
        # - **region**: Region.
        # - **assetType**: Asset type.
        # - **tag**: Asset tag.
        # - **clientStatus**: Agent status.
        # - **os**: Operating system.
        # - **safeStatus**: Security risk status (baseline check, vulnerability, and security alert).
        # - **groupId**: Asset group.
        # - **status**: ECS instance running status.
        # 
        # This parameter is required.
        self.condition_type = condition_type
        # The additional filter conditions. The value is a JSON-formatted string. Supported keys:
        # - **assetType**: The asset type code.
        # - **tag**: The asset tag ID.
        # - **safeStatus**: The security risk type. Valid values: healthCheck (baseline check), vul (vulnerability), and suspicious (security alert).
        # - **region**: The region ID.
        # - **clientStatus**: The agent status.
        # - **groupId**: The asset group ID.
        # - **os**: The operating system.
        # - **remark**: The asset remark.
        # - **status**: The ECS instance status.
        # - **importentAssetName**: The asset importance.
        # The assetType, tag, region, clientStatus, groupId, and os parameters support multiple values, which are separated by commas (,).
        self.filter_conditions = filter_conditions
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The source IP address of the request. You do not need to specify this parameter. The system automatically obtains the value.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_type is not None:
            result['ConditionType'] = self.condition_type

        if self.filter_conditions is not None:
            result['FilterConditions'] = self.filter_conditions

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionType') is not None:
            self.condition_type = m.get('ConditionType')

        if m.get('FilterConditions') is not None:
            self.filter_conditions = m.get('FilterConditions')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

