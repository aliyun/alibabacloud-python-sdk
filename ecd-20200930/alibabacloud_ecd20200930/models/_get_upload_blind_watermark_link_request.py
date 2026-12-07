# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetUploadBlindWatermarkLinkRequest(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        region_id: str = None,
    ):
        # The name of the blind watermark file to be uploaded.
        # 
        # This parameter is required.
        self.file_name = file_name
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
        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

