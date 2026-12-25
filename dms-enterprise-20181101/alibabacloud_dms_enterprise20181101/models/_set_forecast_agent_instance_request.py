# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetForecastAgentInstanceRequest(DaraModel):
    def __init__(
        self,
        data_region: str = None,
        instance_uuid: str = None,
    ):
        # The region where the data lake resides.
        self.data_region = data_region
        # The unique identifier of the database backup client for the destination server to be restored.
        # >You can call the [DescribeUniBackupDatabase](~~DescribeUniBackupDatabase~~) operation to obtain this parameter.
        self.instance_uuid = instance_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_region is not None:
            result['DataRegion'] = self.data_region

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataRegion') is not None:
            self.data_region = m.get('DataRegion')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        return self

