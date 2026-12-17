# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyHybridPaidModuleSwitchRequest(DaraModel):
    def __init__(
        self,
        hybrid_switch: int = None,
        instance_id: str = None,
    ):
        # The switch for the hybrid billing feature. Valid values:
        # 
        # **0**: Disabled.
        # 
        # **1**: Enabled.
        self.hybrid_switch = hybrid_switch
        # The hybrid billing instance ID.
        # 
        # >You can invoke the DescribeVersionConfig operation to obtain this parameter.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hybrid_switch is not None:
            result['HybridSwitch'] = self.hybrid_switch

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HybridSwitch') is not None:
            self.hybrid_switch = m.get('HybridSwitch')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

