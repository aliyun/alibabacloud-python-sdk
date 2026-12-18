# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dts20200101 import models as main_models
from darabonba.model import DaraModel

class SwitchSynchronizationEndpointRequest(DaraModel):
    def __init__(
        self,
        endpoint: main_models.SwitchSynchronizationEndpointRequestEndpoint = None,
        source_endpoint: main_models.SwitchSynchronizationEndpointRequestSourceEndpoint = None,
        account_id: str = None,
        owner_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        synchronization_direction: str = None,
        synchronization_job_id: str = None,
    ):
        self.endpoint = endpoint
        self.source_endpoint = source_endpoint
        # The Alibaba Cloud account ID. You do not need to specify this parameter because it will be deprecated.
        self.account_id = account_id
        self.owner_id = owner_id
        # The region ID. Specify this parameter to indicate the region where the instance resides. For more information, see [Supported regions](https://help.aliyun.com/document_detail/141033.html).
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The synchronization direction. Valid values:
        # - **Forward**: forward.
        # - **Reverse**: reverse.
        # 
        # > Default value: **Forward**. The value **Reverse** takes effect only when the synchronization topology of the data synchronization instance is two-way synchronization.
        self.synchronization_direction = synchronization_direction
        # Instance ID of the data synchronization instance. You can call the DescribeSynchronizationJobs operation to query instance ID.
        # 
        # This parameter is required.
        self.synchronization_job_id = synchronization_job_id

    def validate(self):
        if self.endpoint:
            self.endpoint.validate()
        if self.source_endpoint:
            self.source_endpoint.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint.to_map()

        if self.source_endpoint is not None:
            result['SourceEndpoint'] = self.source_endpoint.to_map()

        if self.account_id is not None:
            result['AccountId'] = self.account_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.synchronization_direction is not None:
            result['SynchronizationDirection'] = self.synchronization_direction

        if self.synchronization_job_id is not None:
            result['SynchronizationJobId'] = self.synchronization_job_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Endpoint') is not None:
            temp_model = main_models.SwitchSynchronizationEndpointRequestEndpoint()
            self.endpoint = temp_model.from_map(m.get('Endpoint'))

        if m.get('SourceEndpoint') is not None:
            temp_model = main_models.SwitchSynchronizationEndpointRequestSourceEndpoint()
            self.source_endpoint = temp_model.from_map(m.get('SourceEndpoint'))

        if m.get('AccountId') is not None:
            self.account_id = m.get('AccountId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SynchronizationDirection') is not None:
            self.synchronization_direction = m.get('SynchronizationDirection')

        if m.get('SynchronizationJobId') is not None:
            self.synchronization_job_id = m.get('SynchronizationJobId')

        return self

class SwitchSynchronizationEndpointRequestSourceEndpoint(DaraModel):
    def __init__(
        self,
        owner_id: str = None,
        role: str = None,
    ):
        # If the source and destination instances belong to different Alibaba Cloud accounts, you must specify this parameter to indicate the ID of the Alibaba Cloud account to which the source instance belongs.
        self.owner_id = owner_id
        # If the source and destination instances belong to different Alibaba Cloud accounts, you must specify this parameter to specify the authorization role of the source instance. This way, the Alibaba Cloud account to which the destination instance belongs can access the information about the source instance.
        # > For more information about the permissions required by the role and how to grant the permissions, see [How to configure RAM authorization for data migration or synchronization across Alibaba Cloud accounts](https://help.aliyun.com/document_detail/48468.html).
        self.role = role

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.owner_id is not None:
            result['OwnerID'] = self.owner_id

        if self.role is not None:
            result['Role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OwnerID') is not None:
            self.owner_id = m.get('OwnerID')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        return self

class SwitchSynchronizationEndpointRequestEndpoint(DaraModel):
    def __init__(
        self,
        ip: str = None,
        instance_id: str = None,
        instance_type: str = None,
        port: str = None,
        type: str = None,
    ):
        # The IP address of the new database.
        # > This parameter is required and available only when **Endpoint.InstanceType** is set to **Express**.
        self.ip = ip
        # The ID of the ECS instance or virtual private cloud (VPC).
        # > - If **Endpoint.InstanceType** is set to **ECS**, specify the ID of the ECS instance.
        # - If **Endpoint.InstanceType** is set to **Express**, specify the ID of the VPC.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The type of the instance on which the new database is deployed. Valid values:
        # 
        # - **LocalInstance**: a self-managed database with a public IP address.
        # - **ECS**: a self-managed database hosted on an ECS instance.
        # - **Express**: a self-managed database connected over an Express Connect circuit.
        # 
        # This parameter is required.
        self.instance_type = instance_type
        # The port that is used to access the new database.
        # 
        # This parameter is required.
        self.port = port
        # The instance whose connection information is to be changed. Valid values:
        # 
        # - **Source**: the source instance.
        # - **Destination**: the destination instance.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip is not None:
            result['IP'] = self.ip

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.port is not None:
            result['Port'] = self.port

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IP') is not None:
            self.ip = m.get('IP')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

