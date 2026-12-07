# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ons20190214 import models as main_models
from darabonba.model import DaraModel

class OnsInstanceInServiceListRequest(DaraModel):
    def __init__(
        self,
        need_resource_info: bool = None,
        tag: List[main_models.OnsInstanceInServiceListRequestTag] = None,
    ):
        # Specifies whether to return resource statistics information, including the number of topics and the number of consumer groups in the instance.
        self.need_resource_info = need_resource_info
        # The list of tags bound to the instances. The list can contain a maximum of 20 elements.
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.need_resource_info is not None:
            result['NeedResourceInfo'] = self.need_resource_info

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NeedResourceInfo') is not None:
            self.need_resource_info = m.get('NeedResourceInfo')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.OnsInstanceInServiceListRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class OnsInstanceInServiceListRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the instance. **Key** and **Value** must be both specified or both left empty. If both are specified, instances are filtered based on the tag. If neither is specified, all instances are queried.
        # 
        # - If this value is specified, it cannot be an empty string.
        # - The value can be up to 128 characters in length. It cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value of the resource. **Key** and **Value** must be both specified or both left empty. If both are specified, instances are filtered based on the tag. If neither is specified, all instances are queried.
        # 
        # - If this value is specified, it can be an empty string.
        # - The value can be up to 128 characters in length. It cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

