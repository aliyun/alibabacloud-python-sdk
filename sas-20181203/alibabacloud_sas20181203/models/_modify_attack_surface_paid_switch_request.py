# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyAttackSurfacePaidSwitchRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        total_switch: int = None,
    ):
        # The ID of the Attack Surface Management (ASM) instance. Subscription instances (with the as- or asm- prefix) and pay-as-you-go instances (with the asm-postpaid- prefix) are supported. The system automatically routes requests based on the prefix.
        # > You can call the GetAttackSurfaceConfig operation to query the instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The master switch for elastic metering. Valid values:
        # - **0**: Disabled.
        # - **1**: Enabled.
        # The switch is enabled only when the value is set to 1. Any other value is processed as 0 (Disabled).
        # 
        # This parameter is required.
        self.total_switch = total_switch

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.total_switch is not None:
            result['TotalSwitch'] = self.total_switch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('TotalSwitch') is not None:
            self.total_switch = m.get('TotalSwitch')

        return self

