# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyFEClusterRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        feclass_code: str = None,
        fecluster_id: str = None,
        fenode_count: str = None,
        product: str = None,
        region_id: str = None,
    ):
        # The instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The specifications of the FE cluster. Valid values:
        # 
        # - selectdb_fe.xlarge16: 4 cores and 16 GB.
        # 
        # - selectdb_fe.2xlarge16: 8 cores and 32 GB.
        # 
        # - selectdb_fe.4xlarge16: 16 cores and 64 GB.
        # 
        # - selectdb_fe.8xlarge16: 32 cores and 128 GB.
        self.feclass_code = feclass_code
        # The FE cluster ID. Default value: {instance ID}-fe.
        # 
        # This parameter is required.
        self.fecluster_id = fecluster_id
        # The number of nodes in the FE cluster. The value must be an odd number. Valid values for locally redundant instances: 1 to 11. Valid values for zone-redundant instances: 3 to 11.
        self.fenode_count = fenode_count
        # The product ID. Default value: selectdb.
        self.product = product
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
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.feclass_code is not None:
            result['FEClassCode'] = self.feclass_code

        if self.fecluster_id is not None:
            result['FEClusterId'] = self.fecluster_id

        if self.fenode_count is not None:
            result['FENodeCount'] = self.fenode_count

        if self.product is not None:
            result['Product'] = self.product

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('FEClassCode') is not None:
            self.feclass_code = m.get('FEClassCode')

        if m.get('FEClusterId') is not None:
            self.fecluster_id = m.get('FEClusterId')

        if m.get('FENodeCount') is not None:
            self.fenode_count = m.get('FENodeCount')

        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

