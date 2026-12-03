# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_smc20190601 import models as main_models
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'smc'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'central'
        self.check_config(config)
        self._endpoint = self.get_endpoint('smc', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

    def get_endpoint(
        self,
        product_id: str,
        region_id: str,
        endpoint_rule: str,
        network: str,
        suffix: str,
        endpoint_map: Dict[str, str],
        endpoint: str,
    ) -> str:
        if not DaraCore.is_null(endpoint):
            return endpoint
        if not DaraCore.is_null(endpoint_map) and not DaraCore.is_null(endpoint_map.get(region_id)):
            return endpoint_map.get(region_id)
        return Utils.get_endpoint_rules(product_id, region_id, endpoint_rule, network, suffix)

    def associate_source_servers_with_options(
        self,
        request: main_models.AssociateSourceServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssociateSourceServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AssociateSourceServers',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssociateSourceServersResponse(),
            self.call_api(params, req, runtime)
        )

    async def associate_source_servers_with_options_async(
        self,
        request: main_models.AssociateSourceServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssociateSourceServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AssociateSourceServers',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssociateSourceServersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def associate_source_servers(
        self,
        request: main_models.AssociateSourceServersRequest,
    ) -> main_models.AssociateSourceServersResponse:
        runtime = RuntimeOptions()
        return self.associate_source_servers_with_options(request, runtime)

    async def associate_source_servers_async(
        self,
        request: main_models.AssociateSourceServersRequest,
    ) -> main_models.AssociateSourceServersResponse:
        runtime = RuntimeOptions()
        return await self.associate_source_servers_with_options_async(request, runtime)

    def create_access_token_with_options(
        self,
        request: main_models.CreateAccessTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAccessTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.count):
            query['Count'] = request.count
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.time_to_live_in_days):
            query['TimeToLiveInDays'] = request.time_to_live_in_days
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAccessToken',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAccessTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_access_token_with_options_async(
        self,
        request: main_models.CreateAccessTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAccessTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.count):
            query['Count'] = request.count
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.time_to_live_in_days):
            query['TimeToLiveInDays'] = request.time_to_live_in_days
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAccessToken',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAccessTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_access_token(
        self,
        request: main_models.CreateAccessTokenRequest,
    ) -> main_models.CreateAccessTokenResponse:
        runtime = RuntimeOptions()
        return self.create_access_token_with_options(request, runtime)

    async def create_access_token_async(
        self,
        request: main_models.CreateAccessTokenRequest,
    ) -> main_models.CreateAccessTokenResponse:
        runtime = RuntimeOptions()
        return await self.create_access_token_with_options_async(request, runtime)

    def create_cross_zone_migration_job_with_options(
        self,
        request: main_models.CreateCrossZoneMigrationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCrossZoneMigrationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auto_pay):
            query['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.disk):
            query['Disk'] = request.disk
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.target_instance_type):
            query['TargetInstanceType'] = request.target_instance_type
        if not DaraCore.is_null(request.target_vswitch_id):
            query['TargetVSwitchId'] = request.target_vswitch_id
        if not DaraCore.is_null(request.target_zone_id):
            query['TargetZoneId'] = request.target_zone_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCrossZoneMigrationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCrossZoneMigrationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_cross_zone_migration_job_with_options_async(
        self,
        request: main_models.CreateCrossZoneMigrationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCrossZoneMigrationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auto_pay):
            query['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.disk):
            query['Disk'] = request.disk
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.target_instance_type):
            query['TargetInstanceType'] = request.target_instance_type
        if not DaraCore.is_null(request.target_vswitch_id):
            query['TargetVSwitchId'] = request.target_vswitch_id
        if not DaraCore.is_null(request.target_zone_id):
            query['TargetZoneId'] = request.target_zone_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCrossZoneMigrationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCrossZoneMigrationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_cross_zone_migration_job(
        self,
        request: main_models.CreateCrossZoneMigrationJobRequest,
    ) -> main_models.CreateCrossZoneMigrationJobResponse:
        runtime = RuntimeOptions()
        return self.create_cross_zone_migration_job_with_options(request, runtime)

    async def create_cross_zone_migration_job_async(
        self,
        request: main_models.CreateCrossZoneMigrationJobRequest,
    ) -> main_models.CreateCrossZoneMigrationJobResponse:
        runtime = RuntimeOptions()
        return await self.create_cross_zone_migration_job_with_options_async(request, runtime)

    def create_replication_job_with_options(
        self,
        request: main_models.CreateReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.container_namespace):
            query['ContainerNamespace'] = request.container_namespace
        if not DaraCore.is_null(request.container_repository):
            query['ContainerRepository'] = request.container_repository
        if not DaraCore.is_null(request.container_tag):
            query['ContainerTag'] = request.container_tag
        if not DaraCore.is_null(request.data_disk):
            query['DataDisk'] = request.data_disk
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.disks):
            query['Disks'] = request.disks
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.image_name):
            query['ImageName'] = request.image_name
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_ram_role):
            query['InstanceRamRole'] = request.instance_ram_role
        if not DaraCore.is_null(request.instance_type):
            query['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.launch_parameters):
            query['LaunchParameters'] = request.launch_parameters
        if not DaraCore.is_null(request.launch_template_id):
            query['LaunchTemplateId'] = request.launch_template_id
        if not DaraCore.is_null(request.launch_template_version):
            query['LaunchTemplateVersion'] = request.launch_template_version
        if not DaraCore.is_null(request.license_type):
            query['LicenseType'] = request.license_type
        if not DaraCore.is_null(request.max_number_of_image_to_keep):
            query['MaxNumberOfImageToKeep'] = request.max_number_of_image_to_keep
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.net_mode):
            query['NetMode'] = request.net_mode
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.replication_parameters):
            query['ReplicationParameters'] = request.replication_parameters
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.run_once):
            query['RunOnce'] = request.run_once
        if not DaraCore.is_null(request.scheduled_start_time):
            query['ScheduledStartTime'] = request.scheduled_start_time
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.system_disk_part):
            query['SystemDiskPart'] = request.system_disk_part
        if not DaraCore.is_null(request.system_disk_size):
            query['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        if not DaraCore.is_null(request.valid_time):
            query['ValidTime'] = request.valid_time
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateReplicationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_replication_job_with_options_async(
        self,
        request: main_models.CreateReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.container_namespace):
            query['ContainerNamespace'] = request.container_namespace
        if not DaraCore.is_null(request.container_repository):
            query['ContainerRepository'] = request.container_repository
        if not DaraCore.is_null(request.container_tag):
            query['ContainerTag'] = request.container_tag
        if not DaraCore.is_null(request.data_disk):
            query['DataDisk'] = request.data_disk
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.disks):
            query['Disks'] = request.disks
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.image_name):
            query['ImageName'] = request.image_name
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_ram_role):
            query['InstanceRamRole'] = request.instance_ram_role
        if not DaraCore.is_null(request.instance_type):
            query['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.launch_parameters):
            query['LaunchParameters'] = request.launch_parameters
        if not DaraCore.is_null(request.launch_template_id):
            query['LaunchTemplateId'] = request.launch_template_id
        if not DaraCore.is_null(request.launch_template_version):
            query['LaunchTemplateVersion'] = request.launch_template_version
        if not DaraCore.is_null(request.license_type):
            query['LicenseType'] = request.license_type
        if not DaraCore.is_null(request.max_number_of_image_to_keep):
            query['MaxNumberOfImageToKeep'] = request.max_number_of_image_to_keep
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.net_mode):
            query['NetMode'] = request.net_mode
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.replication_parameters):
            query['ReplicationParameters'] = request.replication_parameters
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.run_once):
            query['RunOnce'] = request.run_once
        if not DaraCore.is_null(request.scheduled_start_time):
            query['ScheduledStartTime'] = request.scheduled_start_time
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.system_disk_part):
            query['SystemDiskPart'] = request.system_disk_part
        if not DaraCore.is_null(request.system_disk_size):
            query['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        if not DaraCore.is_null(request.valid_time):
            query['ValidTime'] = request.valid_time
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateReplicationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_replication_job(
        self,
        request: main_models.CreateReplicationJobRequest,
    ) -> main_models.CreateReplicationJobResponse:
        runtime = RuntimeOptions()
        return self.create_replication_job_with_options(request, runtime)

    async def create_replication_job_async(
        self,
        request: main_models.CreateReplicationJobRequest,
    ) -> main_models.CreateReplicationJobResponse:
        runtime = RuntimeOptions()
        return await self.create_replication_job_with_options_async(request, runtime)

    def create_workgroup_with_options(
        self,
        request: main_models.CreateWorkgroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkgroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkgroup',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkgroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_workgroup_with_options_async(
        self,
        request: main_models.CreateWorkgroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkgroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkgroup',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkgroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_workgroup(
        self,
        request: main_models.CreateWorkgroupRequest,
    ) -> main_models.CreateWorkgroupResponse:
        runtime = RuntimeOptions()
        return self.create_workgroup_with_options(request, runtime)

    async def create_workgroup_async(
        self,
        request: main_models.CreateWorkgroupRequest,
    ) -> main_models.CreateWorkgroupResponse:
        runtime = RuntimeOptions()
        return await self.create_workgroup_with_options_async(request, runtime)

    def cut_over_replication_job_with_options(
        self,
        request: main_models.CutOverReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CutOverReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.sync_data):
            query['SyncData'] = request.sync_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CutOverReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CutOverReplicationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def cut_over_replication_job_with_options_async(
        self,
        request: main_models.CutOverReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CutOverReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.sync_data):
            query['SyncData'] = request.sync_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CutOverReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CutOverReplicationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cut_over_replication_job(
        self,
        request: main_models.CutOverReplicationJobRequest,
    ) -> main_models.CutOverReplicationJobResponse:
        runtime = RuntimeOptions()
        return self.cut_over_replication_job_with_options(request, runtime)

    async def cut_over_replication_job_async(
        self,
        request: main_models.CutOverReplicationJobRequest,
    ) -> main_models.CutOverReplicationJobResponse:
        runtime = RuntimeOptions()
        return await self.cut_over_replication_job_with_options_async(request, runtime)

    def delete_access_token_with_options(
        self,
        request: main_models.DeleteAccessTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAccessTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_id):
            query['AccessTokenId'] = request.access_token_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAccessToken',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAccessTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_access_token_with_options_async(
        self,
        request: main_models.DeleteAccessTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAccessTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_id):
            query['AccessTokenId'] = request.access_token_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAccessToken',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAccessTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_access_token(
        self,
        request: main_models.DeleteAccessTokenRequest,
    ) -> main_models.DeleteAccessTokenResponse:
        runtime = RuntimeOptions()
        return self.delete_access_token_with_options(request, runtime)

    async def delete_access_token_async(
        self,
        request: main_models.DeleteAccessTokenRequest,
    ) -> main_models.DeleteAccessTokenResponse:
        runtime = RuntimeOptions()
        return await self.delete_access_token_with_options_async(request, runtime)

    def delete_replication_job_with_options(
        self,
        request: main_models.DeleteReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteReplicationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_replication_job_with_options_async(
        self,
        request: main_models.DeleteReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteReplicationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_replication_job(
        self,
        request: main_models.DeleteReplicationJobRequest,
    ) -> main_models.DeleteReplicationJobResponse:
        runtime = RuntimeOptions()
        return self.delete_replication_job_with_options(request, runtime)

    async def delete_replication_job_async(
        self,
        request: main_models.DeleteReplicationJobRequest,
    ) -> main_models.DeleteReplicationJobResponse:
        runtime = RuntimeOptions()
        return await self.delete_replication_job_with_options_async(request, runtime)

    def delete_source_server_with_options(
        self,
        request: main_models.DeleteSourceServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSourceServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSourceServer',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSourceServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_source_server_with_options_async(
        self,
        request: main_models.DeleteSourceServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSourceServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSourceServer',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSourceServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_source_server(
        self,
        request: main_models.DeleteSourceServerRequest,
    ) -> main_models.DeleteSourceServerResponse:
        runtime = RuntimeOptions()
        return self.delete_source_server_with_options(request, runtime)

    async def delete_source_server_async(
        self,
        request: main_models.DeleteSourceServerRequest,
    ) -> main_models.DeleteSourceServerResponse:
        runtime = RuntimeOptions()
        return await self.delete_source_server_with_options_async(request, runtime)

    def delete_workgroup_with_options(
        self,
        request: main_models.DeleteWorkgroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkgroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkgroup',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkgroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_workgroup_with_options_async(
        self,
        request: main_models.DeleteWorkgroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkgroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkgroup',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkgroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_workgroup(
        self,
        request: main_models.DeleteWorkgroupRequest,
    ) -> main_models.DeleteWorkgroupResponse:
        runtime = RuntimeOptions()
        return self.delete_workgroup_with_options(request, runtime)

    async def delete_workgroup_async(
        self,
        request: main_models.DeleteWorkgroupRequest,
    ) -> main_models.DeleteWorkgroupResponse:
        runtime = RuntimeOptions()
        return await self.delete_workgroup_with_options_async(request, runtime)

    def describe_replication_jobs_with_options(
        self,
        request: main_models.DescribeReplicationJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeReplicationJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.business_status):
            query['BusinessStatus'] = request.business_status
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeReplicationJobs',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeReplicationJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_replication_jobs_with_options_async(
        self,
        request: main_models.DescribeReplicationJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeReplicationJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.business_status):
            query['BusinessStatus'] = request.business_status
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeReplicationJobs',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeReplicationJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_replication_jobs(
        self,
        request: main_models.DescribeReplicationJobsRequest,
    ) -> main_models.DescribeReplicationJobsResponse:
        runtime = RuntimeOptions()
        return self.describe_replication_jobs_with_options(request, runtime)

    async def describe_replication_jobs_async(
        self,
        request: main_models.DescribeReplicationJobsRequest,
    ) -> main_models.DescribeReplicationJobsResponse:
        runtime = RuntimeOptions()
        return await self.describe_replication_jobs_with_options_async(request, runtime)

    def describe_source_servers_with_options(
        self,
        request: main_models.DescribeSourceServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSourceServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.related_job_type):
            query['RelatedJobType'] = request.related_job_type
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.state):
            query['State'] = request.state
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSourceServers',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSourceServersResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_source_servers_with_options_async(
        self,
        request: main_models.DescribeSourceServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSourceServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.related_job_type):
            query['RelatedJobType'] = request.related_job_type
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.state):
            query['State'] = request.state
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSourceServers',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSourceServersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_source_servers(
        self,
        request: main_models.DescribeSourceServersRequest,
    ) -> main_models.DescribeSourceServersResponse:
        runtime = RuntimeOptions()
        return self.describe_source_servers_with_options(request, runtime)

    async def describe_source_servers_async(
        self,
        request: main_models.DescribeSourceServersRequest,
    ) -> main_models.DescribeSourceServersResponse:
        runtime = RuntimeOptions()
        return await self.describe_source_servers_with_options_async(request, runtime)

    def describe_workgroups_with_options(
        self,
        request: main_models.DescribeWorkgroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWorkgroupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWorkgroups',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWorkgroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_workgroups_with_options_async(
        self,
        request: main_models.DescribeWorkgroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWorkgroupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWorkgroups',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWorkgroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_workgroups(
        self,
        request: main_models.DescribeWorkgroupsRequest,
    ) -> main_models.DescribeWorkgroupsResponse:
        runtime = RuntimeOptions()
        return self.describe_workgroups_with_options(request, runtime)

    async def describe_workgroups_async(
        self,
        request: main_models.DescribeWorkgroupsRequest,
    ) -> main_models.DescribeWorkgroupsResponse:
        runtime = RuntimeOptions()
        return await self.describe_workgroups_with_options_async(request, runtime)

    def disable_access_token_with_options(
        self,
        request: main_models.DisableAccessTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableAccessTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_id):
            query['AccessTokenId'] = request.access_token_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableAccessToken',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableAccessTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_access_token_with_options_async(
        self,
        request: main_models.DisableAccessTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableAccessTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_id):
            query['AccessTokenId'] = request.access_token_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableAccessToken',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableAccessTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_access_token(
        self,
        request: main_models.DisableAccessTokenRequest,
    ) -> main_models.DisableAccessTokenResponse:
        runtime = RuntimeOptions()
        return self.disable_access_token_with_options(request, runtime)

    async def disable_access_token_async(
        self,
        request: main_models.DisableAccessTokenRequest,
    ) -> main_models.DisableAccessTokenResponse:
        runtime = RuntimeOptions()
        return await self.disable_access_token_with_options_async(request, runtime)

    def disassociate_source_servers_with_options(
        self,
        request: main_models.DisassociateSourceServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisassociateSourceServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisassociateSourceServers',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisassociateSourceServersResponse(),
            self.call_api(params, req, runtime)
        )

    async def disassociate_source_servers_with_options_async(
        self,
        request: main_models.DisassociateSourceServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisassociateSourceServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisassociateSourceServers',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisassociateSourceServersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disassociate_source_servers(
        self,
        request: main_models.DisassociateSourceServersRequest,
    ) -> main_models.DisassociateSourceServersResponse:
        runtime = RuntimeOptions()
        return self.disassociate_source_servers_with_options(request, runtime)

    async def disassociate_source_servers_async(
        self,
        request: main_models.DisassociateSourceServersRequest,
    ) -> main_models.DisassociateSourceServersResponse:
        runtime = RuntimeOptions()
        return await self.disassociate_source_servers_with_options_async(request, runtime)

    def list_access_tokens_with_options(
        self,
        request: main_models.ListAccessTokensRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAccessTokensResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_id):
            query['AccessTokenId'] = request.access_token_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAccessTokens',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAccessTokensResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_access_tokens_with_options_async(
        self,
        request: main_models.ListAccessTokensRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAccessTokensResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_id):
            query['AccessTokenId'] = request.access_token_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAccessTokens',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAccessTokensResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_access_tokens(
        self,
        request: main_models.ListAccessTokensRequest,
    ) -> main_models.ListAccessTokensResponse:
        runtime = RuntimeOptions()
        return self.list_access_tokens_with_options(request, runtime)

    async def list_access_tokens_async(
        self,
        request: main_models.ListAccessTokensRequest,
    ) -> main_models.ListAccessTokensResponse:
        runtime = RuntimeOptions()
        return await self.list_access_tokens_with_options_async(request, runtime)

    def list_tag_resources_with_options(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tag_resources_with_options_async(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tag_resources(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        return self.list_tag_resources_with_options(request, runtime)

    async def list_tag_resources_async(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_tag_resources_with_options_async(request, runtime)

    def modify_replication_job_attribute_with_options(
        self,
        request: main_models.ModifyReplicationJobAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyReplicationJobAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.container_namespace):
            query['ContainerNamespace'] = request.container_namespace
        if not DaraCore.is_null(request.container_repository):
            query['ContainerRepository'] = request.container_repository
        if not DaraCore.is_null(request.container_tag):
            query['ContainerTag'] = request.container_tag
        if not DaraCore.is_null(request.data_disk):
            query['DataDisk'] = request.data_disk
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.image_name):
            query['ImageName'] = request.image_name
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_ram_role):
            query['InstanceRamRole'] = request.instance_ram_role
        if not DaraCore.is_null(request.instance_type):
            query['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.launch_parameters):
            query['LaunchParameters'] = request.launch_parameters
        if not DaraCore.is_null(request.launch_template_id):
            query['LaunchTemplateId'] = request.launch_template_id
        if not DaraCore.is_null(request.launch_template_version):
            query['LaunchTemplateVersion'] = request.launch_template_version
        if not DaraCore.is_null(request.max_number_of_image_to_keep):
            query['MaxNumberOfImageToKeep'] = request.max_number_of_image_to_keep
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.net_mode):
            query['NetMode'] = request.net_mode
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.replication_parameters):
            query['ReplicationParameters'] = request.replication_parameters
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.scheduled_start_time):
            query['ScheduledStartTime'] = request.scheduled_start_time
        if not DaraCore.is_null(request.system_disk_part):
            query['SystemDiskPart'] = request.system_disk_part
        if not DaraCore.is_null(request.system_disk_size):
            query['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        if not DaraCore.is_null(request.valid_time):
            query['ValidTime'] = request.valid_time
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyReplicationJobAttribute',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyReplicationJobAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_replication_job_attribute_with_options_async(
        self,
        request: main_models.ModifyReplicationJobAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyReplicationJobAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.container_namespace):
            query['ContainerNamespace'] = request.container_namespace
        if not DaraCore.is_null(request.container_repository):
            query['ContainerRepository'] = request.container_repository
        if not DaraCore.is_null(request.container_tag):
            query['ContainerTag'] = request.container_tag
        if not DaraCore.is_null(request.data_disk):
            query['DataDisk'] = request.data_disk
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.image_name):
            query['ImageName'] = request.image_name
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_ram_role):
            query['InstanceRamRole'] = request.instance_ram_role
        if not DaraCore.is_null(request.instance_type):
            query['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.launch_parameters):
            query['LaunchParameters'] = request.launch_parameters
        if not DaraCore.is_null(request.launch_template_id):
            query['LaunchTemplateId'] = request.launch_template_id
        if not DaraCore.is_null(request.launch_template_version):
            query['LaunchTemplateVersion'] = request.launch_template_version
        if not DaraCore.is_null(request.max_number_of_image_to_keep):
            query['MaxNumberOfImageToKeep'] = request.max_number_of_image_to_keep
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.net_mode):
            query['NetMode'] = request.net_mode
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.replication_parameters):
            query['ReplicationParameters'] = request.replication_parameters
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.scheduled_start_time):
            query['ScheduledStartTime'] = request.scheduled_start_time
        if not DaraCore.is_null(request.system_disk_part):
            query['SystemDiskPart'] = request.system_disk_part
        if not DaraCore.is_null(request.system_disk_size):
            query['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        if not DaraCore.is_null(request.valid_time):
            query['ValidTime'] = request.valid_time
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyReplicationJobAttribute',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyReplicationJobAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_replication_job_attribute(
        self,
        request: main_models.ModifyReplicationJobAttributeRequest,
    ) -> main_models.ModifyReplicationJobAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_replication_job_attribute_with_options(request, runtime)

    async def modify_replication_job_attribute_async(
        self,
        request: main_models.ModifyReplicationJobAttributeRequest,
    ) -> main_models.ModifyReplicationJobAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_replication_job_attribute_with_options_async(request, runtime)

    def modify_source_server_attribute_with_options(
        self,
        request: main_models.ModifySourceServerAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifySourceServerAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifySourceServerAttribute',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifySourceServerAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_source_server_attribute_with_options_async(
        self,
        request: main_models.ModifySourceServerAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifySourceServerAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifySourceServerAttribute',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifySourceServerAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_source_server_attribute(
        self,
        request: main_models.ModifySourceServerAttributeRequest,
    ) -> main_models.ModifySourceServerAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_source_server_attribute_with_options(request, runtime)

    async def modify_source_server_attribute_async(
        self,
        request: main_models.ModifySourceServerAttributeRequest,
    ) -> main_models.ModifySourceServerAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_source_server_attribute_with_options_async(request, runtime)

    def modify_workgroup_attribute_with_options(
        self,
        request: main_models.ModifyWorkgroupAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWorkgroupAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWorkgroupAttribute',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWorkgroupAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_workgroup_attribute_with_options_async(
        self,
        request: main_models.ModifyWorkgroupAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWorkgroupAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.workgroup_id):
            query['WorkgroupId'] = request.workgroup_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWorkgroupAttribute',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWorkgroupAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_workgroup_attribute(
        self,
        request: main_models.ModifyWorkgroupAttributeRequest,
    ) -> main_models.ModifyWorkgroupAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_workgroup_attribute_with_options(request, runtime)

    async def modify_workgroup_attribute_async(
        self,
        request: main_models.ModifyWorkgroupAttributeRequest,
    ) -> main_models.ModifyWorkgroupAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_workgroup_attribute_with_options_async(request, runtime)

    def start_replication_job_with_options(
        self,
        request: main_models.StartReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartReplicationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_replication_job_with_options_async(
        self,
        request: main_models.StartReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartReplicationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_replication_job(
        self,
        request: main_models.StartReplicationJobRequest,
    ) -> main_models.StartReplicationJobResponse:
        runtime = RuntimeOptions()
        return self.start_replication_job_with_options(request, runtime)

    async def start_replication_job_async(
        self,
        request: main_models.StartReplicationJobRequest,
    ) -> main_models.StartReplicationJobResponse:
        runtime = RuntimeOptions()
        return await self.start_replication_job_with_options_async(request, runtime)

    def stop_replication_job_with_options(
        self,
        request: main_models.StopReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopReplicationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_replication_job_with_options_async(
        self,
        request: main_models.StopReplicationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopReplicationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopReplicationJob',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopReplicationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_replication_job(
        self,
        request: main_models.StopReplicationJobRequest,
    ) -> main_models.StopReplicationJobResponse:
        runtime = RuntimeOptions()
        return self.stop_replication_job_with_options(request, runtime)

    async def stop_replication_job_async(
        self,
        request: main_models.StopReplicationJobRequest,
    ) -> main_models.StopReplicationJobResponse:
        runtime = RuntimeOptions()
        return await self.stop_replication_job_with_options_async(request, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def tag_resources_with_options_async(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def tag_resources(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        return self.tag_resources_with_options(request, runtime)

    async def tag_resources_async(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.tag_resources_with_options_async(request, runtime)

    def untag_resources_with_options(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key):
            query['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def untag_resources_with_options_async(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key):
            query['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2019-06-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def untag_resources(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        return self.untag_resources_with_options(request, runtime)

    async def untag_resources_async(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.untag_resources_with_options_async(request, runtime)
