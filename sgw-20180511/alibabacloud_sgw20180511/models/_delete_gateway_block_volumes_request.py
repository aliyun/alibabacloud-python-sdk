# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteGatewayBlockVolumesRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        index_id: str = None,
        is_source_deletion: bool = None,
        security_token: str = None,
    ):
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The index ID. You can call the DescribeGatewayBlockVolumes operation to obtain the index ID.
        # 
        # This parameter is required.
        self.index_id = index_id
        # Specifies whether to delete the source data. Valid values:
        # 
        # - true: Deletes the data in the OSS bucket on Alibaba Cloud when the block gateway volume is deleted. Proceed with caution.
        # 
        # - false: Does not delete the data in the OSS bucket on Alibaba Cloud when the block gateway volume is deleted.
        # Default value: false.
        self.is_source_deletion = is_source_deletion
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.is_source_deletion is not None:
            result['IsSourceDeletion'] = self.is_source_deletion

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('IsSourceDeletion') is not None:
            self.is_source_deletion = m.get('IsSourceDeletion')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

