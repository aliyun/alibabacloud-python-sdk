# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class DescribeDifyAttributeResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        error_code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        root: main_models.DescribeDifyAttributeResponseBodyRoot = None,
        success: bool = None,
        tags: List[main_models.DescribeDifyAttributeResponseBodyTags] = None,
    ):
        self.code = code
        self.error_code = error_code
        self.http_status_code = http_status_code
        self.message = message
        self.request_id = request_id
        self.root = root
        self.success = success
        self.tags = tags

    def validate(self):
        if self.root:
            self.root.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root is not None:
            result['Root'] = self.root.to_map()

        if self.success is not None:
            result['Success'] = self.success

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Root') is not None:
            temp_model = main_models.DescribeDifyAttributeResponseBodyRoot()
            self.root = temp_model.from_map(m.get('Root'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.DescribeDifyAttributeResponseBodyTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class DescribeDifyAttributeResponseBodyTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        self.tag_key = tag_key
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_value is not None:
            result['TagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValue') is not None:
            self.tag_value = m.get('TagValue')

        return self

class DescribeDifyAttributeResponseBodyRoot(DaraModel):
    def __init__(
        self,
        app_type: str = None,
        app_uuid: str = None,
        backup_vswitch_id: str = None,
        billing_instance_id: str = None,
        charge_type: str = None,
        db_manage_type: str = None,
        db_resource_id: int = None,
        db_resource_name: str = None,
        db_resource_spec: str = None,
        dify_instance_id: str = None,
        dify_instance_name: str = None,
        edition: str = None,
        expire_time: int = None,
        kv_store_resource_id: int = None,
        kv_store_resource_name: str = None,
        kv_store_resource_spec: str = None,
        major_version: str = None,
        region_id: str = None,
        replicas: str = None,
        resource_quota: str = None,
        security_group_id: str = None,
        status: str = None,
        storage_type: str = None,
        v_switch_id: str = None,
        vectordb_resource_id: int = None,
        vectordb_resource_name: str = None,
        vectordb_resource_spec: str = None,
        vpc_id: str = None,
        workspace_id: str = None,
        zone_id: str = None,
    ):
        self.app_type = app_type
        self.app_uuid = app_uuid
        self.backup_vswitch_id = backup_vswitch_id
        self.billing_instance_id = billing_instance_id
        self.charge_type = charge_type
        self.db_manage_type = db_manage_type
        self.db_resource_id = db_resource_id
        self.db_resource_name = db_resource_name
        self.db_resource_spec = db_resource_spec
        self.dify_instance_id = dify_instance_id
        self.dify_instance_name = dify_instance_name
        self.edition = edition
        self.expire_time = expire_time
        self.kv_store_resource_id = kv_store_resource_id
        self.kv_store_resource_name = kv_store_resource_name
        self.kv_store_resource_spec = kv_store_resource_spec
        self.major_version = major_version
        self.region_id = region_id
        self.replicas = replicas
        self.resource_quota = resource_quota
        self.security_group_id = security_group_id
        self.status = status
        self.storage_type = storage_type
        self.v_switch_id = v_switch_id
        self.vectordb_resource_id = vectordb_resource_id
        self.vectordb_resource_name = vectordb_resource_name
        self.vectordb_resource_spec = vectordb_resource_spec
        self.vpc_id = vpc_id
        self.workspace_id = workspace_id
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_type is not None:
            result['AppType'] = self.app_type

        if self.app_uuid is not None:
            result['AppUuid'] = self.app_uuid

        if self.backup_vswitch_id is not None:
            result['BackupVSwitchId'] = self.backup_vswitch_id

        if self.billing_instance_id is not None:
            result['BillingInstanceId'] = self.billing_instance_id

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.db_manage_type is not None:
            result['DbManageType'] = self.db_manage_type

        if self.db_resource_id is not None:
            result['DbResourceId'] = self.db_resource_id

        if self.db_resource_name is not None:
            result['DbResourceName'] = self.db_resource_name

        if self.db_resource_spec is not None:
            result['DbResourceSpec'] = self.db_resource_spec

        if self.dify_instance_id is not None:
            result['DifyInstanceId'] = self.dify_instance_id

        if self.dify_instance_name is not None:
            result['DifyInstanceName'] = self.dify_instance_name

        if self.edition is not None:
            result['Edition'] = self.edition

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.kv_store_resource_id is not None:
            result['KvStoreResourceId'] = self.kv_store_resource_id

        if self.kv_store_resource_name is not None:
            result['KvStoreResourceName'] = self.kv_store_resource_name

        if self.kv_store_resource_spec is not None:
            result['KvStoreResourceSpec'] = self.kv_store_resource_spec

        if self.major_version is not None:
            result['MajorVersion'] = self.major_version

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.replicas is not None:
            result['Replicas'] = self.replicas

        if self.resource_quota is not None:
            result['ResourceQuota'] = self.resource_quota

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.status is not None:
            result['Status'] = self.status

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vectordb_resource_id is not None:
            result['VectordbResourceId'] = self.vectordb_resource_id

        if self.vectordb_resource_name is not None:
            result['VectordbResourceName'] = self.vectordb_resource_name

        if self.vectordb_resource_spec is not None:
            result['VectordbResourceSpec'] = self.vectordb_resource_spec

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppType') is not None:
            self.app_type = m.get('AppType')

        if m.get('AppUuid') is not None:
            self.app_uuid = m.get('AppUuid')

        if m.get('BackupVSwitchId') is not None:
            self.backup_vswitch_id = m.get('BackupVSwitchId')

        if m.get('BillingInstanceId') is not None:
            self.billing_instance_id = m.get('BillingInstanceId')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('DbManageType') is not None:
            self.db_manage_type = m.get('DbManageType')

        if m.get('DbResourceId') is not None:
            self.db_resource_id = m.get('DbResourceId')

        if m.get('DbResourceName') is not None:
            self.db_resource_name = m.get('DbResourceName')

        if m.get('DbResourceSpec') is not None:
            self.db_resource_spec = m.get('DbResourceSpec')

        if m.get('DifyInstanceId') is not None:
            self.dify_instance_id = m.get('DifyInstanceId')

        if m.get('DifyInstanceName') is not None:
            self.dify_instance_name = m.get('DifyInstanceName')

        if m.get('Edition') is not None:
            self.edition = m.get('Edition')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('KvStoreResourceId') is not None:
            self.kv_store_resource_id = m.get('KvStoreResourceId')

        if m.get('KvStoreResourceName') is not None:
            self.kv_store_resource_name = m.get('KvStoreResourceName')

        if m.get('KvStoreResourceSpec') is not None:
            self.kv_store_resource_spec = m.get('KvStoreResourceSpec')

        if m.get('MajorVersion') is not None:
            self.major_version = m.get('MajorVersion')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Replicas') is not None:
            self.replicas = m.get('Replicas')

        if m.get('ResourceQuota') is not None:
            self.resource_quota = m.get('ResourceQuota')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VectordbResourceId') is not None:
            self.vectordb_resource_id = m.get('VectordbResourceId')

        if m.get('VectordbResourceName') is not None:
            self.vectordb_resource_name = m.get('VectordbResourceName')

        if m.get('VectordbResourceSpec') is not None:
            self.vectordb_resource_spec = m.get('VectordbResourceSpec')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

