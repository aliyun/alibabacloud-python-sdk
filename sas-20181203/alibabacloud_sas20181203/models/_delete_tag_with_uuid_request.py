# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteTagWithUuidRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        tag_name: str = None,
        uuid_list: str = None,
    ):
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the tag.
        # 
        # This parameter is required.
        self.tag_name = tag_name
        # The UUIDs of the servers.
        # > If UuidList is specified, Security Center deletes the tag only from the servers specified in UuidList when you call this operation. If UuidList is left empty, Security Center deletes the tag from all servers.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.tag_name is not None:
            result['TagName'] = self.tag_name

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TagName') is not None:
            self.tag_name = m.get('TagName')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

