# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnableReplicationRequest(DaraModel):
    def __init__(
        self,
        crash_consistent_point_policy: str = None,
        recovery_network: str = None,
        replication_network: str = None,
        replication_use_essd: bool = None,
        replication_use_ssd: bool = None,
        server_id: str = None,
    ):
        # The recovery point policy.
        self.crash_consistent_point_policy = crash_consistent_point_policy
        # The ID of the vSwitch for the recovery network.
        self.recovery_network = recovery_network
        # The ID of the vSwitch for the replication network.
        self.replication_network = replication_network
        # Specifies whether the replica instance uses an ESSD.
        self.replication_use_essd = replication_use_essd
        # Specifies whether the replication instance uses standard SSDs.
        self.replication_use_ssd = replication_use_ssd
        # The ID of the protected server.
        self.server_id = server_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.crash_consistent_point_policy is not None:
            result['CrashConsistentPointPolicy'] = self.crash_consistent_point_policy

        if self.recovery_network is not None:
            result['RecoveryNetwork'] = self.recovery_network

        if self.replication_network is not None:
            result['ReplicationNetwork'] = self.replication_network

        if self.replication_use_essd is not None:
            result['ReplicationUseEssd'] = self.replication_use_essd

        if self.replication_use_ssd is not None:
            result['ReplicationUseSsd'] = self.replication_use_ssd

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CrashConsistentPointPolicy') is not None:
            self.crash_consistent_point_policy = m.get('CrashConsistentPointPolicy')

        if m.get('RecoveryNetwork') is not None:
            self.recovery_network = m.get('RecoveryNetwork')

        if m.get('ReplicationNetwork') is not None:
            self.replication_network = m.get('ReplicationNetwork')

        if m.get('ReplicationUseEssd') is not None:
            self.replication_use_essd = m.get('ReplicationUseEssd')

        if m.get('ReplicationUseSsd') is not None:
            self.replication_use_ssd = m.get('ReplicationUseSsd')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        return self

