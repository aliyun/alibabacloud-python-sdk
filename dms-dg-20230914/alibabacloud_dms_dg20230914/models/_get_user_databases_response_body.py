# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_dg20230914 import models as main_models
from darabonba.model import DaraModel

class GetUserDatabasesResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: main_models.GetUserDatabasesResponseBodyAccessDeniedDetail = None,
        code: str = None,
        count: int = None,
        db_instance_list: main_models.GetUserDatabasesResponseBodyDbInstanceList = None,
        error_msg: str = None,
        request_id: str = None,
        success: str = None,
    ):
        # The details of the request failure.
        self.access_denied_detail = access_denied_detail
        # The response code.
        self.code = code
        # The number of added databases.
        self.count = count
        self.db_instance_list = db_instance_list
        # The error message.
        self.error_msg = error_msg
        # The request ID, which is used to locate logs and troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # 
        # - **true**: The request is successful.                                 
        # - **false**: The request fails.
        self.success = success

    def validate(self):
        if self.access_denied_detail:
            self.access_denied_detail.validate()
        if self.db_instance_list:
            self.db_instance_list.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.count is not None:
            result['Count'] = self.count

        if self.db_instance_list is not None:
            result['DbInstanceList'] = self.db_instance_list.to_map()

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            temp_model = main_models.GetUserDatabasesResponseBodyAccessDeniedDetail()
            self.access_denied_detail = temp_model.from_map(m.get('AccessDeniedDetail'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('DbInstanceList') is not None:
            temp_model = main_models.GetUserDatabasesResponseBodyDbInstanceList()
            self.db_instance_list = temp_model.from_map(m.get('DbInstanceList'))

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetUserDatabasesResponseBodyDbInstanceList(DaraModel):
    def __init__(
        self,
        db_instance: List[main_models.GetUserDatabasesResponseBodyDbInstanceListDbInstance] = None,
    ):
        self.db_instance = db_instance

    def validate(self):
        if self.db_instance:
            for v1 in self.db_instance:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DbInstance'] = []
        if self.db_instance is not None:
            for k1 in self.db_instance:
                result['DbInstance'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.db_instance = []
        if m.get('DbInstance') is not None:
            for k1 in m.get('DbInstance'):
                temp_model = main_models.GetUserDatabasesResponseBodyDbInstanceListDbInstance()
                self.db_instance.append(temp_model.from_map(k1))

        return self

class GetUserDatabasesResponseBodyDbInstanceListDbInstance(DaraModel):
    def __init__(
        self,
        connect_host: str = None,
        connect_port: int = None,
        db_description: str = None,
        db_type: str = None,
        gateway_id: str = None,
        gateway_name: str = None,
        gmt_create: int = None,
        host: str = None,
        instance_id: str = None,
        instance_status: str = None,
        network_type: str = None,
        node_id: str = None,
        parent_id: str = None,
        port: int = None,
        region_id: str = None,
        service_type: str = None,
        user_id: str = None,
        vpc_id: str = None,
        vpc_instance_id: str = None,
    ):
        # 连接使用的主机
        self.connect_host = connect_host
        self.connect_port = connect_port
        # 备注信息
        self.db_description = db_description
        # 数据库类型。
        self.db_type = db_type
        # 数据库所在网关ID。
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # 网关名称
        self.gateway_name = gateway_name
        # 创建时间
        self.gmt_create = gmt_create
        # 通过网关所在宿主机去访问数据库的地址。
        # 
        # This parameter is required.
        self.host = host
        # 数据库实例ID
        self.instance_id = instance_id
        # 当前实例的状态
        self.instance_status = instance_status
        # 网络类型
        self.network_type = network_type
        # 节点的ID
        self.node_id = node_id
        # 归属主账号ID
        self.parent_id = parent_id
        # 通过网关所在宿主机去访问数据库的端口。
        # 
        # This parameter is required.
        self.port = port
        # 所在的地域编号
        # 
        # This parameter is required.
        self.region_id = region_id
        # 服务类型
        self.service_type = service_type
        # 用户ID
        self.user_id = user_id
        # VpcId
        self.vpc_id = vpc_id
        # VpcInstanceId
        self.vpc_instance_id = vpc_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connect_host is not None:
            result['ConnectHost'] = self.connect_host

        if self.connect_port is not None:
            result['ConnectPort'] = self.connect_port

        if self.db_description is not None:
            result['DbDescription'] = self.db_description

        if self.db_type is not None:
            result['DbType'] = self.db_type

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_name is not None:
            result['GatewayName'] = self.gateway_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.host is not None:
            result['Host'] = self.host

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_status is not None:
            result['InstanceStatus'] = self.instance_status

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.parent_id is not None:
            result['ParentId'] = self.parent_id

        if self.port is not None:
            result['Port'] = self.port

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.service_type is not None:
            result['ServiceType'] = self.service_type

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_instance_id is not None:
            result['VpcInstanceId'] = self.vpc_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectHost') is not None:
            self.connect_host = m.get('ConnectHost')

        if m.get('ConnectPort') is not None:
            self.connect_port = m.get('ConnectPort')

        if m.get('DbDescription') is not None:
            self.db_description = m.get('DbDescription')

        if m.get('DbType') is not None:
            self.db_type = m.get('DbType')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayName') is not None:
            self.gateway_name = m.get('GatewayName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceStatus') is not None:
            self.instance_status = m.get('InstanceStatus')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('ParentId') is not None:
            self.parent_id = m.get('ParentId')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ServiceType') is not None:
            self.service_type = m.get('ServiceType')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcInstanceId') is not None:
            self.vpc_instance_id = m.get('VpcInstanceId')

        return self

class GetUserDatabasesResponseBodyAccessDeniedDetail(DaraModel):
    def __init__(
        self,
        auth_action: str = None,
        auth_principal_display_name: str = None,
        auth_principal_owner_id: str = None,
        auth_principal_type: str = None,
        encoded_diagnostic_message: str = None,
        no_permission_type: str = None,
        policy_type: str = None,
    ):
        # The name of the API operation.
        self.auth_action = auth_action
        # The identity used for authentication in the request.
        self.auth_principal_display_name = auth_principal_display_name
        # The owner ID of the authorization principal.
        self.auth_principal_owner_id = auth_principal_owner_id
        # The type of the authorization principal.
        self.auth_principal_type = auth_principal_type
        # The complete encoded diagnostic message.
        self.encoded_diagnostic_message = encoded_diagnostic_message
        # The reason for the authentication failure.
        self.no_permission_type = no_permission_type
        # The type of the policy that caused the authentication failure.
        self.policy_type = policy_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_action is not None:
            result['AuthAction'] = self.auth_action

        if self.auth_principal_display_name is not None:
            result['AuthPrincipalDisplayName'] = self.auth_principal_display_name

        if self.auth_principal_owner_id is not None:
            result['AuthPrincipalOwnerId'] = self.auth_principal_owner_id

        if self.auth_principal_type is not None:
            result['AuthPrincipalType'] = self.auth_principal_type

        if self.encoded_diagnostic_message is not None:
            result['EncodedDiagnosticMessage'] = self.encoded_diagnostic_message

        if self.no_permission_type is not None:
            result['NoPermissionType'] = self.no_permission_type

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthAction') is not None:
            self.auth_action = m.get('AuthAction')

        if m.get('AuthPrincipalDisplayName') is not None:
            self.auth_principal_display_name = m.get('AuthPrincipalDisplayName')

        if m.get('AuthPrincipalOwnerId') is not None:
            self.auth_principal_owner_id = m.get('AuthPrincipalOwnerId')

        if m.get('AuthPrincipalType') is not None:
            self.auth_principal_type = m.get('AuthPrincipalType')

        if m.get('EncodedDiagnosticMessage') is not None:
            self.encoded_diagnostic_message = m.get('EncodedDiagnosticMessage')

        if m.get('NoPermissionType') is not None:
            self.no_permission_type = m.get('NoPermissionType')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        return self

