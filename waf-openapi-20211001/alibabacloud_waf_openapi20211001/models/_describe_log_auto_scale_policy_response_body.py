# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeLogAutoScalePolicyResponseBody(DaraModel):
    def __init__(
        self,
        expand_enabled: bool = None,
        expand_max_capacity_tb: float = None,
        expand_step_tb: float = None,
        expand_threshold_percent: int = None,
        request_id: str = None,
    ):
        # Indicates whether automatic capacity expansion for logs is enabled. Valid values:
        # 
        # - **true**: enabled.
        # 
        # - **false**: disabled.
        self.expand_enabled = expand_enabled
        # The maximum capacity for automatic log expansion. Unit: TB.
        self.expand_max_capacity_tb = expand_max_capacity_tb
        # The log capacity increment for each expansion. Unit: TB.
        self.expand_step_tb = expand_step_tb
        # The log usage threshold that triggers capacity expansion. Unit: percentage.
        self.expand_threshold_percent = expand_threshold_percent
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expand_enabled is not None:
            result['ExpandEnabled'] = self.expand_enabled

        if self.expand_max_capacity_tb is not None:
            result['ExpandMaxCapacityTB'] = self.expand_max_capacity_tb

        if self.expand_step_tb is not None:
            result['ExpandStepTB'] = self.expand_step_tb

        if self.expand_threshold_percent is not None:
            result['ExpandThresholdPercent'] = self.expand_threshold_percent

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpandEnabled') is not None:
            self.expand_enabled = m.get('ExpandEnabled')

        if m.get('ExpandMaxCapacityTB') is not None:
            self.expand_max_capacity_tb = m.get('ExpandMaxCapacityTB')

        if m.get('ExpandStepTB') is not None:
            self.expand_step_tb = m.get('ExpandStepTB')

        if m.get('ExpandThresholdPercent') is not None:
            self.expand_threshold_percent = m.get('ExpandThresholdPercent')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

