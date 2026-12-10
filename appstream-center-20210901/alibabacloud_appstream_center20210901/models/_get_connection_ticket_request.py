# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetConnectionTicketRequest(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        app_id: str = None,
        app_instance_group_id_list: List[str] = None,
        app_instance_group_set_id: str = None,
        app_instance_id: str = None,
        app_instance_persistent_id: str = None,
        app_policy_id: str = None,
        app_start_param: str = None,
        app_version: str = None,
        biz_region_id: str = None,
        end_user_id: str = None,
        environment_config: str = None,
        product_type: str = None,
        task_id: str = None,
    ):
        # The access type.
        self.access_type = access_type
        # The application ID.
        # 
        # > Required for the initial call and optional for subsequent calls.
        self.app_id = app_id
        # The delivery group list.
        # 
        # > - If this parameter is specified, an application instance is assigned only from the specified and authorized delivery groups.
        # > - If the AppInstanceId or AppInstancePersistentId parameter is specified, this parameter is required.
        self.app_instance_group_id_list = app_instance_group_id_list
        # The ID of the delivery group set used to obtain connection credentials.
        self.app_instance_group_set_id = app_instance_group_set_id
        # The application instance ID.
        # 
        # > 
        # > - If this parameter is specified, the system attempts to assign only the specified application instance.
        # > - If this parameter is specified, the AppInstanceGroupIdList parameter must also be specified, and the number of delivery group IDs in AppInstanceGroupIdList must be 1.
        self.app_instance_id = app_instance_id
        # The persistent session ID.
        self.app_instance_persistent_id = app_instance_persistent_id
        # The policy ID.
        self.app_policy_id = app_policy_id
        # The application startup parameters. This parameter is optional. You can refer to the image creation documentation to fill in the startup parameters and manually verify them during the image creation process. This field is suitable for startup parameters with variable content, allowing API callers to configure them flexibly. For more information about how to obtain startup parameters, see [How to obtain application installation and startup parameters](https://help.aliyun.com/document_detail/426045.html).
        self.app_start_param = app_start_param
        # The application version. If this parameter is specified, only the application of the specified version is started. If this parameter is not specified, an authorized application of any version is started.
        self.app_version = app_version
        # The region ID.
        # 
        # > If this parameter is specified, an application instance is assigned only from the delivery groups in the specified region.
        self.biz_region_id = biz_region_id
        # The username.
        # 
        # This parameter is required.
        self.end_user_id = end_user_id
        # The environment configuration.
        self.environment_config = environment_config
        # The product type.
        # 
        # This parameter is required.
        self.product_type = product_type
        # The node ID.
        # 
        # > Required for non-initial invocations. Use this parameter to invoke a parameter query for the node status and connection credentials.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.app_instance_group_id_list is not None:
            result['AppInstanceGroupIdList'] = self.app_instance_group_id_list

        if self.app_instance_group_set_id is not None:
            result['AppInstanceGroupSetId'] = self.app_instance_group_set_id

        if self.app_instance_id is not None:
            result['AppInstanceId'] = self.app_instance_id

        if self.app_instance_persistent_id is not None:
            result['AppInstancePersistentId'] = self.app_instance_persistent_id

        if self.app_policy_id is not None:
            result['AppPolicyId'] = self.app_policy_id

        if self.app_start_param is not None:
            result['AppStartParam'] = self.app_start_param

        if self.app_version is not None:
            result['AppVersion'] = self.app_version

        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.environment_config is not None:
            result['EnvironmentConfig'] = self.environment_config

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('AppInstanceGroupIdList') is not None:
            self.app_instance_group_id_list = m.get('AppInstanceGroupIdList')

        if m.get('AppInstanceGroupSetId') is not None:
            self.app_instance_group_set_id = m.get('AppInstanceGroupSetId')

        if m.get('AppInstanceId') is not None:
            self.app_instance_id = m.get('AppInstanceId')

        if m.get('AppInstancePersistentId') is not None:
            self.app_instance_persistent_id = m.get('AppInstancePersistentId')

        if m.get('AppPolicyId') is not None:
            self.app_policy_id = m.get('AppPolicyId')

        if m.get('AppStartParam') is not None:
            self.app_start_param = m.get('AppStartParam')

        if m.get('AppVersion') is not None:
            self.app_version = m.get('AppVersion')

        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('EnvironmentConfig') is not None:
            self.environment_config = m.get('EnvironmentConfig')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

