# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_gpdb20160503 import models as main_models
from darabonba.model import DaraModel

class CreateSupabaseProjectRequest(DaraModel):
    def __init__(
        self,
        account_password: str = None,
        auto_scale: bool = None,
        backup_id: str = None,
        client_token: str = None,
        create_options: str = None,
        disk_performance_level: str = None,
        enable_multi_tenant: bool = None,
        engine_version: str = None,
        lightweight: bool = None,
        pay_type: str = None,
        period: str = None,
        project_name: str = None,
        project_spec: str = None,
        region_id: str = None,
        security_iplist: str = None,
        src_project_id: str = None,
        storage_size: int = None,
        tags: List[main_models.CreateSupabaseProjectRequestTags] = None,
        used_time: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
        zone_id: str = None,
    ):
        # The initial password of the account.
        # 
        # Password rules:
        # 
        # - The password must be 8 to 32 characters in length.
        # - The password must contain at least three of the following character types: uppercase letters, lowercase letters, digits, and special characters.
        # - Supported special characters include !@#$%^&*()_+-=.
        # 
        # This parameter is required.
        self.account_password = account_password
        # Specifies whether to enable auto-start and auto-stop. If you do not specify this parameter, the default value is false.
        self.auto_scale = auto_scale
        # The ID of the backup set.
        # 
        # > You can call the [ListSupabaseDataBackups](https://help.aliyun.com/document_detail/3064623.html) operation to query the IDs of all backup sets under the target Supabase project.
        self.backup_id = backup_id
        # The idempotency token. It is used to ensure that repeated requests do not trigger the same operation multiple times.
        self.client_token = client_token
        # The optional creation parameters. The default value is empty.
        self.create_options = create_options
        # The performance level of the cloud disk. If you do not specify this parameter, the default value is PL0.
        # 
        # Valid values:
        # 
        # - PL0
        # - PL1
        # - PL2
        # - PL3
        self.disk_performance_level = disk_performance_level
        # Specifies whether to enable the schema multi-tenant mode. Valid values: true: enables the mode. false: disables the mode. If you do not specify this parameter, the original single-tenant creation behavior is retained.
        self.enable_multi_tenant = enable_multi_tenant
        # The DPI engine version. If you do not specify this parameter, the default value is PG15. PostgreSQL 17 and later versions support the data sandbox (branch) feature.
        # 
        # Valid values:
        # 
        # - PG15: PostgreSQL 15.
        # - PG17: PostgreSQL 17, which supports the data sandbox feature.
        self.engine_version = engine_version
        # Specifies whether the project is the lightweight edition.
        self.lightweight = lightweight
        # The billing method. If you do not specify this parameter, the default value is Free.
        # 
        # Valid values:
        # 
        # - Free: the free billing method.
        # - Postpaid: pay-as-you-go.
        # - Prepaid: subscription.
        self.pay_type = pay_type
        # The unit of the subscription duration. This parameter takes effect only when PayType is set to PrePay. If you do not specify this parameter, the default value is Month.
        # 
        # Valid values:
        # 
        # - Month: months.
        # - Year: years.
        self.period = period
        # The name of the Supabase project.
        # 
        # Naming rules:
        # 
        # - The name must be 1 to 128 characters in length.
        # - The name can contain only letters, digits, hyphens (-), and underscores (_).
        # - The name must start with a letter or an underscore (_).
        # 
        # This parameter is required.
        self.project_name = project_name
        # The specifications of the Supabase project. The free billing method uses the free specifications. For paid billing methods, the specifications must be the same as those available in the console.
        # 
        # This parameter is required.
        self.project_spec = project_spec
        # The region ID. Specifies the region where the query or operation is performed.
        self.region_id = region_id
        # The IP address whitelist. Separate multiple IP addresses or CIDR blocks with commas (,). If you do not specify this parameter, the default value 0.0.0.0/0 is used.
        # 
        # This parameter is required.
        self.security_iplist = security_iplist
        # The ID of the Supabase project to which the backup set belongs.
        self.src_project_id = src_project_id
        # The storage capacity. Unit: GB. If you do not specify this parameter for a non-free billing method, the default value is 1 GB.
        self.storage_size = storage_size
        # The list of tags.
        self.tags = tags
        # The subscription duration of the resource. This parameter takes effect only when PayType is set to PrePay. If you do not specify this parameter, the default value is 1.
        self.used_time = used_time
        # The vSwitch ID. This parameter is required, and the zone of the vSwitch must be the same as the value of ZoneId.
        # 
        # This parameter is required.
        self.v_switch_id = v_switch_id
        # The ID of the virtual private cloud (VPC). This parameter is required.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id
        # The zone ID. The zone of the vSwitch specified by VSwitchId must be the same as the value of this parameter.
        # 
        # This parameter is required.
        self.zone_id = zone_id

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_password is not None:
            result['AccountPassword'] = self.account_password

        if self.auto_scale is not None:
            result['AutoScale'] = self.auto_scale

        if self.backup_id is not None:
            result['BackupId'] = self.backup_id

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.create_options is not None:
            result['CreateOptions'] = self.create_options

        if self.disk_performance_level is not None:
            result['DiskPerformanceLevel'] = self.disk_performance_level

        if self.enable_multi_tenant is not None:
            result['EnableMultiTenant'] = self.enable_multi_tenant

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.lightweight is not None:
            result['Lightweight'] = self.lightweight

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.period is not None:
            result['Period'] = self.period

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.project_spec is not None:
            result['ProjectSpec'] = self.project_spec

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_iplist is not None:
            result['SecurityIPList'] = self.security_iplist

        if self.src_project_id is not None:
            result['SrcProjectId'] = self.src_project_id

        if self.storage_size is not None:
            result['StorageSize'] = self.storage_size

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.used_time is not None:
            result['UsedTime'] = self.used_time

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountPassword') is not None:
            self.account_password = m.get('AccountPassword')

        if m.get('AutoScale') is not None:
            self.auto_scale = m.get('AutoScale')

        if m.get('BackupId') is not None:
            self.backup_id = m.get('BackupId')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CreateOptions') is not None:
            self.create_options = m.get('CreateOptions')

        if m.get('DiskPerformanceLevel') is not None:
            self.disk_performance_level = m.get('DiskPerformanceLevel')

        if m.get('EnableMultiTenant') is not None:
            self.enable_multi_tenant = m.get('EnableMultiTenant')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('Lightweight') is not None:
            self.lightweight = m.get('Lightweight')

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('ProjectSpec') is not None:
            self.project_spec = m.get('ProjectSpec')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityIPList') is not None:
            self.security_iplist = m.get('SecurityIPList')

        if m.get('SrcProjectId') is not None:
            self.src_project_id = m.get('SrcProjectId')

        if m.get('StorageSize') is not None:
            self.storage_size = m.get('StorageSize')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.CreateSupabaseProjectRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('UsedTime') is not None:
            self.used_time = m.get('UsedTime')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateSupabaseProjectRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. Limits:
        # 
        # - The tag key cannot be an empty string.
        # - The tag key can be up to 128 characters in length.
        # - The tag key cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. The tag value can be an empty string. The tag value can be up to 128 characters in length and cannot contain `http://` or `https://`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

