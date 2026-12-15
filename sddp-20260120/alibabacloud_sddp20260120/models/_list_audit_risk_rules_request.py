# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAuditRiskRulesRequest(DaraModel):
    def __init__(
        self,
        alarm_source: str = None,
        current_page: int = None,
        handle_end_time: int = None,
        handle_start_time: int = None,
        handle_status: str = None,
        instance_id: str = None,
        page_size: int = None,
        product_code: str = None,
        rule_category_id: int = None,
        rule_category_ids: str = None,
        rule_id: int = None,
        rule_name: str = None,
        warn_level: int = None,
        warn_level_name: str = None,
    ):
        # The alert source used for filtering. Valid values: `DSC` (audit alerts) and `DSC_SLOW_SQL` (slow query logs).
        self.alarm_source = alarm_source
        # The page number to query. The starting value and default value are both `1`.
        self.current_page = current_page
        # The end time for filtering by handling time. The value is a UNIX timestamp in milliseconds. Only records with a handling time less than this value are matched.
        self.handle_end_time = handle_end_time
        # The start time for filtering by handling time. The value is a UNIX timestamp in milliseconds. Only records with a handling time greater than or equal to this value are matched.
        self.handle_start_time = handle_start_time
        # The risk handling status used for filtering. Valid values: `UNPROCESSED` (unhandled), `PROCESSING` (handling), `PROCESSED` (handled), `PART_PROCESSED` (partially handled), and `FAIL_PROCESSED` (handling failed).
        self.handle_status = handle_status
        # The ID of the asset instance used for filtering.
        self.instance_id = instance_id
        # The number of rule records returned per page. Default value: `10`. Maximum value: `50`.
        self.page_size = page_size
        # The code of the cloud service used for filtering. Valid values: `ODPS`, `OSS`, `ADS`, `OTS`, `RDS`, `SelfDB`, `DRDS`, `POLARDB`, `GPDB`, `OB`, `MongoDB`, `PPAS`, `DataHub`, `CDP`, `DbAudit`, `DataWorks`, `Redis`, `Dataphin`, `PolarDBX2`, `SLS`, `CPFS`, `Lindorm`, `AiAgent`, and `NAS`.
        self.product_code = product_code
        # The ID of the rule category used for filtering.
        self.rule_category_id = rule_category_id
        # The IDs of the rule categories used for filtering. Separate multiple IDs with commas (`,`). Example: `14,9`.
        self.rule_category_ids = rule_category_ids
        # The ID of the audit risk rule to query.
        self.rule_id = rule_id
        # The name of the audit risk rule used for filtering. Fuzzy search is supported.
        self.rule_name = rule_name
        # The risk level code used for filtering. Valid values: `1` (low risk), `2` (medium risk), and `3` (high risk).
        self.warn_level = warn_level
        # The English name of the risk level used for filtering. Valid values: `Low` (low risk), `Middle` (medium risk), and `High` (high risk).
        self.warn_level_name = warn_level_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alarm_source is not None:
            result['AlarmSource'] = self.alarm_source

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.handle_end_time is not None:
            result['HandleEndTime'] = self.handle_end_time

        if self.handle_start_time is not None:
            result['HandleStartTime'] = self.handle_start_time

        if self.handle_status is not None:
            result['HandleStatus'] = self.handle_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.rule_category_id is not None:
            result['RuleCategoryId'] = self.rule_category_id

        if self.rule_category_ids is not None:
            result['RuleCategoryIds'] = self.rule_category_ids

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.warn_level is not None:
            result['WarnLevel'] = self.warn_level

        if self.warn_level_name is not None:
            result['WarnLevelName'] = self.warn_level_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlarmSource') is not None:
            self.alarm_source = m.get('AlarmSource')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('HandleEndTime') is not None:
            self.handle_end_time = m.get('HandleEndTime')

        if m.get('HandleStartTime') is not None:
            self.handle_start_time = m.get('HandleStartTime')

        if m.get('HandleStatus') is not None:
            self.handle_status = m.get('HandleStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('RuleCategoryId') is not None:
            self.rule_category_id = m.get('RuleCategoryId')

        if m.get('RuleCategoryIds') is not None:
            self.rule_category_ids = m.get('RuleCategoryIds')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('WarnLevel') is not None:
            self.warn_level = m.get('WarnLevel')

        if m.get('WarnLevelName') is not None:
            self.warn_level_name = m.get('WarnLevelName')

        return self

