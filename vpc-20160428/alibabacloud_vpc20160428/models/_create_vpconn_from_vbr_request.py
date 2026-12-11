# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateVpconnFromVbrRequest(DaraModel):
    def __init__(
        self,
        dry_run: bool = None,
        order_mode: str = None,
        region_id: str = None,
        token: str = None,
        vbr_id: str = None,
    ):
        # Specifies whether to only perform a dry run for this request. Valid values:
        # 
        # - **true**: performs a dry run without transforming the shared Express Connect circuits. The system checks whether required parameters are specified, the request format, and the instance status. If the request fails the dry run, an error is returned. If the request passes the dry run, the request ID is returned.
        # - **false** (default): sends a Normal request. If the request passes the dry run, the shared Express Connect circuits are transformed.
        self.dry_run = dry_run
        # The payer for the shared Express Connect circuits. Valid values:
        # 
        # - **PayByPhysicalConnectionOwner**: The owner of the Express Connect circuit associated with the shared Express Connect circuits pays the fees.
        # - **PayByVirtualPhysicalConnectionOwner**: The owner of the shared Express Connect circuits pays the fees.
        self.order_mode = order_mode
        # The region ID of the shared Express Connect circuits.
        # 
        # You can invoke the [DescribeRegions](https://help.aliyun.com/document_detail/36063.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The client token that is used to ensure the idempotence of the request.
        # 
        # Make sure that the client token is unique across different requests. The token can be up to 64 ASCII characters in length.
        self.token = token
        # The instance ID of the cross-account VBR instance.
        # 
        # This parameter is required.
        self.vbr_id = vbr_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.order_mode is not None:
            result['OrderMode'] = self.order_mode

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.token is not None:
            result['Token'] = self.token

        if self.vbr_id is not None:
            result['VbrId'] = self.vbr_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('OrderMode') is not None:
            self.order_mode = m.get('OrderMode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        if m.get('VbrId') is not None:
            self.vbr_id = m.get('VbrId')

        return self

