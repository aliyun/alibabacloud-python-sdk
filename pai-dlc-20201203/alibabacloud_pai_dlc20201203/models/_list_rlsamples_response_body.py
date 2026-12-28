# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class ListRLSamplesResponseBody(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        samples: List[main_models.RLSample] = None,
        total_count: int = None,
    ):
        # The job ID.
        self.job_id = job_id
        # The actual page number returned. If pagination parameters are not specified, the default value 1 is used.
        self.page_number = page_number
        # The actual number of entries per page returned. If pagination parameters are not specified, the default value 10 is used.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The list of trajectories on the current page.
        self.samples = samples
        # The total number of trajectories within the query window before pagination. If Truncated is true, this value represents a lower bound rather than the exact total.
        self.total_count = total_count

    def validate(self):
        if self.samples:
            for v1 in self.samples:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Samples'] = []
        if self.samples is not None:
            for k1 in self.samples:
                result['Samples'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.samples = []
        if m.get('Samples') is not None:
            for k1 in m.get('Samples'):
                temp_model = main_models.RLSample()
                self.samples.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

