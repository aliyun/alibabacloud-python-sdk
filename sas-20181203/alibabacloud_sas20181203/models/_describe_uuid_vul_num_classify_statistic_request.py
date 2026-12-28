# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeUuidVulNumClassifyStatisticRequest(DaraModel):
    def __init__(
        self,
        image_vul: bool = None,
        resource_directory_account_id: int = None,
        uuids: str = None,
    ):
        # Specifies whether to query the statistics of image vulnerabilities. Valid values:
        # - true: The Uuids parameter specifies image IDs.
        # - false: The Uuids parameter specifies server UUIDs.
        # Default value: false.
        self.image_vul = image_vul
        # The ID of the member accounts in the resource folder, which is an Alibaba Cloud account.
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The unique identifiers of the assets. If ImageVul is set to false, specify the UUIDs of the servers. If ImageVul is set to true, specify the image IDs. Separate multiple values with commas (,).
        # 
        # This parameter is required.
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_vul is not None:
            result['ImageVul'] = self.image_vul

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageVul') is not None:
            self.image_vul = m.get('ImageVul')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

