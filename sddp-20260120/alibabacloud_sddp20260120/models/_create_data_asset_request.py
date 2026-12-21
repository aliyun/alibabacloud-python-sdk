# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sddp20260120 import models as main_models
from darabonba.model import DaraModel

class CreateDataAssetRequest(DaraModel):
    def __init__(
        self,
        data_asset_list: List[main_models.CreateDataAssetRequestDataAssetList] = None,
        lang: str = None,
    ):
        # The list of data assets to be authorized. The list must contain at least one item. Each item must provide `InstanceId` and specify the asset type by using `ProductCode` or `ProductId`.
        self.data_asset_list = data_asset_list
        # The language code used in the request. Example for Simplified Chinese: `zh_cn`.
        self.lang = lang

    def validate(self):
        if self.data_asset_list:
            for v1 in self.data_asset_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DataAssetList'] = []
        if self.data_asset_list is not None:
            for k1 in self.data_asset_list:
                result['DataAssetList'].append(k1.to_map() if k1 else None)

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_asset_list = []
        if m.get('DataAssetList') is not None:
            for k1 in m.get('DataAssetList'):
                temp_model = main_models.CreateDataAssetRequestDataAssetList()
                self.data_asset_list.append(temp_model.from_map(k1))

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self



class CreateDataAssetRequestDataAssetList(DaraModel):
    def __init__(
        self,
        audit_status: str = None,
        config_risk_status: str = None,
        db_names: str = None,
        ddr_status: str = None,
        engine_type: str = None,
        identify_status: str = None,
        increment_db_auto_auth: bool = None,
        instance_id: str = None,
        instantly_scan: bool = None,
        password: str = None,
        port: int = None,
        product_code: str = None,
        product_id: int = None,
        user_name: str = None,
    ):
        # Specifies whether to enable data auditing. This parameter applies only to assets that support data auditing. Valid values:
        # 
        # - `Enable`: enables data auditing.
        # - `Disable`: disables data auditing.
        # 
        # Omit this field if you do not need to configure this feature.
        self.audit_status = audit_status
        # Specifies whether to enable configuration risk detection. This parameter applies only to assets that support configuration risk detection. Valid values:
        # 
        # - `Enable`: enables configuration risk detection.
        # - `Disable`: disables configuration risk detection.
        # 
        # Omit this field if you do not need to configure this feature.
        self.config_risk_status = config_risk_status
        # The names of the databases involved in this authorization. Separate multiple names with commas (,). This parameter is required when you enable sensitive data detection for assets that require manual database specification.
        self.db_names = db_names
        # Specifies whether to enable data detection and response (DDR). This parameter applies only to assets that support DDR. Valid values:
        # 
        # - `Enable`: enables data detection and response.
        # - `Disable`: disables data detection and response.
        # 
        # Omit this field if you do not need to configure this feature.
        self.ddr_status = ddr_status
        # The engine type of the destination database.
        # 
        # - For a self-managed database on ECS (`ProductCode=SelfDB` or `ProductId=6`), specify both `EngineType` and `Port` when you grant authorization for the database. For self-managed database detection, you can specify `MySQL`, `SQLServer`, `PostgreSQL`, or `Oracle` based on the actual engine.
        # - For an ApsaraDB instance, this parameter can be omitted if the engine type is included in the synchronized instance metadata. If you manually enable sensitive data detection and the engine type cannot be obtained from the asset metadata, specify the actual engine, such as `MongoDB`.
        # - For assets such as OSS that do not require database connections, this parameter is not required.
        self.engine_type = engine_type
        # Specifies whether to enable sensitive data detection. Valid values:
        # 
        # - `Enable`: enables sensitive data detection.
        # - `Disable`: disables sensitive data detection.
        # 
        # Omit this field if you do not need to configure this feature.
        self.identify_status = identify_status
        # Specifies whether to automatically enable sensitive data detection for databases that are subsequently added to the instance. This parameter applies only to database instances that support automatic authorization. Valid values:
        # 
        # - `true`: automatically authorizes newly added databases.
        # - `false`: disables automatic authorization for newly added databases.
        self.increment_db_auto_auth = increment_db_auto_auth
        # The identifier of the asset in the source product. This parameter is required. For example, specify the bucket name for OSS, the project name for MaxCompute, and the instance ID for RDS.
        self.instance_id = instance_id
        # Specifies whether to initiate a scan immediately after sensitive data detection is enabled. Valid values:
        # 
        # - `true`: initiates a scan immediately.
        # - `false`: does not initiate an immediate scan for this authorization.
        self.instantly_scan = instantly_scan
        # The password of the database account used when you manually authorize sensitive data detection. This parameter is usually specified together with `UserName`. This parameter can be omitted if existing authorization credentials meet the reuse conditions. The example value is fictitious.
        self.password = password
        # The actual listening port of the destination database.
        # 
        # - For a self-managed database on ECS (`ProductCode=SelfDB` or `ProductId=6`), specify both `Port` and `EngineType` to locate the destination database under the instance when you grant authorization for the database. For example, if MySQL listens on port `3306`, specify `3306`.
        # - For an ApsaraDB instance, this parameter can be omitted if the port is included in the synchronized instance metadata. If you manually enable sensitive data detection and synchronization has not been performed for the specified database or the service cannot obtain the port, you must specify the actual port. For OceanBase, the connection port is obtained by tenant and can be omitted.
        # - For assets such as OSS that do not require database connections, this parameter is not required.
        self.port = port
        # The code of the product to which the data asset belongs. This parameter is required if `ProductId` is not specified. Common valid values include `ODPS` (MaxCompute), `OSS`, `ADS` (AnalyticDB for MySQL), `OTS` (Tablestore), `RDS`, `SelfDB` (self-managed database on ECS), `DRDS` (PolarDB-X), `POLARDB`, `GPDB` (AnalyticDB for PostgreSQL), `OB` (OceanBase), `MongoDB`, `Redis`, `PolarDBX2` (PolarDB-X 2.0), `SLS`, `CPFS`, `Lindorm`, and `NAS`. The features that can be enabled depend on the asset type.
        self.product_code = product_code
        # The numeric ID of the product to which the data asset belongs. If both `ProductCode` and `ProductId` are specified, `ProductId` takes precedence. Common valid values and their mappings are as follows:
        # 
        # - `1` (`ODPS`), `2` (`OSS`), `3` (`ADS`), `4` (`OTS`), `5` (`RDS`), and `6` (`SelfDB`).
        # - `7` (`DRDS`), `8` (`POLARDB`), `9` (`GPDB`), `10` (`OB`), and `11` (`MongoDB`).
        # - `25` (`Redis`), `27` (`PolarDBX2`), `28` (`SLS`), `29` (`CPFS`), `30` (`Lindorm`), and `32` (`NAS`).
        self.product_id = product_id
        # The database account used when you manually authorize sensitive data detection. This parameter is usually specified together with `Password`. This parameter can be omitted for assets that support one-click authorization and use automatic connections.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_status is not None:
            result['AuditStatus'] = self.audit_status

        if self.config_risk_status is not None:
            result['ConfigRiskStatus'] = self.config_risk_status

        if self.db_names is not None:
            result['DbNames'] = self.db_names

        if self.ddr_status is not None:
            result['DdrStatus'] = self.ddr_status

        if self.engine_type is not None:
            result['EngineType'] = self.engine_type

        if self.identify_status is not None:
            result['IdentifyStatus'] = self.identify_status

        if self.increment_db_auto_auth is not None:
            result['IncrementDbAutoAuth'] = self.increment_db_auto_auth

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instantly_scan is not None:
            result['InstantlyScan'] = self.instantly_scan

        if self.password is not None:
            result['Password'] = self.password

        if self.port is not None:
            result['Port'] = self.port

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditStatus') is not None:
            self.audit_status = m.get('AuditStatus')

        if m.get('ConfigRiskStatus') is not None:
            self.config_risk_status = m.get('ConfigRiskStatus')

        if m.get('DbNames') is not None:
            self.db_names = m.get('DbNames')

        if m.get('DdrStatus') is not None:
            self.ddr_status = m.get('DdrStatus')

        if m.get('EngineType') is not None:
            self.engine_type = m.get('EngineType')

        if m.get('IdentifyStatus') is not None:
            self.identify_status = m.get('IdentifyStatus')

        if m.get('IncrementDbAutoAuth') is not None:
            self.increment_db_auto_auth = m.get('IncrementDbAutoAuth')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstantlyScan') is not None:
            self.instantly_scan = m.get('InstantlyScan')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

