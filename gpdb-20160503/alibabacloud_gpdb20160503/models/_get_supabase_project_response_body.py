# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSupabaseProjectResponseBody(DaraModel):
    def __init__(
        self,
        applied_idle_time_hours: str = None,
        auto_scale: str = None,
        create_time: str = None,
        dbsecurity_ip_list: str = None,
        dashboard_password: str = None,
        dashboard_user_name: str = None,
        disk_performance_level: str = None,
        elastic_max_cu: float = None,
        elastic_min_cu: float = None,
        enable_dynamic_elastic: bool = None,
        enable_ha: bool = None,
        enable_multi_tenant: bool = None,
        engine: str = None,
        engine_version: str = None,
        eni: str = None,
        instance_version: str = None,
        lightweight: str = None,
        pay_type: str = None,
        private_connect_url: str = None,
        project_description: str = None,
        project_id: str = None,
        project_name: str = None,
        project_spec: str = None,
        public_connect_url: str = None,
        region_id: str = None,
        request_id: str = None,
        security_ip_list: str = None,
        status: str = None,
        storage_size: int = None,
        storage_type: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
        zone_id: str = None,
    ):
        # The automatic pause time.
        self.applied_idle_time_hours = applied_idle_time_hours
        # Indicates whether the **auto-pause and resume** feature is enabled. Valid values:
        # - true: enabled. After this feature is enabled, Supabase automatically pauses and resumes the instance based on traffic.
        # - false: disabled. After this feature is disabled, the auto-pause and resume feature of Supabase is turned off.
        self.auto_scale = auto_scale
        # The time when the instance was created.
        self.create_time = create_time
        # The database whitelist.
        self.dbsecurity_ip_list = dbsecurity_ip_list
        # The password for the Supabase Dashboard. This parameter is not used.
        self.dashboard_password = dashboard_password
        # The username for the Supabase Dashboard. This parameter is not used.
        self.dashboard_user_name = dashboard_user_name
        # The performance level (PL) of the cloud disk. Valid values:
        # - PL0
        # - PL1
        self.disk_performance_level = disk_performance_level
        # The upper limit of the dynamic elastic capacity. Unit: CU.
        self.elastic_max_cu = elastic_max_cu
        # The lower limit of the dynamic elastic capacity. Unit: CU.
        self.elastic_min_cu = elastic_min_cu
        # Indicates whether dynamic elastic scaling is enabled for the instance. A value of true indicates that dynamic elastic scaling is enabled, and a value of false indicates that dynamic elastic scaling is disabled.
        self.enable_dynamic_elastic = enable_dynamic_elastic
        # Indicates whether high availability is enabled for the instance. A value of true indicates that high availability is enabled, and a value of false indicates that high availability is disabled. This field is omitted when the status cannot be obtained.
        self.enable_ha = enable_ha
        # Indicates whether the multi-tenant mode is enabled for the instance. A value of true indicates that the mode is enabled, and a value of false indicates that the mode is disabled.
        self.enable_multi_tenant = enable_multi_tenant
        # The type of the database engine.
        self.engine = engine
        # The DPI engine version.
        self.engine_version = engine_version
        # The ID of the elastic network interface controller (NIC).
        self.eni = eni
        # The current version of the instance.
        self.instance_version = instance_version
        # Indicates whether the project is a lightweight project.
        self.lightweight = lightweight
        # The billing method. Valid values:
        # - POSTPAY: pay-as-you-go.
        # - PREPAY: subscription.
        self.pay_type = pay_type
        # The internal network connection string for the Supabase Dashboard.
        self.private_connect_url = private_connect_url
        # The detailed description of the Supabase project.
        self.project_description = project_description
        # The instance ID of the Supabase instance.
        self.project_id = project_id
        # The name of the Supabase project.
        self.project_name = project_name
        # The specifications of the Supabase instance.
        self.project_spec = project_spec
        # The public network connection string for the Supabase Dashboard.
        self.public_connect_url = public_connect_url
        # The region ID.
        # > You can call the [DescribeRegions](https://help.aliyun.com/document_detail/86912.html) operation to query available region IDs.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The IP addresses in the IP whitelist, separated by commas.
        self.security_ip_list = security_ip_list
        # The status of the Supabase instance.
        self.status = status
        # The size of the storage space. Unit: GB.
        self.storage_size = storage_size
        # The storage type. Valid values:
        # - **cloud_essd_pl0**
        # - **cloud_essd_pl1**
        # - **cloud_essd_pl2**
        # - **cloud_essd_pl3**
        self.storage_type = storage_type
        # The vSwitch ID. This parameter is required if the VPC ID is specified.
        self.v_switch_id = v_switch_id
        # The VPC ID.
        # > - You can call the [DescribeRdsVpcs](https://help.aliyun.com/document_detail/208327.html) operation to query available VPC IDs.
        # > - This parameter is required.
        self.vpc_id = vpc_id
        # The zone ID.
        # > You can call the [DescribeRegions](https://help.aliyun.com/document_detail/86912.html) operation to query available zone IDs.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_idle_time_hours is not None:
            result['AppliedIdleTimeHours'] = self.applied_idle_time_hours

        if self.auto_scale is not None:
            result['AutoScale'] = self.auto_scale

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dbsecurity_ip_list is not None:
            result['DBSecurityIpList'] = self.dbsecurity_ip_list

        if self.dashboard_password is not None:
            result['DashboardPassword'] = self.dashboard_password

        if self.dashboard_user_name is not None:
            result['DashboardUserName'] = self.dashboard_user_name

        if self.disk_performance_level is not None:
            result['DiskPerformanceLevel'] = self.disk_performance_level

        if self.elastic_max_cu is not None:
            result['ElasticMaxCu'] = self.elastic_max_cu

        if self.elastic_min_cu is not None:
            result['ElasticMinCu'] = self.elastic_min_cu

        if self.enable_dynamic_elastic is not None:
            result['EnableDynamicElastic'] = self.enable_dynamic_elastic

        if self.enable_ha is not None:
            result['EnableHA'] = self.enable_ha

        if self.enable_multi_tenant is not None:
            result['EnableMultiTenant'] = self.enable_multi_tenant

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.eni is not None:
            result['Eni'] = self.eni

        if self.instance_version is not None:
            result['InstanceVersion'] = self.instance_version

        if self.lightweight is not None:
            result['Lightweight'] = self.lightweight

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.private_connect_url is not None:
            result['PrivateConnectUrl'] = self.private_connect_url

        if self.project_description is not None:
            result['ProjectDescription'] = self.project_description

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.project_spec is not None:
            result['ProjectSpec'] = self.project_spec

        if self.public_connect_url is not None:
            result['PublicConnectUrl'] = self.public_connect_url

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.security_ip_list is not None:
            result['SecurityIpList'] = self.security_ip_list

        if self.status is not None:
            result['Status'] = self.status

        if self.storage_size is not None:
            result['StorageSize'] = self.storage_size

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppliedIdleTimeHours') is not None:
            self.applied_idle_time_hours = m.get('AppliedIdleTimeHours')

        if m.get('AutoScale') is not None:
            self.auto_scale = m.get('AutoScale')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DBSecurityIpList') is not None:
            self.dbsecurity_ip_list = m.get('DBSecurityIpList')

        if m.get('DashboardPassword') is not None:
            self.dashboard_password = m.get('DashboardPassword')

        if m.get('DashboardUserName') is not None:
            self.dashboard_user_name = m.get('DashboardUserName')

        if m.get('DiskPerformanceLevel') is not None:
            self.disk_performance_level = m.get('DiskPerformanceLevel')

        if m.get('ElasticMaxCu') is not None:
            self.elastic_max_cu = m.get('ElasticMaxCu')

        if m.get('ElasticMinCu') is not None:
            self.elastic_min_cu = m.get('ElasticMinCu')

        if m.get('EnableDynamicElastic') is not None:
            self.enable_dynamic_elastic = m.get('EnableDynamicElastic')

        if m.get('EnableHA') is not None:
            self.enable_ha = m.get('EnableHA')

        if m.get('EnableMultiTenant') is not None:
            self.enable_multi_tenant = m.get('EnableMultiTenant')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('Eni') is not None:
            self.eni = m.get('Eni')

        if m.get('InstanceVersion') is not None:
            self.instance_version = m.get('InstanceVersion')

        if m.get('Lightweight') is not None:
            self.lightweight = m.get('Lightweight')

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('PrivateConnectUrl') is not None:
            self.private_connect_url = m.get('PrivateConnectUrl')

        if m.get('ProjectDescription') is not None:
            self.project_description = m.get('ProjectDescription')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('ProjectSpec') is not None:
            self.project_spec = m.get('ProjectSpec')

        if m.get('PublicConnectUrl') is not None:
            self.public_connect_url = m.get('PublicConnectUrl')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecurityIpList') is not None:
            self.security_ip_list = m.get('SecurityIpList')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StorageSize') is not None:
            self.storage_size = m.get('StorageSize')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

