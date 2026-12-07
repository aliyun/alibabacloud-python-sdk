# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ons20190214 import models as main_models
from darabonba.model import DaraModel

class OnsGroupListRequest(DaraModel):
    def __init__(
        self,
        group_id: str = None,
        group_type: str = None,
        instance_id: str = None,
        max_results: int = None,
        next_token: str = None,
        tag: List[main_models.OnsGroupListRequestTag] = None,
    ):
        # The group ID used for fuzzy match. If you do not specify this parameter, all group IDs are queried.
        # 
        # If you enter GID_ABC, a fuzzy match is performed by using prefix and suffix matching. All group IDs that contain \*GID_ABC\* are returned, such as GID_test_GID_ABC_123 and GID_ABC_356.
        self.group_id = group_id
        # The protocol applicable to the queried group IDs. Group IDs for the TCP protocol and the HTTP protocol cannot be shared and must be created separately. Valid values:
        # 
        # - **tcp**: the default value. This value indicates that the group ID is applicable only to message sending and receiving over the TCP protocol.
        # - **http**: This value indicates that the group ID is applicable only to message sending and receiving over the HTTP protocol.
        self.group_type = group_type
        # The instance ID corresponding to the group ID for which you want to retrieve the resources.
        self.instance_id = instance_id
        # The maximum number of entries per page. Valid values: 1 to 1000. If you do not specify this parameter, pagination is not applied and all data is returned for compatibility with earlier API versions. If you specify this parameter, pagination is applied.
        self.max_results = max_results
        # The NextToken returned from the previous call. Do not specify this parameter for the first query. You must specify this parameter together with MaxResults. If you specify only this parameter, a parameter error is reported.
        self.next_token = next_token
        # The list of tags bound to the group IDs. The list can contain up to 20 elements.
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
        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.group_type is not None:
            result['GroupType'] = self.group_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('GroupType') is not None:
            self.group_type = m.get('GroupType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.OnsGroupListRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class OnsGroupListRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the group ID. You must specify both **Key** and **Value** or leave both empty. If you specify both, the system filters group IDs based on the tag. If you leave both empty, all group IDs are queried.
        # 
        # - If you specify this parameter, the value cannot be an empty string.
        # - The value can be up to 128 characters in length. It cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        # 
        # This parameter is required.
        self.key = key
        # The tag value of the group ID. You must specify both **Key** and **Value** or leave both empty. If you specify both, the system filters group IDs based on the tag. If you leave both empty, all group IDs are queried.
        # 
        # - If you specify this parameter, the value can be an empty string.
        # - The value can be up to 128 characters in length. It cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        # 
        # This parameter is required.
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

