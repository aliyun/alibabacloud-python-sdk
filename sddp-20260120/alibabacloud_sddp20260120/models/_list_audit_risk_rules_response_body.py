# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sddp20260120 import models as main_models
from darabonba.model import DaraModel

class ListAuditRiskRulesResponseBody(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        items: List[main_models.ListAuditRiskRulesResponseBodyItems] = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The page number of the returned results.
        self.current_page = current_page
        # The list of audit risk rule records on the current page.
        self.items = items
        # The number of entries returned per page.
        self.page_size = page_size
        # The ID of the API request.
        self.request_id = request_id
        # The total number of rule records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListAuditRiskRulesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAuditRiskRulesResponseBodyItems(DaraModel):
    def __init__(
        self,
        alarm_count: int = None,
        alarm_source: str = None,
        alert_frequency: str = None,
        client_ip_count: int = None,
        first_alarm_time: int = None,
        handle_mark_time: int = None,
        handle_status: str = None,
        instance_count: int = None,
        last_alarm_time: int = None,
        model_id: str = None,
        model_name: str = None,
        product_code: str = None,
        risk_handle_id: int = None,
        risk_id: int = None,
        rule_category_id: int = None,
        rule_category_name: str = None,
        rule_id: int = None,
        rule_name: str = None,
        support_ai: bool = None,
        total_alarm_count: int = None,
        total_client_ip_count: int = None,
        total_instance_count: int = None,
        total_user_name_count: int = None,
        user_name_count: int = None,
        warn_level: int = None,
        warn_level_name: str = None,
    ):
        # The number of unhandled alerts in the risk record.
        self.alarm_count = alarm_count
        # The source of the alert. Valid values: `DSC` (audit alerts) and `DSC_SLOW_SQL` (slow query logs).
        self.alarm_source = alarm_source
        # The alert frequency calculated over a 24-hour period, expressed as the number of alerts per day, such as `1 alert/day`.
        self.alert_frequency = alert_frequency
        # The number of client IP addresses involved in unhandled alerts. The IP addresses are deduplicated by client IP address (`ClientIp`).
        self.client_ip_count = client_ip_count
        # The time when the first alert was triggered for the risk record. The value is a UNIX timestamp in milliseconds.
        self.first_alarm_time = first_alarm_time
        # The time when the risk handling status was marked. The value is a UNIX timestamp in milliseconds. If the risk is unhandled, `0` is returned.
        self.handle_mark_time = handle_mark_time
        # The risk handling status. Valid values: `UNPROCESSED` (unhandled), `PROCESSING` (processing), `PROCESSED` (handled), `PART_PROCESSED` (partially handled), and `FAIL_PROCESSED` (handling failed).
        self.handle_status = handle_status
        # The number of asset instances involved in unhandled alerts. The instances are deduplicated.
        self.instance_count = instance_count
        # The time when the last alert was triggered for the risk record. The value is a UNIX timestamp in milliseconds.
        self.last_alarm_time = last_alarm_time
        # The IDs of the sensitive data detection models associated with the rule. Multiple IDs are separated by commas (`,`).
        self.model_id = model_id
        # The names of the sensitive data detection models associated with the rule. Multiple names are separated by commas (`,`).
        self.model_name = model_name
        # The code of the cloud service associated with the risk record. Valid values: `ODPS`, `OSS`, `ADS`, `OTS`, `RDS`, `SelfDB`, `DRDS`, `POLARDB`, `GPDB`, `OB`, `MongoDB`, `PPAS`, `DataHub`, `CDP`, `DbAudit`, `DataWorks`, `Redis`, `Dataphin`, `PolarDBX2`, `SLS`, `CPFS`, `Lindorm`, `AiAgent`, and `NAS`.
        self.product_code = product_code
        # The ID of the risk handling record. This parameter is empty if the risk is unhandled.
        self.risk_handle_id = risk_handle_id
        # The ID of the risk record.
        self.risk_id = risk_id
        # The ID of the category to which the rule belongs.
        self.rule_category_id = rule_category_id
        # The name of the category to which the rule belongs.
        self.rule_category_name = rule_category_name
        # The ID of the audit risk rule.
        self.rule_id = rule_id
        # The name of the audit risk rule.
        self.rule_name = rule_name
        # Specifies whether AI-based analysis is supported. Valid values: `true` (supported) and `false` (not supported).
        self.support_ai = support_ai
        # The total number of historical alerts for the risk record.
        self.total_alarm_count = total_alarm_count
        # The total number of client IP addresses involved in historical alerts. The IP addresses are deduplicated by client IP address (`ClientIp`).
        self.total_client_ip_count = total_client_ip_count
        # The total number of asset instances involved in historical alerts. The instances are deduplicated.
        self.total_instance_count = total_instance_count
        # The total number of accounts involved in historical alerts. The accounts are deduplicated by username (`userName`).
        self.total_user_name_count = total_user_name_count
        # The number of accounts involved in unhandled alerts. The accounts are deduplicated by username (`userName`).
        self.user_name_count = user_name_count
        # The code of the risk level. Valid values: `1` (low risk), `2` (medium risk), and `3` (high risk).
        self.warn_level = warn_level
        # The name of the risk level. Valid values: `Low risk`, `Medium risk`, and `High risk`.
        self.warn_level_name = warn_level_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alarm_count is not None:
            result['AlarmCount'] = self.alarm_count

        if self.alarm_source is not None:
            result['AlarmSource'] = self.alarm_source

        if self.alert_frequency is not None:
            result['AlertFrequency'] = self.alert_frequency

        if self.client_ip_count is not None:
            result['ClientIpCount'] = self.client_ip_count

        if self.first_alarm_time is not None:
            result['FirstAlarmTime'] = self.first_alarm_time

        if self.handle_mark_time is not None:
            result['HandleMarkTime'] = self.handle_mark_time

        if self.handle_status is not None:
            result['HandleStatus'] = self.handle_status

        if self.instance_count is not None:
            result['InstanceCount'] = self.instance_count

        if self.last_alarm_time is not None:
            result['LastAlarmTime'] = self.last_alarm_time

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.risk_handle_id is not None:
            result['RiskHandleId'] = self.risk_handle_id

        if self.risk_id is not None:
            result['RiskId'] = self.risk_id

        if self.rule_category_id is not None:
            result['RuleCategoryId'] = self.rule_category_id

        if self.rule_category_name is not None:
            result['RuleCategoryName'] = self.rule_category_name

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.support_ai is not None:
            result['SupportAi'] = self.support_ai

        if self.total_alarm_count is not None:
            result['TotalAlarmCount'] = self.total_alarm_count

        if self.total_client_ip_count is not None:
            result['TotalClientIpCount'] = self.total_client_ip_count

        if self.total_instance_count is not None:
            result['TotalInstanceCount'] = self.total_instance_count

        if self.total_user_name_count is not None:
            result['TotalUserNameCount'] = self.total_user_name_count

        if self.user_name_count is not None:
            result['UserNameCount'] = self.user_name_count

        if self.warn_level is not None:
            result['WarnLevel'] = self.warn_level

        if self.warn_level_name is not None:
            result['WarnLevelName'] = self.warn_level_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlarmCount') is not None:
            self.alarm_count = m.get('AlarmCount')

        if m.get('AlarmSource') is not None:
            self.alarm_source = m.get('AlarmSource')

        if m.get('AlertFrequency') is not None:
            self.alert_frequency = m.get('AlertFrequency')

        if m.get('ClientIpCount') is not None:
            self.client_ip_count = m.get('ClientIpCount')

        if m.get('FirstAlarmTime') is not None:
            self.first_alarm_time = m.get('FirstAlarmTime')

        if m.get('HandleMarkTime') is not None:
            self.handle_mark_time = m.get('HandleMarkTime')

        if m.get('HandleStatus') is not None:
            self.handle_status = m.get('HandleStatus')

        if m.get('InstanceCount') is not None:
            self.instance_count = m.get('InstanceCount')

        if m.get('LastAlarmTime') is not None:
            self.last_alarm_time = m.get('LastAlarmTime')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('RiskHandleId') is not None:
            self.risk_handle_id = m.get('RiskHandleId')

        if m.get('RiskId') is not None:
            self.risk_id = m.get('RiskId')

        if m.get('RuleCategoryId') is not None:
            self.rule_category_id = m.get('RuleCategoryId')

        if m.get('RuleCategoryName') is not None:
            self.rule_category_name = m.get('RuleCategoryName')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('SupportAi') is not None:
            self.support_ai = m.get('SupportAi')

        if m.get('TotalAlarmCount') is not None:
            self.total_alarm_count = m.get('TotalAlarmCount')

        if m.get('TotalClientIpCount') is not None:
            self.total_client_ip_count = m.get('TotalClientIpCount')

        if m.get('TotalInstanceCount') is not None:
            self.total_instance_count = m.get('TotalInstanceCount')

        if m.get('TotalUserNameCount') is not None:
            self.total_user_name_count = m.get('TotalUserNameCount')

        if m.get('UserNameCount') is not None:
            self.user_name_count = m.get('UserNameCount')

        if m.get('WarnLevel') is not None:
            self.warn_level = m.get('WarnLevel')

        if m.get('WarnLevelName') is not None:
            self.warn_level_name = m.get('WarnLevelName')

        return self

