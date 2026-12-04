# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyInstanceRequest(DaraModel):
    def __init__(
        self,
        concurrency: int = None,
        description: str = None,
        instance_id: str = None,
        name: str = None,
        shared_concurrency_enabled: bool = None,
        shared_hybrid_concurrency_enabled: bool = None,
    ):
        # The maximum concurrency of the instance.
        self.concurrency = concurrency
        # The description.
        self.description = description
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The instance name.
        self.name = name
        # Specifies whether to enable subscription sharing at the current level. This setting is independent of the hybrid sharing setting, and valid script values are controlled by the corresponding setting of the parent instance. If this parameter is not specified, the value remains unchanged. An explicit value of false takes effect.
        self.shared_concurrency_enabled = shared_concurrency_enabled
        # Specifies whether to enable hybrid sharing at the current level. This setting takes effect only for HYBRID, and valid script values are controlled by the corresponding setting of the parent instance. If this parameter is not specified, the value remains unchanged. An explicit value of false takes effect.
        self.shared_hybrid_concurrency_enabled = shared_hybrid_concurrency_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency

        if self.description is not None:
            result['Description'] = self.description

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.name is not None:
            result['Name'] = self.name

        if self.shared_concurrency_enabled is not None:
            result['SharedConcurrencyEnabled'] = self.shared_concurrency_enabled

        if self.shared_hybrid_concurrency_enabled is not None:
            result['SharedHybridConcurrencyEnabled'] = self.shared_hybrid_concurrency_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Concurrency') is not None:
            self.concurrency = m.get('Concurrency')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SharedConcurrencyEnabled') is not None:
            self.shared_concurrency_enabled = m.get('SharedConcurrencyEnabled')

        if m.get('SharedHybridConcurrencyEnabled') is not None:
            self.shared_hybrid_concurrency_enabled = m.get('SharedHybridConcurrencyEnabled')

        return self

