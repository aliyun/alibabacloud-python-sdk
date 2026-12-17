# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class InitSasPostPaidAsyncRequest(DaraModel):
    def __init__(
        self,
        auto_bind: int = None,
        auto_close_switch: int = None,
        instances: List[main_models.InitSasPostPaidAsyncRequestInstances] = None,
        is_trial: bool = None,
    ):
        # The method for automatically binding protection to new assets. Valid values:
        # - **0**: Do not bind.
        # - **1**: Bind only for the free edition.
        # - **2**: Bind for both free and paid editions.
        self.auto_bind = auto_bind
        # Specifies whether to automatically disable the service when the trial plan expires. A value of 1 indicates that the feature is enabled. A value of 0 indicates that the feature is disabled. Default value: 1.
        self.auto_close_switch = auto_close_switch
        # The list of asset instances.
        self.instances = instances
        # Specifies whether to activate the service as a trial. Valid values:
        # - **true**: Trial.
        # - **false**: Official activation.
        self.is_trial = is_trial

    def validate(self):
        if self.instances:
            for v1 in self.instances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_bind is not None:
            result['AutoBind'] = self.auto_bind

        if self.auto_close_switch is not None:
            result['AutoCloseSwitch'] = self.auto_close_switch

        result['Instances'] = []
        if self.instances is not None:
            for k1 in self.instances:
                result['Instances'].append(k1.to_map() if k1 else None)

        if self.is_trial is not None:
            result['IsTrial'] = self.is_trial

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoBind') is not None:
            self.auto_bind = m.get('AutoBind')

        if m.get('AutoCloseSwitch') is not None:
            self.auto_close_switch = m.get('AutoCloseSwitch')

        self.instances = []
        if m.get('Instances') is not None:
            for k1 in m.get('Instances'):
                temp_model = main_models.InitSasPostPaidAsyncRequestInstances()
                self.instances.append(temp_model.from_map(k1))

        if m.get('IsTrial') is not None:
            self.is_trial = m.get('IsTrial')

        return self

class InitSasPostPaidAsyncRequestInstances(DaraModel):
    def __init__(
        self,
        cores: int = None,
        instance_id: str = None,
        region_id: str = None,
        uuid: str = None,
    ):
        # The number of CPU cores of the asset.
        self.cores = cores
        # The ID of the ECS instance.
        self.instance_id = instance_id
        # The region ID of the asset instance.
        self.region_id = region_id
        # The UUID of the asset instance, which is the UUID of the Server Guard agent.
        # > You can call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to retrieve this parameter.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cores is not None:
            result['Cores'] = self.cores

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cores') is not None:
            self.cores = m.get('Cores')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

