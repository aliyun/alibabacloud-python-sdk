# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class ListRLTrajectoriesResponseBody(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        page_number: int = None,
        page_size: int = None,
        prompt_uid: str = None,
        request_id: str = None,
        total_count: int = None,
        trajectories: List[main_models.RLTrajectory] = None,
    ):
        # The job ID.
        self.job_id = job_id
        # The effective page number. If pagination parameters are not specified, the default value 1 is used.
        self.page_number = page_number
        # The effective number of entries per page. If pagination parameters are not specified, the default value 10 is used.
        self.page_size = page_size
        # The sample UID.
        self.prompt_uid = prompt_uid
        # The request ID.
        self.request_id = request_id
        # The total number of trajectories under the UID before pagination. This is an exact value, unless Truncated is true, in which case it represents a lower bound.
        self.total_count = total_count
        # The list of trajectories on the current page, sorted in ascending order by SampleIndex.
        self.trajectories = trajectories

    def validate(self):
        if self.trajectories:
            for v1 in self.trajectories:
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

        if self.prompt_uid is not None:
            result['PromptUid'] = self.prompt_uid

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        result['Trajectories'] = []
        if self.trajectories is not None:
            for k1 in self.trajectories:
                result['Trajectories'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PromptUid') is not None:
            self.prompt_uid = m.get('PromptUid')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        self.trajectories = []
        if m.get('Trajectories') is not None:
            for k1 in m.get('Trajectories'):
                temp_model = main_models.RLTrajectory()
                self.trajectories.append(temp_model.from_map(k1))

        return self

