# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class GetAgentUsageOverviewResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAgentUsageOverviewResponseBodyData = None,
        request_id: str = None,
    ):
        # The total settled Credit usage and daily trends for the specified month. Credit values are returned as strings with one decimal place.
        self.data = data
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetAgentUsageOverviewResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAgentUsageOverviewResponseBodyData(DaraModel):
    def __init__(
        self,
        group_by: str = None,
        month: str = None,
        series: List[main_models.GetAgentUsageOverviewResponseBodyDataSeries] = None,
        total_credits: str = None,
        totals: main_models.GetAgentUsageOverviewResponseBodyDataTotals = None,
    ):
        # The grouping dimension for usage trends. Valid values: source (source), model (model), or usage_type (usage type).
        self.group_by = group_by
        # The month to which the usage belongs in YYYY-MM format.
        self.month = month
        # The usage records grouped by day and the specified dimension.
        self.series = series
        # The sum of free, pay-as-you-go, and plan-included usage for the specified month, measured in Credits.
        self.total_credits = total_credits
        # The Credits aggregated by usage type for the specified month.
        self.totals = totals

    def validate(self):
        if self.series:
            for v1 in self.series:
                 if v1:
                    v1.validate()
        if self.totals:
            self.totals.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.month is not None:
            result['Month'] = self.month

        result['Series'] = []
        if self.series is not None:
            for k1 in self.series:
                result['Series'].append(k1.to_map() if k1 else None)

        if self.total_credits is not None:
            result['TotalCredits'] = self.total_credits

        if self.totals is not None:
            result['Totals'] = self.totals.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        self.series = []
        if m.get('Series') is not None:
            for k1 in m.get('Series'):
                temp_model = main_models.GetAgentUsageOverviewResponseBodyDataSeries()
                self.series.append(temp_model.from_map(k1))

        if m.get('TotalCredits') is not None:
            self.total_credits = m.get('TotalCredits')

        if m.get('Totals') is not None:
            temp_model = main_models.GetAgentUsageOverviewResponseBodyDataTotals()
            self.totals = temp_model.from_map(m.get('Totals'))

        return self

class GetAgentUsageOverviewResponseBodyDataTotals(DaraModel):
    def __init__(
        self,
        free: str = None,
        included: str = None,
        postpay: str = None,
    ):
        # The free quota deducted for the specified month, measured in Credits.
        self.free = free
        # The settled plan-included usage for the specified month, measured in Credits.
        self.included = included
        # The settled pay-as-you-go usage for the specified month, measured in Credits.
        self.postpay = postpay

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.free is not None:
            result['Free'] = self.free

        if self.included is not None:
            result['Included'] = self.included

        if self.postpay is not None:
            result['Postpay'] = self.postpay

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Free') is not None:
            self.free = m.get('Free')

        if m.get('Included') is not None:
            self.included = m.get('Included')

        if m.get('Postpay') is not None:
            self.postpay = m.get('Postpay')

        return self

class GetAgentUsageOverviewResponseBodyDataSeries(DaraModel):
    def __init__(
        self,
        credits: str = None,
        day: str = None,
        key: str = None,
    ):
        # The settled usage for the grouping item on the specified day, measured in Credits.
        self.credits = credits
        # The date to which the usage belongs in YYYY-MM-DD format.
        self.day = day
        # The grouping item. The value is determined by GroupBy. For example, when grouped by source, chat indicates a regular conversation.
        self.key = key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credits is not None:
            result['Credits'] = self.credits

        if self.day is not None:
            result['Day'] = self.day

        if self.key is not None:
            result['Key'] = self.key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Credits') is not None:
            self.credits = m.get('Credits')

        if m.get('Day') is not None:
            self.day = m.get('Day')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        return self

