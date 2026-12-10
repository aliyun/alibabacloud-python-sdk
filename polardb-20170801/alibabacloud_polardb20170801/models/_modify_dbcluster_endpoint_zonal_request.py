# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDBClusterEndpointZonalRequest(DaraModel):
    def __init__(
        self,
        auto_add_new_nodes: str = None,
        client_token: str = None,
        dbcluster_id: str = None,
        dbendpoint_description: str = None,
        dbendpoint_id: str = None,
        endpoint_config: str = None,
        nodes: str = None,
        owner_account: str = None,
        owner_id: int = None,
        polar_scc_timeout_action: str = None,
        polar_scc_wait_timeout: str = None,
        read_write_mode: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        scc_mode: str = None,
    ):
        # Specifies whether to automatically add new nodes to the endpoint. Valid values: 
        # 
        # - **Enable**: yes
        # - **Disable**: no (default)
        self.auto_add_new_nodes = auto_add_new_nodes
        # The client token that is used to ensure the idempotence of the request and prevent duplicate submissions. You can generate the value of this parameter on the client side. The value must be unique across different requests and is case-sensitive. It can contain up to 64 ASCII characters.
        self.client_token = client_token
        # The ID of the edge cloud cluster. You can call DescribeDBClustersZonal to query the ID. The IDs of common PolarDB clusters returned by DescribeDBClusters are not supported.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The name of the endpoint.
        self.dbendpoint_description = dbendpoint_description
        # The ID of the cluster endpoint.
        # 
        # This parameter is required.
        self.dbendpoint_id = dbendpoint_id
        # The advanced configurations of the cluster endpoint. The value is in JSON format. You can configure the consistency level, transaction splitting, whether the primary node accepts reads, transaction-level connection pooling.
        # 
        # * To set the load balancing policy, use the format `{"LoadBalancePolicy":"Load balancing policy"}`. Valid values:   
        #     * **0**: load balancing based on the number of connections (default)
        #     * **1**: load balancing based on the number of active requests
        # 
        # * To specify whether the primary node accepts reads, use the format `{"MasterAcceptReads":"Whether the primary node accepts reads"}`. Valid values:
        #     * **on**: The primary node accepts reads (default).
        #     * **off**: The primary node does not accept reads.
        # 
        # * To configure transaction splitting, use the format `{"DistributedTransaction":"Transaction splitting"}`. Valid values:
        #     * **on**: enables transaction splitting (default)
        #     * **off**: disables transaction splitting
        # 
        # * To set the consistency level, use the format `{"ConsistLevel":"Consistency level"}`. Valid values:
        #     * **0**: eventual consistency (weak)
        #     * **1**: session consistency (medium) (default)
        #     * **2**: global consistency (strong)
        # 
        # * To set the timeout period for global consistency reads, use the format `{"ConsistTimeout":"Timeout period for global consistency reads"}`. Valid values: 0 to 60000. Default value: 20. Unit: milliseconds.
        # 
        # * To set the timeout period for session consistency reads, use the format `{"ConsistSessionTimeout":"Timeout period for session consistency reads"}`. Valid values: 0 to 60000. Default value: 0. Unit: milliseconds.
        # 
        # * To set the timeout action for global (or session) consistency reads, use the format `{"ConsistTimeoutAction":"Timeout action for global consistency reads"}`. Valid values:
        #     * **0**: forwards read requests to the primary node (default).
        #     * **1**: The proxy returns the error message "wait replication complete timeout, please retry" to the application.
        # 
        # * To configure the connection pool, use the format `{"ConnectionPersist":"Connection pool"}`. Valid values:
        #     * **off**: disables the connection pool (default)
        #     * **Session**: enables the session-level connection pool
        #     * **Transaction**: enables the transaction-level connection pool
        # 
        # * To configure parallel query, use the format `{"MaxParallelDegree":"Parallel query"}`. Valid values:
        #     * **on**: enables parallel query
        #     * **off**: disables parallel query (default)
        # 
        # * To configure automatic request distribution among row offload reads from primary nodes, use the format `{"EnableHtapImci":"Automatic request distribution among row offload reads from primary nodes"}`. Valid values:
        #     * **on**: enables automatic request distribution among row offload reads from primary nodes
        #     * **off**: disables automatic request distribution among row offload reads from primary nodes (default)
        # 
        # 
        # * To specify whether to enable overload protection, use the format `{"EnableOverloadThrottle":"Whether to enable overload protection"}`. Valid values:
        #     * **on**: enables overload protection
        #     * **off**: disables overload protection (default)
        # 
        # > * You can configure transaction splitting, whether the primary node accepts reads, connection pooling, and overload protection only when the read/write mode of the PolarDB for MySQL cluster endpoint is set to **read and write (automatic read/write splitting)**.
        # > * When the read/write mode of the PolarDB for MySQL cluster endpoint is set to **read-only**, both **load balancing based on the number of connections** and **load balancing based on the number of active requests** are supported. When the read/write mode is set to **read and write (automatic read/write splitting)**, only **load balancing based on the number of active requests** is supported.
        # > * You can configure automatic request distribution among row offload reads from primary nodes when the read/write mode of the PolarDB for MySQL cluster endpoint is set to **read and write (automatic read/write splitting)**, or when the read/write mode is set to **read-only** and the load balancing policy is set to **load balancing based on the number of active requests**.
        # > * Only PolarDB for MySQL supports setting the consistency level to global consistency.
        # > * If **ReadWriteMode** is set to **ReadOnly**, the consistency level can only be set to **0**.
        # > * You can configure the consistency level, transaction splitting, whether the primary node accepts reads, transaction-level connection pooling at the same time. Example: `{"ConsistLevel":"1","DistributedTransaction":"on","ConnectionPersist":"Session","MasterAcceptReads":"on"}`.
        # > * The configuration of transaction splitting is restricted by the consistency level. For example, if the consistency level is set to **0**, transaction splitting cannot be enabled. If the consistency level is set to **1** or **2**, transaction splitting can be enabled.
        self.endpoint_config = endpoint_config
        # The read-only nodes that you want to add to the endpoint. Separate multiple node IDs with commas (,). Default value: the original nodes.
        # 
        # > * For PolarDB for MySQL, you must specify node IDs.
        # > * For PolarDB for PostgreSQL and PolarDB for PostgreSQL (Compatible with Oracle), you must specify node role names, such as `Writer,Reader1,Reader2`.
        # > * If **ReadWriteMode** is set to **ReadOnly**, you can add only one node. However, if this node fails, the endpoint may be unavailable for up to 1 hour. Do not use this configuration in production environments. Select at least two nodes to improve availability.
        # > * If **ReadWriteMode** is set to **ReadWrite**, select at least two nodes.
        #     * For PolarDB for MySQL, you can select any two nodes. If both nodes are read-only nodes, write requests are forwarded to the primary node.
        #     * For PolarDB for PostgreSQL and PolarDB for PostgreSQL (Compatible with Oracle), the primary node must be included.
        self.nodes = nodes
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The timeout policy for global consistency. Valid values:
        # 
        # - **0**: sends the request to the primary node.
        # 
        # - **2**: degrades upon timeout. If a global consistency read times out, the query is automatically downgraded to regular requests, and the client does not receive an error message.
        self.polar_scc_timeout_action = polar_scc_timeout_action
        # The timeout period for global consistency.
        self.polar_scc_wait_timeout = polar_scc_wait_timeout
        # The read/write mode. Valid values:
        # 
        # - **ReadWrite**: read and write (automatic read/write splitting)
        # - **ReadOnly**: read-only
        self.read_write_mode = read_write_mode
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # Specifies whether to enable the global consistency (high-performance mode) feature for the node. Valid values: on (enable) and off (disable).
        self.scc_mode = scc_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_add_new_nodes is not None:
            result['AutoAddNewNodes'] = self.auto_add_new_nodes

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbendpoint_description is not None:
            result['DBEndpointDescription'] = self.dbendpoint_description

        if self.dbendpoint_id is not None:
            result['DBEndpointId'] = self.dbendpoint_id

        if self.endpoint_config is not None:
            result['EndpointConfig'] = self.endpoint_config

        if self.nodes is not None:
            result['Nodes'] = self.nodes

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.polar_scc_timeout_action is not None:
            result['PolarSccTimeoutAction'] = self.polar_scc_timeout_action

        if self.polar_scc_wait_timeout is not None:
            result['PolarSccWaitTimeout'] = self.polar_scc_wait_timeout

        if self.read_write_mode is not None:
            result['ReadWriteMode'] = self.read_write_mode

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.scc_mode is not None:
            result['SccMode'] = self.scc_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoAddNewNodes') is not None:
            self.auto_add_new_nodes = m.get('AutoAddNewNodes')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBEndpointDescription') is not None:
            self.dbendpoint_description = m.get('DBEndpointDescription')

        if m.get('DBEndpointId') is not None:
            self.dbendpoint_id = m.get('DBEndpointId')

        if m.get('EndpointConfig') is not None:
            self.endpoint_config = m.get('EndpointConfig')

        if m.get('Nodes') is not None:
            self.nodes = m.get('Nodes')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PolarSccTimeoutAction') is not None:
            self.polar_scc_timeout_action = m.get('PolarSccTimeoutAction')

        if m.get('PolarSccWaitTimeout') is not None:
            self.polar_scc_wait_timeout = m.get('PolarSccWaitTimeout')

        if m.get('ReadWriteMode') is not None:
            self.read_write_mode = m.get('ReadWriteMode')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SccMode') is not None:
            self.scc_mode = m.get('SccMode')

        return self

