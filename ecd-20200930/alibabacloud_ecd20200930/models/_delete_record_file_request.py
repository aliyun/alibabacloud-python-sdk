# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DeleteRecordFileRequest(DaraModel):
    def __init__(
        self,
        file_names: List[str] = None,
        region_id: str = None,
    ):
        # The list of screen recording file names to delete.
        # 
        # This parameter is required.
        self.file_names = file_names
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_names is not None:
            result['FileNames'] = self.file_names

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileNames') is not None:
            self.file_names = m.get('FileNames')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

