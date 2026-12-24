# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_dg20230914 import models as main_models
from darabonba.model import DaraModel

class GetUserGatewayInstancesResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: main_models.GetUserGatewayInstancesResponseBodyAccessDeniedDetail = None,
        code: str = None,
        error_msg: str = None,
        gateway_instance_list: List[main_models.GetUserGatewayInstancesResponseBodyGatewayInstanceList] = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial.
        self.access_denied_detail = access_denied_detail
        # The response code.
        self.code = code
        # The error message.
        self.error_msg = error_msg
        # The list of gateway node instances.
        self.gateway_instance_list = gateway_instance_list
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
        if self.gateway_instance_list:
            for v1 in self.gateway_instance_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        result['GatewayInstanceList'] = []
        if self.gateway_instance_list is not None:
            for k1 in self.gateway_instance_list:
                result['GatewayInstanceList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            temp_model = main_models.GetUserGatewayInstancesResponseBodyAccessDeniedDetail()
            self.access_denied_detail = temp_model.from_map(m.get('AccessDeniedDetail'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        self.gateway_instance_list = []
        if m.get('GatewayInstanceList') is not None:
            for k1 in m.get('GatewayInstanceList'):
                temp_model = main_models.GetUserGatewayInstancesResponseBodyGatewayInstanceList()
                self.gateway_instance_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetUserGatewayInstancesResponseBodyGatewayInstanceList(DaraModel):
    def __init__(
        self,
        connect_endpoint_type: str = None,
        current_daemon_version: str = None,
        current_version: str = None,
        end_point: str = None,
        gateway_id: str = None,
        gateway_instance_id: str = None,
        gateway_instance_status: str = None,
        last_update_time: int = None,
        local_ip: str = None,
        message: str = None,
        output_ip: str = None,
        region_id: str = None,
    ):
        # The connection type.
        self.connect_endpoint_type = connect_endpoint_type
        # The version of the daemon process.
        self.current_daemon_version = current_daemon_version
        # The version number.
        self.current_version = current_version
        # The endpoint address.
        self.end_point = end_point
        # The gateway ID.
        self.gateway_id = gateway_id
        # The gateway node ID.
        self.gateway_instance_id = gateway_instance_id
        # The status of the gateway node.
        self.gateway_instance_status = gateway_instance_status
        # The timestamp when the gateway node was last updated.
        self.last_update_time = last_update_time
        # The local IP address.
        self.local_ip = local_ip
        # The message.
        self.message = message
        # The host.
        self.output_ip = output_ip
        # The region where the gateway node is located.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connect_endpoint_type is not None:
            result['ConnectEndpointType'] = self.connect_endpoint_type

        if self.current_daemon_version is not None:
            result['CurrentDaemonVersion'] = self.current_daemon_version

        if self.current_version is not None:
            result['CurrentVersion'] = self.current_version

        if self.end_point is not None:
            result['EndPoint'] = self.end_point

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_instance_id is not None:
            result['GatewayInstanceId'] = self.gateway_instance_id

        if self.gateway_instance_status is not None:
            result['GatewayInstanceStatus'] = self.gateway_instance_status

        if self.last_update_time is not None:
            result['LastUpdateTime'] = self.last_update_time

        if self.local_ip is not None:
            result['LocalIP'] = self.local_ip

        if self.message is not None:
            result['Message'] = self.message

        if self.output_ip is not None:
            result['OutputIP'] = self.output_ip

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectEndpointType') is not None:
            self.connect_endpoint_type = m.get('ConnectEndpointType')

        if m.get('CurrentDaemonVersion') is not None:
            self.current_daemon_version = m.get('CurrentDaemonVersion')

        if m.get('CurrentVersion') is not None:
            self.current_version = m.get('CurrentVersion')

        if m.get('EndPoint') is not None:
            self.end_point = m.get('EndPoint')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayInstanceId') is not None:
            self.gateway_instance_id = m.get('GatewayInstanceId')

        if m.get('GatewayInstanceStatus') is not None:
            self.gateway_instance_status = m.get('GatewayInstanceStatus')

        if m.get('LastUpdateTime') is not None:
            self.last_update_time = m.get('LastUpdateTime')

        if m.get('LocalIP') is not None:
            self.local_ip = m.get('LocalIP')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('OutputIP') is not None:
            self.output_ip = m.get('OutputIP')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

class GetUserGatewayInstancesResponseBodyAccessDeniedDetail(DaraModel):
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
        # The API operation name.
        self.auth_action = auth_action
        # The identity identifier used for authentication in the request.
        self.auth_principal_display_name = auth_principal_display_name
        # The ID of the principal owner.
        self.auth_principal_owner_id = auth_principal_owner_id
        # The type of the principal.
        self.auth_principal_type = auth_principal_type
        # The encoded complete diagnostic message.
        self.encoded_diagnostic_message = encoded_diagnostic_message
        # The cause of the authentication failure.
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

