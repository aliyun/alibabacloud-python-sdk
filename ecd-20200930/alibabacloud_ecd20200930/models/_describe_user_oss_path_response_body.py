# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeUserOssPathResponseBody(DaraModel):
    def __init__(
        self,
        oss_path: str = None,
        request_id: str = None,
    ):
        # The OSS path associated with the current user by Elastic Desktop Service.
        self.oss_path = oss_path
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.oss_path is not None:
            result['OssPath'] = self.oss_path

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OssPath') is not None:
            self.oss_path = m.get('OssPath')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

