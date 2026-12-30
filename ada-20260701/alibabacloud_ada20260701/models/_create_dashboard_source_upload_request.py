# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDashboardSourceUploadRequest(DaraModel):
    def __init__(
        self,
        endpoint: str = None,
        purpose: str = None,
        size_bytes: int = None,
    ):
        # The type of the Object Storage Service (OSS) upload endpoint. Valid values:
        # - PUBLIC: the public endpoint. This is the default value.
        # - VPC: the VPC endpoint on the Alibaba Cloud internal network.
        self.endpoint = endpoint
        # The purpose of the uploaded file. Valid values:
        # - SOURCE: the authoring source JSON file. This is the default value. The maximum size is 2 MiB. The file name is source.json and the media type is application/json.
        # - THUMBNAIL: the WebP thumbnail of the dashboard. The maximum size is 512 KiB. The file name is thumbnail.webp and the media type is image/webp.
        self.purpose = purpose
        # The exact size in bytes of the envelope JSON file to be uploaded. Valid values: 1 to 2097152 (2 MiB). The actual size of the uploaded file must strictly match this value.
        # 
        # This parameter is required.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

