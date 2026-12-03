# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReversedEnableReplicationRequest(DaraModel):
    def __init__(
        self,
        app_consistent_point_policy: str = None,
        crash_consistent_point_policy: str = None,
        recovery_network: str = None,
        replication_compute_resource: str = None,
        replication_datastore: str = None,
        replication_dns: str = None,
        replication_gateway: str = None,
        replication_infrastructure_id: str = None,
        replication_ip_address: str = None,
        replication_location: str = None,
        replication_net_mask: str = None,
        replication_network: str = None,
        replication_use_dhcp: bool = None,
        replication_use_original_instance: bool = None,
        security_token: str = None,
        server_id: str = None,
        shadow_instance_type: str = None,
    ):
        # -
        self.app_consistent_point_policy = app_consistent_point_policy
        # -
        self.crash_consistent_point_policy = crash_consistent_point_policy
        # VSwitch ID of the recovery network for reverse replication.
        self.recovery_network = recovery_network
        # -
        self.replication_compute_resource = replication_compute_resource
        # -
        self.replication_datastore = replication_datastore
        # -
        self.replication_dns = replication_dns
        # -
        self.replication_gateway = replication_gateway
        # Target site infrastructure ID.
        self.replication_infrastructure_id = replication_infrastructure_id
        # -
        self.replication_ip_address = replication_ip_address
        # -
        self.replication_location = replication_location
        # -
        self.replication_net_mask = replication_net_mask
        # VSwitch ID of the replication network for reverse replication.
        self.replication_network = replication_network
        # -
        self.replication_use_dhcp = replication_use_dhcp
        # Use the source instance for reverse replication.
        self.replication_use_original_instance = replication_use_original_instance
        self.security_token = security_token
        # Protected server ID.
        self.server_id = server_id
        # -
        self.shadow_instance_type = shadow_instance_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_consistent_point_policy is not None:
            result['AppConsistentPointPolicy'] = self.app_consistent_point_policy

        if self.crash_consistent_point_policy is not None:
            result['CrashConsistentPointPolicy'] = self.crash_consistent_point_policy

        if self.recovery_network is not None:
            result['RecoveryNetwork'] = self.recovery_network

        if self.replication_compute_resource is not None:
            result['ReplicationComputeResource'] = self.replication_compute_resource

        if self.replication_datastore is not None:
            result['ReplicationDatastore'] = self.replication_datastore

        if self.replication_dns is not None:
            result['ReplicationDns'] = self.replication_dns

        if self.replication_gateway is not None:
            result['ReplicationGateway'] = self.replication_gateway

        if self.replication_infrastructure_id is not None:
            result['ReplicationInfrastructureId'] = self.replication_infrastructure_id

        if self.replication_ip_address is not None:
            result['ReplicationIpAddress'] = self.replication_ip_address

        if self.replication_location is not None:
            result['ReplicationLocation'] = self.replication_location

        if self.replication_net_mask is not None:
            result['ReplicationNetMask'] = self.replication_net_mask

        if self.replication_network is not None:
            result['ReplicationNetwork'] = self.replication_network

        if self.replication_use_dhcp is not None:
            result['ReplicationUseDhcp'] = self.replication_use_dhcp

        if self.replication_use_original_instance is not None:
            result['ReplicationUseOriginalInstance'] = self.replication_use_original_instance

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.shadow_instance_type is not None:
            result['ShadowInstanceType'] = self.shadow_instance_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppConsistentPointPolicy') is not None:
            self.app_consistent_point_policy = m.get('AppConsistentPointPolicy')

        if m.get('CrashConsistentPointPolicy') is not None:
            self.crash_consistent_point_policy = m.get('CrashConsistentPointPolicy')

        if m.get('RecoveryNetwork') is not None:
            self.recovery_network = m.get('RecoveryNetwork')

        if m.get('ReplicationComputeResource') is not None:
            self.replication_compute_resource = m.get('ReplicationComputeResource')

        if m.get('ReplicationDatastore') is not None:
            self.replication_datastore = m.get('ReplicationDatastore')

        if m.get('ReplicationDns') is not None:
            self.replication_dns = m.get('ReplicationDns')

        if m.get('ReplicationGateway') is not None:
            self.replication_gateway = m.get('ReplicationGateway')

        if m.get('ReplicationInfrastructureId') is not None:
            self.replication_infrastructure_id = m.get('ReplicationInfrastructureId')

        if m.get('ReplicationIpAddress') is not None:
            self.replication_ip_address = m.get('ReplicationIpAddress')

        if m.get('ReplicationLocation') is not None:
            self.replication_location = m.get('ReplicationLocation')

        if m.get('ReplicationNetMask') is not None:
            self.replication_net_mask = m.get('ReplicationNetMask')

        if m.get('ReplicationNetwork') is not None:
            self.replication_network = m.get('ReplicationNetwork')

        if m.get('ReplicationUseDhcp') is not None:
            self.replication_use_dhcp = m.get('ReplicationUseDhcp')

        if m.get('ReplicationUseOriginalInstance') is not None:
            self.replication_use_original_instance = m.get('ReplicationUseOriginalInstance')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('ShadowInstanceType') is not None:
            self.shadow_instance_type = m.get('ShadowInstanceType')

        return self

