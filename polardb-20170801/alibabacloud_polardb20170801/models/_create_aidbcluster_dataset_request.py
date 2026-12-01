# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAIDBClusterDatasetRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        dataset_name: str = None,
        dataset_type: str = None,
        import_mode: str = None,
        owner_account: str = None,
        owner_id: int = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        train_mode: str = None,
    ):
        # The ID of the AI database cluster. The cluster must have DBType set to polardb_ai. This parameter is required. If this parameter is not provided, the service returns InvalidDBClusterId.Malformed (404).
        self.dbcluster_id = dbcluster_id
        # The name of the dataset.
        self.dataset_name = dataset_name
        # The dataset type. Valid values:
        # * **train**: training dataset
        # * **eval**: evaluation dataset
        self.dataset_type = dataset_type
        # The import method. Valid values:
        # * **LocalImport**: local import
        self.import_mode = import_mode
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The region ID.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The training mode for the dataset. Dataset formats vary based on the mode. Valid values:
        # * **sft**: supervised fine-tuning, dedicated to training datasets
        # * **grpo**: reinforcement learning optimization, dedicated to training datasets
        # * **text**: text generation, dedicated to validation datasets
        self.train_mode = train_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dataset_name is not None:
            result['DatasetName'] = self.dataset_name

        if self.dataset_type is not None:
            result['DatasetType'] = self.dataset_type

        if self.import_mode is not None:
            result['ImportMode'] = self.import_mode

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.train_mode is not None:
            result['TrainMode'] = self.train_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DatasetName') is not None:
            self.dataset_name = m.get('DatasetName')

        if m.get('DatasetType') is not None:
            self.dataset_type = m.get('DatasetType')

        if m.get('ImportMode') is not None:
            self.import_mode = m.get('ImportMode')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('TrainMode') is not None:
            self.train_mode = m.get('TrainMode')

        return self

