# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_dg20230914 import models as main_models
from darabonba.model import DaraModel

class ListDatabaseAccessPointResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: main_models.ListDatabaseAccessPointResponseBodyAccessDeniedDetail = None,
        code: str = None,
        count: int = None,
        db_instance_access_point_list: List[main_models.ListDatabaseAccessPointResponseBodyDbInstanceAccessPointList] = None,
        error_msg: str = None,
        request_id: str = None,
        success: str = None,
    ):
        # The access denial details.
        self.access_denied_detail = access_denied_detail
        # The response code.
        self.code = code
        # The total number of entries.
        self.count = count
        # The list of database access points.
        self.db_instance_access_point_list = db_instance_access_point_list
        # The error message.
        self.error_msg = error_msg
        # The request ID, which is used to locate logs and troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - **true**: The request is successful.                                
        # - **false**: The request fails.
        self.success = success

    def validate(self):
        if self.access_denied_detail:
            self.access_denied_detail.validate()
        if self.db_instance_access_point_list:
            for v1 in self.db_instance_access_point_list:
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

        if self.count is not None:
            result['Count'] = self.count

        result['DbInstanceAccessPointList'] = []
        if self.db_instance_access_point_list is not None:
            for k1 in self.db_instance_access_point_list:
                result['DbInstanceAccessPointList'].append(k1.to_map() if k1 else None)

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
            temp_model = main_models.ListDatabaseAccessPointResponseBodyAccessDeniedDetail()
            self.access_denied_detail = temp_model.from_map(m.get('AccessDeniedDetail'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        self.db_instance_access_point_list = []
        if m.get('DbInstanceAccessPointList') is not None:
            for k1 in m.get('DbInstanceAccessPointList'):
                temp_model = main_models.ListDatabaseAccessPointResponseBodyDbInstanceAccessPointList()
                self.db_instance_access_point_list.append(temp_model.from_map(k1))

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListDatabaseAccessPointResponseBodyDbInstanceAccessPointList(DaraModel):
    def __init__(
        self,
        access_addr: str = None,
        access_port: int = None,
        db_instance_id: str = None,
        gmt_create: int = None,
        gmt_modified: int = None,
        router_id: str = None,
        vpc_azone_id: str = None,
        vpc_id: str = None,
        vswitch_id: str = None,
    ):
        # The IP address of the access point.
        self.access_addr = access_addr
        # The port of the access point.
        self.access_port = access_port
        # The database instance ID.
        self.db_instance_id = db_instance_id
        # The time when the gateway was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The modification time. The value is a UNIX timestamp in milliseconds.
        self.gmt_modified = gmt_modified
        # The gateway ID.
        self.router_id = router_id
        # The zone ID of the access point.
        self.vpc_azone_id = vpc_azone_id
        # The ID of the VPC where the access point is located.
        self.vpc_id = vpc_id
        # The ID of the vSwitch where the access point is located.
        self.vswitch_id = vswitch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_addr is not None:
            result['AccessAddr'] = self.access_addr

        if self.access_port is not None:
            result['AccessPort'] = self.access_port

        if self.db_instance_id is not None:
            result['DbInstanceId'] = self.db_instance_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.router_id is not None:
            result['RouterId'] = self.router_id

        if self.vpc_azone_id is not None:
            result['VpcAzoneId'] = self.vpc_azone_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vswitch_id is not None:
            result['VswitchId'] = self.vswitch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessAddr') is not None:
            self.access_addr = m.get('AccessAddr')

        if m.get('AccessPort') is not None:
            self.access_port = m.get('AccessPort')

        if m.get('DbInstanceId') is not None:
            self.db_instance_id = m.get('DbInstanceId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('RouterId') is not None:
            self.router_id = m.get('RouterId')

        if m.get('VpcAzoneId') is not None:
            self.vpc_azone_id = m.get('VpcAzoneId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VswitchId') is not None:
            self.vswitch_id = m.get('VswitchId')

        return self

class ListDatabaseAccessPointResponseBodyAccessDeniedDetail(DaraModel):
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
        # The ID of the principal owner.
        self.auth_principal_owner_id = auth_principal_owner_id
        # The principal type.
        self.auth_principal_type = auth_principal_type
        # The encoded complete diagnostic information.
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

