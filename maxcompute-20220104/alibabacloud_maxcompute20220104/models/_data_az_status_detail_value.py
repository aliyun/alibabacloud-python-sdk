# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DataAzStatusDetailValue(DaraModel):
    def __init__(
        self,
        storage_az_status: str = None,
        compute_az_status: str = None,
    ):
        # The storage disaster recovery status of the zone. The valid values are the same as those of drStatus.
        self.storage_az_status = storage_az_status
        # The compute disaster recovery status of the zone. If the status is enabled, inuse is returned. Otherwise, this field is empty.
        self.compute_az_status = compute_az_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.storage_az_status is not None:
            result['storageAzStatus'] = self.storage_az_status

        if self.compute_az_status is not None:
            result['computeAzStatus'] = self.compute_az_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('storageAzStatus') is not None:
            self.storage_az_status = m.get('storageAzStatus')

        if m.get('computeAzStatus') is not None:
            self.compute_az_status = m.get('computeAzStatus')

        return self

