# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReportSyntheticFileUploadedRequest(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        file_type: int = None,
        region_id: str = None,
    ):
        # The `fileName` returned when you obtain the upload URL for the site monitoring file. Pass this value exactly as returned after the upload is complete. You must call this operation within 15 minutes after the file name is generated.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The type code of the site monitoring file. Set this parameter to `1` when you report a CA certificate file.
        # 
        # This parameter is required.
        self.file_type = file_type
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

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

