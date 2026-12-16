# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSasAssetStatisticsColumnResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        statistics_column: str = None,
    ):
        # Zhu Meng
        self.request_id = request_id
        # Queries asset details based on the displayed columns on the Server(s) tab. The detailed information includes the server information, tag, VPC, operating system, and region.
        self.statistics_column = statistics_column

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.statistics_column is not None:
            result['StatisticsColumn'] = self.statistics_column

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('StatisticsColumn') is not None:
            self.statistics_column = m.get('StatisticsColumn')

        return self

