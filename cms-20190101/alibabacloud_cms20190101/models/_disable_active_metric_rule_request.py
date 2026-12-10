# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DisableActiveMetricRuleRequest(DaraModel):
    def __init__(
        self,
        product: str = None,
        region_id: str = None,
    ):
        # The name of the Alibaba Cloud service that supports one-click alert rules. Valid values:
        # 
        # * ecs: cloud server.
        # * rds: ApsaraDB RDS.
        # * slb: load balancing.
        # * redis_standard: open-source Redis standard architecture.
        # * redis_sharding: open-source Redis cluster architecture.
        # * redis_splitrw: open-source Redis read/write splitting architecture.
        # * mongodb: ApsaraDB for MongoDB (replica set).
        # * mongodb_sharding: ApsaraDB for MongoDB (sharded cluster).
        # * hbase: ApsaraDB for HBase.
        # * elasticsearch: Elasticsearch.
        # * opensearch: OpenSearch.
        # 
        # This parameter is required.
        self.product = product
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.product is not None:
            result['Product'] = self.product

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

