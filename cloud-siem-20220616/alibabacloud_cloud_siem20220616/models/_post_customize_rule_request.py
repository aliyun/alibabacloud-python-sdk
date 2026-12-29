# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PostCustomizeRuleRequest(DaraModel):
    def __init__(
        self,
        alert_type: str = None,
        alert_type_mds: str = None,
        att_ck: str = None,
        event_transfer_ext: str = None,
        event_transfer_switch: int = None,
        event_transfer_type: str = None,
        id: int = None,
        log_source: str = None,
        log_source_mds: str = None,
        log_type: str = None,
        log_type_mds: str = None,
        query_cycle: str = None,
        region_id: str = None,
        role_for: int = None,
        role_type: int = None,
        rule_condition: str = None,
        rule_desc: str = None,
        rule_group: str = None,
        rule_name: str = None,
        rule_threshold: str = None,
        threat_level: str = None,
    ):
        # The type of the threat.
        self.alert_type = alert_type
        # The Medusa code for the threat type.
        self.alert_type_mds = alert_type_mds
        # The MITRE ATT&CK attack techniques associated with the custom rule.
        self.att_ck = att_ck
        # The extended information for event generation. This field has a value only when EventTransferType is set to allToSingle. It specifies the cycle length and cycle unit of the alert aggregation window.
        self.event_transfer_ext = event_transfer_ext
        # Specifies whether to convert alerts into events. Valid values:
        # - 0: Do not convert.
        # - 1: Convert.
        self.event_transfer_switch = event_transfer_switch
        # The method used to generate events. Valid values:
        # - default: Default built-in method.
        # - singleToSingle: Generate one event for each alert.
        # - allToSingle: Generate one event for all alerts within a cycle.
        self.event_transfer_type = event_transfer_type
        # The ID of the custom rule.
        self.id = id
        # The log source corresponding to the rule.
        self.log_source = log_source
        # The Medusa code for the log source corresponding to the rule.
        self.log_source_mds = log_source_mds
        # The log type corresponding to the rule.
        self.log_type = log_type
        # The Medusa code for the log type corresponding to the rule.
        self.log_type_mds = log_type_mds
        # The length of the rule window.
        self.query_cycle = query_cycle
        # The region of the data management center for Threat Analysis. You must select the region of the management center based on the region where your assets are located. Valid values:
        # - cn-hangzhou: Assets are located in the Chinese mainland and Hong Kong (China).
        # - ap-southeast-1: Assets are located outside China.
        self.region_id = region_id
        # The ID of the user whose perspective the administrator switches to.
        self.role_for = role_for
        # The view type. Valid values:
        # - 0: Current Alibaba Cloud account view.
        # - 1: View of all accounts under the enterprise.
        self.role_type = role_type
        # The JSON string of the query conditions for the rule.
        self.rule_condition = rule_condition
        # The description of the rule.
        self.rule_desc = rule_desc
        # The log aggregation fields in JSON array format.
        self.rule_group = rule_group
        # The name of the rule.
        self.rule_name = rule_name
        # The JSON string of the threshold configuration for the rule.
        self.rule_threshold = rule_threshold
        # The threat level. Valid values:
        # - serious: High-risk.
        # - suspicious: Medium-risk.
        # - remind: Low-risk.
        self.threat_level = threat_level

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_type is not None:
            result['AlertType'] = self.alert_type

        if self.alert_type_mds is not None:
            result['AlertTypeMds'] = self.alert_type_mds

        if self.att_ck is not None:
            result['AttCk'] = self.att_ck

        if self.event_transfer_ext is not None:
            result['EventTransferExt'] = self.event_transfer_ext

        if self.event_transfer_switch is not None:
            result['EventTransferSwitch'] = self.event_transfer_switch

        if self.event_transfer_type is not None:
            result['EventTransferType'] = self.event_transfer_type

        if self.id is not None:
            result['Id'] = self.id

        if self.log_source is not None:
            result['LogSource'] = self.log_source

        if self.log_source_mds is not None:
            result['LogSourceMds'] = self.log_source_mds

        if self.log_type is not None:
            result['LogType'] = self.log_type

        if self.log_type_mds is not None:
            result['LogTypeMds'] = self.log_type_mds

        if self.query_cycle is not None:
            result['QueryCycle'] = self.query_cycle

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        if self.rule_condition is not None:
            result['RuleCondition'] = self.rule_condition

        if self.rule_desc is not None:
            result['RuleDesc'] = self.rule_desc

        if self.rule_group is not None:
            result['RuleGroup'] = self.rule_group

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_threshold is not None:
            result['RuleThreshold'] = self.rule_threshold

        if self.threat_level is not None:
            result['ThreatLevel'] = self.threat_level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertType') is not None:
            self.alert_type = m.get('AlertType')

        if m.get('AlertTypeMds') is not None:
            self.alert_type_mds = m.get('AlertTypeMds')

        if m.get('AttCk') is not None:
            self.att_ck = m.get('AttCk')

        if m.get('EventTransferExt') is not None:
            self.event_transfer_ext = m.get('EventTransferExt')

        if m.get('EventTransferSwitch') is not None:
            self.event_transfer_switch = m.get('EventTransferSwitch')

        if m.get('EventTransferType') is not None:
            self.event_transfer_type = m.get('EventTransferType')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LogSource') is not None:
            self.log_source = m.get('LogSource')

        if m.get('LogSourceMds') is not None:
            self.log_source_mds = m.get('LogSourceMds')

        if m.get('LogType') is not None:
            self.log_type = m.get('LogType')

        if m.get('LogTypeMds') is not None:
            self.log_type_mds = m.get('LogTypeMds')

        if m.get('QueryCycle') is not None:
            self.query_cycle = m.get('QueryCycle')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        if m.get('RuleCondition') is not None:
            self.rule_condition = m.get('RuleCondition')

        if m.get('RuleDesc') is not None:
            self.rule_desc = m.get('RuleDesc')

        if m.get('RuleGroup') is not None:
            self.rule_group = m.get('RuleGroup')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleThreshold') is not None:
            self.rule_threshold = m.get('RuleThreshold')

        if m.get('ThreatLevel') is not None:
            self.threat_level = m.get('ThreatLevel')

        return self

