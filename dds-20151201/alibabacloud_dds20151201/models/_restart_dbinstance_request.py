# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RestartDBInstanceRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dbinstance_id: str = None,
        dry_run: bool = None,
        node_id: str = None,
        node_type: str = None,
        owner_account: str = None,
        owner_id: int = None,
        parallel_restart_mongos: bool = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        switch_mode: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request and prevent duplicate submissions. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # The instance ID. Before you invoke this operation, the instance must be in the Running state. You can invoke the DescribeDBInstanceAttribute operation and check the DBInstanceStatus field in the response to confirm the current state of the instance.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # Specifies whether to perform a dry run on the request. Valid values:
        # - true: performs a dry run without calling the operation. The system checks the request parameters, request format, service limits, and inventory. If the request fails the dry run, the corresponding error is returned. If the request passes the dry run, the DryRunOperation error code is returned.
        # - false: sends a normal request. If the request passes the check, the operation is directly performed. Default value: false.
        self.dry_run = dry_run
        # The ID of the shard or mongos node in the sharded cluster instance.
        # 
        # > If the instance is a sharded cluster instance and this parameter is not specified, the entire sharded cluster instance is restarted.
        self.node_id = node_id
        # The type of the node to be restarted in the sharded cluster instance. Valid values:
        # - **db**: shard node.
        # - **mongos**: mongos node.
        # - **cs**: Configserver node.
        self.node_type = node_type
        self.owner_account = owner_account
        self.owner_id = owner_id
        # Specifies whether to restart mongos nodes in parallel. This parameter takes effect only when multiple mongos nodes are restarted at a time.
        self.parallel_restart_mongos = parallel_restart_mongos
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The time when the instance is restarted. Valid values:
        # - 0: restarts the instance immediately.
        # - 1: restarts the instance within the O&M window.
        self.switch_mode = switch_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.parallel_restart_mongos is not None:
            result['ParallelRestartMongos'] = self.parallel_restart_mongos

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.switch_mode is not None:
            result['SwitchMode'] = self.switch_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ParallelRestartMongos') is not None:
            self.parallel_restart_mongos = m.get('ParallelRestartMongos')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SwitchMode') is not None:
            self.switch_mode = m.get('SwitchMode')

        return self

