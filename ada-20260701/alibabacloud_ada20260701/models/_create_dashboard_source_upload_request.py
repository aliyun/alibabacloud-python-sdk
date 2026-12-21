# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDashboardSourceUploadRequest(DaraModel):
    def __init__(
        self,
        endpoint: str = None,
        size_bytes: int = None,
    ):
        # The Object Storage Service (OSS) upload endpoint type. Valid values: `PUBLIC` (Internet endpoint, default) and `VPC` (Alibaba Cloud internal VPC endpoint).
        self.endpoint = endpoint
        # The exact byte size of the envelope JSON file to be uploaded, in bytes. Valid values: 1 to 2097152 (2 MiB). The actual size of the uploaded file must strictly match this value.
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

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

