# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetAttackSurfaceBillingStatisticsRequest(DaraModel):
    def __init__(
        self,
        end_date: int = None,
        scene: List[str] = None,
        start_date: int = None,
    ):
        # The end date for the trend query. The value is a millisecond timestamp that corresponds to 00:00:00 on the specified day. The interval is closed. The default value varies by scenario: yesterday for PostPaidTrendLicense, and today for PostPaidTrendCredits.
        self.end_date = end_date
        # The list of query scenarios. You can specify multiple scenarios at a time. Valid values:
        # - **AssetTotal**: The total number of assets and billable assets.
        # - **PostPaidTrendLicense**: The daily trend of excess usage calculated by asset count.
        # - **PostPaidTrendCredits**: The daily trend of excess usage calculated by credit quota.
        # 
        # This parameter is required.
        self.scene = scene
        # The start date for the trend query. The value is a millisecond timestamp that corresponds to 00:00:00 on the specified day. The interval is closed. Default value: 30 days before today. The maximum time span between StartDate and EndDate is 30 days. If the time span exceeds 30 days, the start date is automatically truncated to 30 days before the end date.
        self.start_date = start_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        return self

