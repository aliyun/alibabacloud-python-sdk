# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetImageBuildRiskStatusRequest(DaraModel):
    def __init__(
        self,
        image_uuids: str = None,
        resource_directory_account_id: int = None,
        risk_key: str = None,
        status: int = None,
    ):
        # The list of image UUIDs. Separate multiple UUIDs with commas.
        # >Call the [DescribeImageInstances](~~DescribeImageInstances~~) operation to obtain this parameter.
        self.image_uuids = image_uuids
        # The ID of the member accounts of the resource folder (Alibaba Cloud account).
        # >Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The risk keyword.
        self.risk_key = risk_key
        # The status. Valid values:
        # - **0**: Unhandled.
        # - **1**: Ignored.
        # - **2**: False positive.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_uuids is not None:
            result['ImageUuids'] = self.image_uuids

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.risk_key is not None:
            result['RiskKey'] = self.risk_key

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageUuids') is not None:
            self.image_uuids = m.get('ImageUuids')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RiskKey') is not None:
            self.risk_key = m.get('RiskKey')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

