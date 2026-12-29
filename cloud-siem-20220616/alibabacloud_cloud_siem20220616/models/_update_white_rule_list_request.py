# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateWhiteRuleListRequest(DaraModel):
    def __init__(
        self,
        expression: str = None,
        incident_uuid: str = None,
        region_id: str = None,
        role_for: int = None,
        role_type: int = None,
        white_rule_id: int = None,
    ):
        # The alert whitelist rule. Encode the following content as a JSON string.
        # 
        # - To update an existing rule, set WhiteRuleId to the ID of the existing rule and set Expression to a single expression object. You can use the Expression object returned by DescribeWhiteRuleList and retain the capitalization of fields such as Logic and Conditions.
        # - To create a rule, set WhiteRuleId to 0 and set Expression to an array of rule objects. The expression field of each rule object contains an expression object.
        # 
        # This parameter is required.
        self.expression = expression
        # The globally unique ID of the incident.
        self.incident_uuid = incident_uuid
        # The region where the data management center for Threat Analysis is located. Select the region of the management center based on the region where your assets are located. Valid values:
        # 
        # - cn-hangzhou: Assets are located in the Chinese mainland and Hong Kong (China).
        # - ap-southeast-1: Assets are located outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the user whose perspective the administrator switches to.
        self.role_for = role_for
        # The view type. Valid values:
        # 
        # - 0: The view of the current Alibaba Cloud account.
        # - 1: The view of all accounts in the enterprise.
        self.role_type = role_type
        # The unique ID of the whitelist rule.
        # 
        # This parameter is required.
        self.white_rule_id = white_rule_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expression is not None:
            result['Expression'] = self.expression

        if self.incident_uuid is not None:
            result['IncidentUuid'] = self.incident_uuid

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        if self.white_rule_id is not None:
            result['WhiteRuleId'] = self.white_rule_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Expression') is not None:
            self.expression = m.get('Expression')

        if m.get('IncidentUuid') is not None:
            self.incident_uuid = m.get('IncidentUuid')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        if m.get('WhiteRuleId') is not None:
            self.white_rule_id = m.get('WhiteRuleId')

        return self

