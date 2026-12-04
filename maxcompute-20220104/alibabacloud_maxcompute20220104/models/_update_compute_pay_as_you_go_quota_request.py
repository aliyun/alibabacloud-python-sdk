# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateComputePayAsYouGoQuotaRequest(DaraModel):
    def __init__(
        self,
        enable_priority: bool = None,
        force_reserved_min: bool = None,
        nickname: str = None,
        scheduler_type: str = None,
        single_job_culimit: int = None,
    ):
        # Specifies whether to enable job priority scheduling. Valid values: true and false.
        self.enable_priority = enable_priority
        # The parameters that can be modified for pay-as-you-go.
        self.force_reserved_min = force_reserved_min
        # The name of the sub-quota to be updated.
        self.nickname = nickname
        # The scheduling policy. Valid values: Fifo (first-in, first-out) and Fair (fair scheduling).
        self.scheduler_type = scheduler_type
        # The maximum number of compute units (CUs) that a single job can use.
        self.single_job_culimit = single_job_culimit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_priority is not None:
            result['enablePriority'] = self.enable_priority

        if self.force_reserved_min is not None:
            result['forceReservedMin'] = self.force_reserved_min

        if self.nickname is not None:
            result['nickname'] = self.nickname

        if self.scheduler_type is not None:
            result['schedulerType'] = self.scheduler_type

        if self.single_job_culimit is not None:
            result['singleJobCULimit'] = self.single_job_culimit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enablePriority') is not None:
            self.enable_priority = m.get('enablePriority')

        if m.get('forceReservedMin') is not None:
            self.force_reserved_min = m.get('forceReservedMin')

        if m.get('nickname') is not None:
            self.nickname = m.get('nickname')

        if m.get('schedulerType') is not None:
            self.scheduler_type = m.get('schedulerType')

        if m.get('singleJobCULimit') is not None:
            self.single_job_culimit = m.get('singleJobCULimit')

        return self

