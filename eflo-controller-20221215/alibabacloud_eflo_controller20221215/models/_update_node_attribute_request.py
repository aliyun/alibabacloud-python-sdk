# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eflo_controller20221215 import models as main_models
from darabonba.model import DaraModel

class UpdateNodeAttributeRequest(DaraModel):
    def __init__(
        self,
        ignore_failed_node_tasks: bool = None,
        key_pair_name: str = None,
        login_password: str = None,
        network_options: main_models.UpdateNodeAttributeRequestNetworkOptions = None,
        node_ids: List[str] = None,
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
        self.network_options = network_options
        # The list of node IDs. The nodes must be Lingjun nodes in the running state. You can call the ListClusterNodes operation to query the nodes. You can specify a maximum of 500 nodes at a time.
        # 
        # This parameter is required.
        self.node_ids = node_ids

    def validate(self):
        if self.network_options:
            self.network_options.validate()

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

        if self.network_options is not None:
            result['NetworkOptions'] = self.network_options.to_map()

        if self.node_ids is not None:
            result['NodeIds'] = self.node_ids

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
            temp_model = main_models.UpdateNodeAttributeRequestNetworkOptions()
            self.network_options = temp_model.from_map(m.get('NetworkOptions'))

        if m.get('NodeIds') is not None:
            self.node_ids = m.get('NodeIds')

        return self

class UpdateNodeAttributeRequestNetworkOptions(DaraModel):
    def __init__(
        self,
        enable_jumbo_frame: bool = None,
    ):
        # Specifies whether to enable jumbo frames for the nodes. Valid values:
        # - false: disables jumbo frames.
        # - true: enables jumbo frames.
        # If the instance type supports jumbo frames, you can choose whether to enable them. If jumbo frames are enabled, the maximum transmission unit (MTU) of all elastic network interfaces (ENIs) on the node, including the primary ENI and secondary ENIs, is set to 8500. If jumbo frames are disabled, the MTU of all ENIs on the node is set to 1500.
        # If the instance type does not support jumbo frames, the request is rejected and a 400 InvalidParameter error is returned regardless of whether you set this parameter to true or false.
        # You can call the ListMachineNetworkInfo operation to check whether the instance type supports jumbo frames.
        # 
        # Note: After you modify the jumbo frame configurations, the MTU of newly attached ENIs on the node takes effect based on the latest configurations. For nodes on which eRDMA is disabled, the modifications take effect immediately. For nodes on which eRDMA is enabled, you must run the following dhclient command to update the MTU of the primary ENI, or restart the system for the modifications to take effect:
        # sudo dhclient -r eth0 && sudo dhclient eth0.
        self.enable_jumbo_frame = enable_jumbo_frame

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_jumbo_frame is not None:
            result['EnableJumboFrame'] = self.enable_jumbo_frame

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableJumboFrame') is not None:
            self.enable_jumbo_frame = m.get('EnableJumboFrame')

        return self

