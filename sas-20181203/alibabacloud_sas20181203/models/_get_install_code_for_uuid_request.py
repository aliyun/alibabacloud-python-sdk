# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetInstallCodeForUuidRequest(DaraModel):
    def __init__(
        self,
        uuid: str = None,
    ):
        # The UUID of the server for which you want to query the client installation code.
        # 
        # 
        # > Invoke the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain this parameter.
        # 
        # Note: This operation supports only third-party cloud vendor assets, such as assets from Tencent Cloud, Huawei Cloud, AWS, Azure, and Volcengine. The Vendor parameter of these assets cannot be ALIYUN, OUT, or IDC. If you pass the UUID of an Alibaba Cloud ECS instance, an on-premises IDC asset, or an OUT asset, the system returns IllegalParameter (HTTP 400, error code -101). You do not need to invoke the AddInstallCode operation to create an installation code in advance. If the asset does not have a valid installation code, the system automatically creates one.
        # 
        # This parameter is required.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

