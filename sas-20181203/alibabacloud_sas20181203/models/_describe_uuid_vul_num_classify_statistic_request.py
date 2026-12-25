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
        self.resource_directory_account_id = resource_directory_account_id
        # The unique identifier of the asset. If ImageVul is false, specify the server UUID. If ImageVul is true, specify the image ID. Separate multiple values with commas (,).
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

