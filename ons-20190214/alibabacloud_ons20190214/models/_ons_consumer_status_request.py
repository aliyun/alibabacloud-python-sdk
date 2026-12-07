# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnsConsumerStatusRequest(DaraModel):
    def __init__(
        self,
        detail: bool = None,
        group_id: str = None,
        instance_id: str = None,
        need_jstack: bool = None,
    ):
        # Specifies whether to query detailed information. Valid values:
        # 
        # - **true**: Queries detailed information. You can obtain the **ConsumerConnectionInfoList** and **DetailInTopicList** response parameters.
        # 
        # - **false**: Does not query detailed information. The **ConsumerConnectionInfoList** and **DetailInTopicList** response parameters are empty. This is the default value.
        self.detail = detail
        # The ID of the consumer group to query.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The instance ID corresponding to the group ID to query.
        self.instance_id = instance_id
        # Specifies whether to print Jstack information. Valid values:
        # - **true**: Prints Jstack information. You can obtain the stack information from the **Jstack** response parameter.
        #  > To print Jstack information, make sure that the **Detail** request parameter is set to **true**.
        # 
        # - **false**: Does not print Jstack information. The **Jstack** response parameter is empty. This is the default value.
        self.need_jstack = need_jstack

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.detail is not None:
            result['Detail'] = self.detail

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.need_jstack is not None:
            result['NeedJstack'] = self.need_jstack

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Detail') is not None:
            self.detail = m.get('Detail')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NeedJstack') is not None:
            self.need_jstack = m.get('NeedJstack')

        return self

