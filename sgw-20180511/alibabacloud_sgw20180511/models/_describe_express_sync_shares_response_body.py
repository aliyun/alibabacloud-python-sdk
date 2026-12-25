# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeExpressSyncSharesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        shares: main_models.DescribeExpressSyncSharesResponseBodyShares = None,
        success: bool = None,
    ):
        # The status code. A status code of 200 indicates that the request was successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        self.shares = shares
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        if self.shares:
            self.shares.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.shares is not None:
            result['Shares'] = self.shares.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Shares') is not None:
            temp_model = main_models.DescribeExpressSyncSharesResponseBodyShares()
            self.shares = temp_model.from_map(m.get('Shares'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeExpressSyncSharesResponseBodyShares(DaraModel):
    def __init__(
        self,
        share: List[main_models.DescribeExpressSyncSharesResponseBodySharesShare] = None,
    ):
        self.share = share

    def validate(self):
        if self.share:
            for v1 in self.share:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Share'] = []
        if self.share is not None:
            for k1 in self.share:
                result['Share'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.share = []
        if m.get('Share') is not None:
            for k1 in m.get('Share'):
                temp_model = main_models.DescribeExpressSyncSharesResponseBodySharesShare()
                self.share.append(temp_model.from_map(k1))

        return self

class DescribeExpressSyncSharesResponseBodySharesShare(DaraModel):
    def __init__(
        self,
        express_sync_id: str = None,
        express_sync_state: str = None,
        gateway_id: str = None,
        gateway_name: str = None,
        gateway_region: str = None,
        mns_queue: str = None,
        share_name: str = None,
        storage_bundle_id: str = None,
        sync_progress: int = None,
    ):
        self.express_sync_id = express_sync_id
        self.express_sync_state = express_sync_state
        self.gateway_id = gateway_id
        self.gateway_name = gateway_name
        self.gateway_region = gateway_region
        self.mns_queue = mns_queue
        self.share_name = share_name
        self.storage_bundle_id = storage_bundle_id
        self.sync_progress = sync_progress

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.express_sync_id is not None:
            result['ExpressSyncId'] = self.express_sync_id

        if self.express_sync_state is not None:
            result['ExpressSyncState'] = self.express_sync_state

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_name is not None:
            result['GatewayName'] = self.gateway_name

        if self.gateway_region is not None:
            result['GatewayRegion'] = self.gateway_region

        if self.mns_queue is not None:
            result['MnsQueue'] = self.mns_queue

        if self.share_name is not None:
            result['ShareName'] = self.share_name

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        if self.sync_progress is not None:
            result['SyncProgress'] = self.sync_progress

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpressSyncId') is not None:
            self.express_sync_id = m.get('ExpressSyncId')

        if m.get('ExpressSyncState') is not None:
            self.express_sync_state = m.get('ExpressSyncState')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayName') is not None:
            self.gateway_name = m.get('GatewayName')

        if m.get('GatewayRegion') is not None:
            self.gateway_region = m.get('GatewayRegion')

        if m.get('MnsQueue') is not None:
            self.mns_queue = m.get('MnsQueue')

        if m.get('ShareName') is not None:
            self.share_name = m.get('ShareName')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        if m.get('SyncProgress') is not None:
            self.sync_progress = m.get('SyncProgress')

        return self

