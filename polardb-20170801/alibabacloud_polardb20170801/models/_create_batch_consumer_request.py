# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateBatchConsumerRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        consumer_group_id: str = None,
        count: int = None,
        credit_token: str = None,
        description: str = None,
        gw_cluster_id: str = None,
        region_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request and prevent duplicate submissions. You can generate the value on the client side. The value must be unique across different requests, case-sensitive, and up to 64 ASCII characters in length.
        self.client_token = client_token
        # The ID of the consumer group. The default auto-selection logic is currently inactive. You must call DescribeConsumerGroups by specifying GwClusterId and RegionId to obtain the ID and explicitly pass it in the request.
        self.consumer_group_id = consumer_group_id
        # The number of user API keys.
        self.count = count
        # The redemption credential. The standard path does not support omitting this parameter. You must first call CreateGwConsumerOrder to obtain a CreditToken and then pass it in the request.
        self.credit_token = credit_token
        # The description prefix of the consumer.
        self.description = description
        # The gateway instance ID.
        # 
        # This parameter is required.
        self.gw_cluster_id = gw_cluster_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.consumer_group_id is not None:
            result['ConsumerGroupId'] = self.consumer_group_id

        if self.count is not None:
            result['Count'] = self.count

        if self.credit_token is not None:
            result['CreditToken'] = self.credit_token

        if self.description is not None:
            result['Description'] = self.description

        if self.gw_cluster_id is not None:
            result['GwClusterId'] = self.gw_cluster_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConsumerGroupId') is not None:
            self.consumer_group_id = m.get('ConsumerGroupId')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CreditToken') is not None:
            self.credit_token = m.get('CreditToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GwClusterId') is not None:
            self.gw_cluster_id = m.get('GwClusterId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

