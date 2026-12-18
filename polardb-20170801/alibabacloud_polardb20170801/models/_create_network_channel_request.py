# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateNetworkChannelRequest(DaraModel):
    def __init__(
        self,
        channel_name: str = None,
        client_token: str = None,
        dbcluster_id: str = None,
        endpoint_id: str = None,
        notes: str = None,
        owner_account: str = None,
        owner_id: int = None,
        rebuild_if_exists: bool = None,
        region_id: str = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        security_group_id: str = None,
        target_dbcluster_id: str = None,
        target_ip: str = None,
        target_port: str = None,
        vpc_id: str = None,
    ):
        # The name of the network channel. The name can contain lowercase letters, digits, and underscores (_). It must start and end with a letter or a digit, and can be up to 64 characters in length.
        # 
        # This parameter is required.
        self.channel_name = channel_name
        # The client token that is used to ensure the idempotence of the request and prevent duplicate submissions. You can generate the token on the client side. The token must be unique across different requests and is case-sensitive. The token can contain up to 64 ASCII characters.
        self.client_token = client_token
        # The name of the source instance.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The managed reverse endpoint. This parameter is used only in reverse access scenarios for self-managed ECS instances.
        self.endpoint_id = endpoint_id
        # The description.
        self.notes = notes
        self.owner_account = owner_account
        self.owner_id = owner_id
        # Specifies whether to rebuild an existing channel in place if a channel with the same name already exists. Default value: false. If a channel with the same name already exists and this parameter is set to false, the InvalidChannelName.Existed error is returned. If this parameter is set to true, the existing channel is rebuilt in place. The rebuild retains the existing type and destination configurations of the channel, and no destination-related parameters are accepted.
        self.rebuild_if_exists = rebuild_if_exists
        # The region ID.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The security group that is associated when the first reverse endpoint is created in the VPC.
        self.security_group_id = security_group_id
        # The name of the target instance.
        self.target_dbcluster_id = target_dbcluster_id
        # The IP address of the target instance.
        self.target_ip = target_ip
        # The port of the target instance.
        self.target_port = target_port
        # The ID of the VPC to which the endpoint belongs.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_name is not None:
            result['ChannelName'] = self.channel_name

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        if self.notes is not None:
            result['Notes'] = self.notes

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.rebuild_if_exists is not None:
            result['RebuildIfExists'] = self.rebuild_if_exists

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.target_dbcluster_id is not None:
            result['TargetDBClusterId'] = self.target_dbcluster_id

        if self.target_ip is not None:
            result['TargetIp'] = self.target_ip

        if self.target_port is not None:
            result['TargetPort'] = self.target_port

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelName') is not None:
            self.channel_name = m.get('ChannelName')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        if m.get('Notes') is not None:
            self.notes = m.get('Notes')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RebuildIfExists') is not None:
            self.rebuild_if_exists = m.get('RebuildIfExists')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('TargetDBClusterId') is not None:
            self.target_dbcluster_id = m.get('TargetDBClusterId')

        if m.get('TargetIp') is not None:
            self.target_ip = m.get('TargetIp')

        if m.get('TargetPort') is not None:
            self.target_port = m.get('TargetPort')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

