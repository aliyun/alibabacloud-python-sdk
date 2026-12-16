# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeOperateInfoResponseBody(DaraModel):
    def __init__(
        self,
        date_array: List[str] = None,
        health_check_aaggregat_value_array: List[str] = None,
        health_check_dealed_count: int = None,
        health_check_value_array: List[str] = None,
        request_id: str = None,
        security_event_dealed_count: int = None,
        success: bool = None,
        susp_event_aaggregat_value_array: List[str] = None,
        susp_event_value_array: List[str] = None,
        vul_aaggregat_value_array: List[str] = None,
        vul_value_array: List[str] = None,
        vulnerability_dealed_count: int = None,
    ):
        self.date_array = date_array
        self.health_check_aaggregat_value_array = health_check_aaggregat_value_array
        self.health_check_dealed_count = health_check_dealed_count
        self.health_check_value_array = health_check_value_array
        self.request_id = request_id
        self.security_event_dealed_count = security_event_dealed_count
        self.success = success
        self.susp_event_aaggregat_value_array = susp_event_aaggregat_value_array
        self.susp_event_value_array = susp_event_value_array
        self.vul_aaggregat_value_array = vul_aaggregat_value_array
        self.vul_value_array = vul_value_array
        self.vulnerability_dealed_count = vulnerability_dealed_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date_array is not None:
            result['DateArray'] = self.date_array

        if self.health_check_aaggregat_value_array is not None:
            result['HealthCheckAaggregatValueArray'] = self.health_check_aaggregat_value_array

        if self.health_check_dealed_count is not None:
            result['HealthCheckDealedCount'] = self.health_check_dealed_count

        if self.health_check_value_array is not None:
            result['HealthCheckValueArray'] = self.health_check_value_array

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.security_event_dealed_count is not None:
            result['SecurityEventDealedCount'] = self.security_event_dealed_count

        if self.success is not None:
            result['Success'] = self.success

        if self.susp_event_aaggregat_value_array is not None:
            result['SuspEventAaggregatValueArray'] = self.susp_event_aaggregat_value_array

        if self.susp_event_value_array is not None:
            result['SuspEventValueArray'] = self.susp_event_value_array

        if self.vul_aaggregat_value_array is not None:
            result['VulAaggregatValueArray'] = self.vul_aaggregat_value_array

        if self.vul_value_array is not None:
            result['VulValueArray'] = self.vul_value_array

        if self.vulnerability_dealed_count is not None:
            result['VulnerabilityDealedCount'] = self.vulnerability_dealed_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DateArray') is not None:
            self.date_array = m.get('DateArray')

        if m.get('HealthCheckAaggregatValueArray') is not None:
            self.health_check_aaggregat_value_array = m.get('HealthCheckAaggregatValueArray')

        if m.get('HealthCheckDealedCount') is not None:
            self.health_check_dealed_count = m.get('HealthCheckDealedCount')

        if m.get('HealthCheckValueArray') is not None:
            self.health_check_value_array = m.get('HealthCheckValueArray')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecurityEventDealedCount') is not None:
            self.security_event_dealed_count = m.get('SecurityEventDealedCount')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('SuspEventAaggregatValueArray') is not None:
            self.susp_event_aaggregat_value_array = m.get('SuspEventAaggregatValueArray')

        if m.get('SuspEventValueArray') is not None:
            self.susp_event_value_array = m.get('SuspEventValueArray')

        if m.get('VulAaggregatValueArray') is not None:
            self.vul_aaggregat_value_array = m.get('VulAaggregatValueArray')

        if m.get('VulValueArray') is not None:
            self.vul_value_array = m.get('VulValueArray')

        if m.get('VulnerabilityDealedCount') is not None:
            self.vulnerability_dealed_count = m.get('VulnerabilityDealedCount')

        return self

