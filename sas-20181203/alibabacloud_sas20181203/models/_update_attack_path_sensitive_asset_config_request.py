# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class UpdateAttackPathSensitiveAssetConfigRequest(DaraModel):
    def __init__(
        self,
        attack_path_asset_list: List[main_models.UpdateAttackPathSensitiveAssetConfigRequestAttackPathAssetList] = None,
        attack_path_sensitive_asset_config_id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The list of cloud service assets in the attack path.
        # 
        # This parameter is required.
        self.attack_path_asset_list = attack_path_asset_list
        # The ID of the sensitive asset configuration for the attack path.
        # 
        # This parameter is required.
        self.attack_path_sensitive_asset_config_id = attack_path_sensitive_asset_config_id
        # The ID of the member accounts in the resource folder (Alibaba Cloud accounts).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        if self.attack_path_asset_list:
            for v1 in self.attack_path_asset_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttackPathAssetList'] = []
        if self.attack_path_asset_list is not None:
            for k1 in self.attack_path_asset_list:
                result['AttackPathAssetList'].append(k1.to_map() if k1 else None)

        if self.attack_path_sensitive_asset_config_id is not None:
            result['AttackPathSensitiveAssetConfigId'] = self.attack_path_sensitive_asset_config_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attack_path_asset_list = []
        if m.get('AttackPathAssetList') is not None:
            for k1 in m.get('AttackPathAssetList'):
                temp_model = main_models.UpdateAttackPathSensitiveAssetConfigRequestAttackPathAssetList()
                self.attack_path_asset_list.append(temp_model.from_map(k1))

        if m.get('AttackPathSensitiveAssetConfigId') is not None:
            self.attack_path_sensitive_asset_config_id = m.get('AttackPathSensitiveAssetConfigId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

class UpdateAttackPathSensitiveAssetConfigRequestAttackPathAssetList(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        instance_id: str = None,
        region_id: str = None,
        vendor: int = None,
    ):
        # The subtype of the cloud service asset.
        # 
        # > You can call the [ListCloudAssetInstances](~~ListCloudAssetInstances~~) operation to query the subtype of the cloud service asset.
        # 
        # This parameter is required.
        self.asset_sub_type = asset_sub_type
        # The type of the cloud service asset.
        # 
        # > You can call the [ListCloudAssetInstances](~~ListCloudAssetInstances~~) operation to query the type of the cloud service asset.
        # 
        # This parameter is required.
        self.asset_type = asset_type
        # Instance ID of the cloud service asset instance.
        # 
        # > You can call the [ListCloudAssetInstances](~~ListCloudAssetInstances~~) operation to query instance ID of the cloud service asset instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region ID of the cloud service asset instance.
        # 
        # > You can call the [ListCloudAssetInstances](~~ListCloudAssetInstances~~) operation to query the region ID of the cloud service asset instance.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The vendor of the cloud service asset.
        # 
        # > You can call the [ListCloudAssetInstances](~~ListCloudAssetInstances~~) operation to query the vendor of the cloud service asset.
        # 
        # This parameter is required.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

