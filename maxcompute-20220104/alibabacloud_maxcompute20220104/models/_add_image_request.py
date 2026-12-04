# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddImageRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        name: str = None,
    ):
        # The JSON request body. The namespace, repository, and version parameters specify the image namespace, repository, and version tag, respectively. For Enterprise Edition images, you must specify imageInstance. You can set vpcId, vSwitchId, and securityGroupId based on your access requirements. The comment parameter is used to add remarks.
        self.body = body
        # The name of the image.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

