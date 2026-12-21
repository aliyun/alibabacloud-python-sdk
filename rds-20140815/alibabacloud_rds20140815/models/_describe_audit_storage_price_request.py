# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAuditStoragePriceRequest(DaraModel):
    def __init__(
        self,
        assumed_storage_gb: float = None,
        commodity_code: str = None,
        dbinstance_id: str = None,
        estimate_hours: int = None,
    ):
        # The assumed storage capacity used for estimation, in GB. 1 GB equals 2^30 bytes. Valid values: 0 to 1000000000, with up to 9 decimal places. If this parameter is not specified, the latest billable usage sample is used. If no sample is available, no estimated amount is returned.
        self.assumed_storage_gb = assumed_storage_gb
        # The commodity code of the ApsaraDB RDS instance to be purchased. This parameter and DBInstanceId are mutually exclusive. For the China site, supported values include rds, bards, rords, rds_rordspre_public_cn, and rds_serverless_public_cn. For the international site, the corresponding _intl commodities are supported. Use the actual commodity from the buy page. The account site is determined by the gateway identity.
        self.commodity_code = commodity_code
        # The ID of the instance. The instance must be an ApsaraDB RDS for MySQL instance that is owned by or authorized for the current caller. The region is determined by the access domain name. Example: rm-example.
        self.dbinstance_id = dbinstance_id
        # The estimation duration, in hours. Valid values: 1 to 8760. Default value: 24. This parameter specifies the estimation interval assuming constant capacity, not the actual billing cycle.
        self.estimate_hours = estimate_hours

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assumed_storage_gb is not None:
            result['AssumedStorageGB'] = self.assumed_storage_gb

        if self.commodity_code is not None:
            result['CommodityCode'] = self.commodity_code

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.estimate_hours is not None:
            result['EstimateHours'] = self.estimate_hours

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssumedStorageGB') is not None:
            self.assumed_storage_gb = m.get('AssumedStorageGB')

        if m.get('CommodityCode') is not None:
            self.commodity_code = m.get('CommodityCode')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('EstimateHours') is not None:
            self.estimate_hours = m.get('EstimateHours')

        return self

