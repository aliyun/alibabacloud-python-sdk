# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyInstanceMonitorTypeRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        monitor_type: str = None,
        region_id: str = None,
        uid: str = None,
    ):
        # The workspace ID.
        self.instance_id = instance_id
        # The monitoring and alerting feature type.
        self.monitor_type = monitor_type
        # The region ID of the workspace.
        self.region_id = region_id
        # The Alibaba Cloud account ID.
        self.uid = uid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.monitor_type is not None:
            result['MonitorType'] = self.monitor_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.uid is not None:
            result['Uid'] = self.uid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MonitorType') is not None:
            self.monitor_type = m.get('MonitorType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

