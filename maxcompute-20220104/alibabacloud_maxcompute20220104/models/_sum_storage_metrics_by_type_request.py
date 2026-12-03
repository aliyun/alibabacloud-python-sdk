# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SumStorageMetricsByTypeRequest(DaraModel):
    def __init__(
        self,
        end_date: int = None,
        project_names: List[str] = None,
        start_date: int = None,
        stats_type: str = None,
    ):
        # The end time of the statistical period. The value is a millisecond-level timestamp. This parameter is required.
        self.end_date = end_date
        # The instance names.
        self.project_names = project_names
        # The start time of the statistical period. The value is a millisecond-level timestamp. This parameter is required.
        self.start_date = start_date
        # The statistical type. Valid values:
        # - PROJECT: instance.
        # - STORAGE_TYPE: storage type.
        self.stats_type = stats_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_date is not None:
            result['endDate'] = self.end_date

        if self.project_names is not None:
            result['projectNames'] = self.project_names

        if self.start_date is not None:
            result['startDate'] = self.start_date

        if self.stats_type is not None:
            result['statsType'] = self.stats_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endDate') is not None:
            self.end_date = m.get('endDate')

        if m.get('projectNames') is not None:
            self.project_names = m.get('projectNames')

        if m.get('startDate') is not None:
            self.start_date = m.get('startDate')

        if m.get('statsType') is not None:
            self.stats_type = m.get('statsType')

        return self

