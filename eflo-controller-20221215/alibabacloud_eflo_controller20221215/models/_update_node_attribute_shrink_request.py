# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateNodeAttributeShrinkRequest(DaraModel):
    def __init__(
        self,
        ignore_failed_node_tasks: bool = None,
        key_pair_name: str = None,
        login_password: str = None,
        network_options_shrink: str = None,
        node_ids_shrink: str = None,
    ):
        # Specifies whether to ignore the nodes that fail to be modified. Valid values:
        # - true: ignores the failed nodes. The task is considered successful as long as at least one node is modified.
        # - false: does not ignore the failed nodes. The task fails if any node fails to be modified.
        # Default value: false. Failed nodes remain in the operating state and require manual intervention.
        self.ignore_failed_node_tasks = ignore_failed_node_tasks
        # The name of the key pair. A non-empty string replaces the key pair bound to the nodes. An empty string ("") unbinds the key pair from the nodes. If you do not specify this parameter, the current key pair bound to the nodes is not modified.
        self.key_pair_name = key_pair_name
        # The logon password of the nodes. A non-empty string specifies a new password for the nodes. An empty string ("") clears the password of the nodes. If you do not specify this parameter, the current password of the nodes is not modified.
        self.login_password = login_password
        # The network configurations of the nodes. If you do not specify this parameter, the current network configurations of the nodes are not modified.
        self.network_options_shrink = network_options_shrink
        # The list of node IDs. The nodes must be Lingjun nodes in the running state. You can call the ListClusterNodes operation to query the nodes. You can specify a maximum of 500 nodes at a time.
        # 
        # This parameter is required.
        self.node_ids_shrink = node_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ignore_failed_node_tasks is not None:
            result['IgnoreFailedNodeTasks'] = self.ignore_failed_node_tasks

        if self.key_pair_name is not None:
            result['KeyPairName'] = self.key_pair_name

        if self.login_password is not None:
            result['LoginPassword'] = self.login_password

        if self.network_options_shrink is not None:
            result['NetworkOptions'] = self.network_options_shrink

        if self.node_ids_shrink is not None:
            result['NodeIds'] = self.node_ids_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IgnoreFailedNodeTasks') is not None:
            self.ignore_failed_node_tasks = m.get('IgnoreFailedNodeTasks')

        if m.get('KeyPairName') is not None:
            self.key_pair_name = m.get('KeyPairName')

        if m.get('LoginPassword') is not None:
            self.login_password = m.get('LoginPassword')

        if m.get('NetworkOptions') is not None:
            self.network_options_shrink = m.get('NetworkOptions')

        if m.get('NodeIds') is not None:
            self.node_ids_shrink = m.get('NodeIds')

        return self

