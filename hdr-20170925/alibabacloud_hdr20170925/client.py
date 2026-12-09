# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_hdr20170925 import models as main_models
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
        self._product_id = 'hdr'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('hdr', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_protection_entities_into_group_with_options(
        self,
        request: main_models.AddProtectionEntitiesIntoGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddProtectionEntitiesIntoGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_port):
            body['AgentPort'] = request.agent_port
        if not DaraCore.is_null(request.deletion_protection):
            body['DeletionProtection'] = request.deletion_protection
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.instance_ids):
            body['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.storage_set_id):
            body['StorageSetId'] = request.storage_set_id
        if not DaraCore.is_null(request.storage_set_partition_number):
            body['StorageSetPartitionNumber'] = request.storage_set_partition_number
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddProtectionEntitiesIntoGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddProtectionEntitiesIntoGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_protection_entities_into_group_with_options_async(
        self,
        request: main_models.AddProtectionEntitiesIntoGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddProtectionEntitiesIntoGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_port):
            body['AgentPort'] = request.agent_port
        if not DaraCore.is_null(request.deletion_protection):
            body['DeletionProtection'] = request.deletion_protection
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.instance_ids):
            body['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.storage_set_id):
            body['StorageSetId'] = request.storage_set_id
        if not DaraCore.is_null(request.storage_set_partition_number):
            body['StorageSetPartitionNumber'] = request.storage_set_partition_number
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddProtectionEntitiesIntoGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddProtectionEntitiesIntoGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_protection_entities_into_group(
        self,
        request: main_models.AddProtectionEntitiesIntoGroupRequest,
    ) -> main_models.AddProtectionEntitiesIntoGroupResponse:
        runtime = RuntimeOptions()
        return self.add_protection_entities_into_group_with_options(request, runtime)

    async def add_protection_entities_into_group_async(
        self,
        request: main_models.AddProtectionEntitiesIntoGroupRequest,
    ) -> main_models.AddProtectionEntitiesIntoGroupResponse:
        runtime = RuntimeOptions()
        return await self.add_protection_entities_into_group_with_options_async(request, runtime)

    def change_recovery_point_with_options(
        self,
        request: main_models.ChangeRecoveryPointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChangeRecoveryPointResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.eip_address_id):
            query['EipAddressId'] = request.eip_address_id
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_essd_performance_level):
            query['RecoveryEssdPerformanceLevel'] = request.recovery_essd_performance_level
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_point_time):
            query['RecoveryPointTime'] = request.recovery_point_time
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.recovery_use_essd):
            query['RecoveryUseEssd'] = request.recovery_use_essd
        if not DaraCore.is_null(request.recovery_use_ssd):
            query['RecoveryUseSsd'] = request.recovery_use_ssd
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeRecoveryPoint',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeRecoveryPointResponse(),
            self.call_api(params, req, runtime)
        )

    async def change_recovery_point_with_options_async(
        self,
        request: main_models.ChangeRecoveryPointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChangeRecoveryPointResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.eip_address_id):
            query['EipAddressId'] = request.eip_address_id
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_essd_performance_level):
            query['RecoveryEssdPerformanceLevel'] = request.recovery_essd_performance_level
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_point_time):
            query['RecoveryPointTime'] = request.recovery_point_time
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.recovery_use_essd):
            query['RecoveryUseEssd'] = request.recovery_use_essd
        if not DaraCore.is_null(request.recovery_use_ssd):
            query['RecoveryUseSsd'] = request.recovery_use_ssd
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeRecoveryPoint',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeRecoveryPointResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def change_recovery_point(
        self,
        request: main_models.ChangeRecoveryPointRequest,
    ) -> main_models.ChangeRecoveryPointResponse:
        runtime = RuntimeOptions()
        return self.change_recovery_point_with_options(request, runtime)

    async def change_recovery_point_async(
        self,
        request: main_models.ChangeRecoveryPointRequest,
    ) -> main_models.ChangeRecoveryPointResponse:
        runtime = RuntimeOptions()
        return await self.change_recovery_point_with_options_async(request, runtime)

    def commit_failover_with_options(
        self,
        request: main_models.CommitFailoverRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CommitFailoverResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CommitFailover',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CommitFailoverResponse(),
            self.call_api(params, req, runtime)
        )

    async def commit_failover_with_options_async(
        self,
        request: main_models.CommitFailoverRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CommitFailoverResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CommitFailover',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CommitFailoverResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def commit_failover(
        self,
        request: main_models.CommitFailoverRequest,
    ) -> main_models.CommitFailoverResponse:
        runtime = RuntimeOptions()
        return self.commit_failover_with_options(request, runtime)

    async def commit_failover_async(
        self,
        request: main_models.CommitFailoverRequest,
    ) -> main_models.CommitFailoverResponse:
        runtime = RuntimeOptions()
        return await self.commit_failover_with_options_async(request, runtime)

    def create_dr_site_pair_with_options(
        self,
        request: main_models.CreateDrSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDrSitePairResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_create_dr_vpc):
            body['AutoCreateDrVpc'] = request.auto_create_dr_vpc
        if not DaraCore.is_null(request.primary_site_cloud_id):
            body['PrimarySiteCloudId'] = request.primary_site_cloud_id
        if not DaraCore.is_null(request.primary_site_name):
            body['PrimarySiteName'] = request.primary_site_name
        if not DaraCore.is_null(request.primary_site_region_id):
            body['PrimarySiteRegionId'] = request.primary_site_region_id
        if not DaraCore.is_null(request.primary_site_type):
            body['PrimarySiteType'] = request.primary_site_type
        if not DaraCore.is_null(request.primary_site_vpc_id):
            body['PrimarySiteVpcId'] = request.primary_site_vpc_id
        if not DaraCore.is_null(request.primary_site_zone_id):
            body['PrimarySiteZoneId'] = request.primary_site_zone_id
        if not DaraCore.is_null(request.replication_type):
            body['ReplicationType'] = request.replication_type
        if not DaraCore.is_null(request.secondary_site_cloud_id):
            body['SecondarySiteCloudId'] = request.secondary_site_cloud_id
        if not DaraCore.is_null(request.secondary_site_name):
            body['SecondarySiteName'] = request.secondary_site_name
        if not DaraCore.is_null(request.secondary_site_region_id):
            body['SecondarySiteRegionId'] = request.secondary_site_region_id
        if not DaraCore.is_null(request.secondary_site_type):
            body['SecondarySiteType'] = request.secondary_site_type
        if not DaraCore.is_null(request.secondary_site_vpc_id):
            body['SecondarySiteVpcId'] = request.secondary_site_vpc_id
        if not DaraCore.is_null(request.secondary_site_zone_id):
            body['SecondarySiteZoneId'] = request.secondary_site_zone_id
        if not DaraCore.is_null(request.site_pair_type):
            body['SitePairType'] = request.site_pair_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDrSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDrSitePairResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dr_site_pair_with_options_async(
        self,
        request: main_models.CreateDrSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDrSitePairResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_create_dr_vpc):
            body['AutoCreateDrVpc'] = request.auto_create_dr_vpc
        if not DaraCore.is_null(request.primary_site_cloud_id):
            body['PrimarySiteCloudId'] = request.primary_site_cloud_id
        if not DaraCore.is_null(request.primary_site_name):
            body['PrimarySiteName'] = request.primary_site_name
        if not DaraCore.is_null(request.primary_site_region_id):
            body['PrimarySiteRegionId'] = request.primary_site_region_id
        if not DaraCore.is_null(request.primary_site_type):
            body['PrimarySiteType'] = request.primary_site_type
        if not DaraCore.is_null(request.primary_site_vpc_id):
            body['PrimarySiteVpcId'] = request.primary_site_vpc_id
        if not DaraCore.is_null(request.primary_site_zone_id):
            body['PrimarySiteZoneId'] = request.primary_site_zone_id
        if not DaraCore.is_null(request.replication_type):
            body['ReplicationType'] = request.replication_type
        if not DaraCore.is_null(request.secondary_site_cloud_id):
            body['SecondarySiteCloudId'] = request.secondary_site_cloud_id
        if not DaraCore.is_null(request.secondary_site_name):
            body['SecondarySiteName'] = request.secondary_site_name
        if not DaraCore.is_null(request.secondary_site_region_id):
            body['SecondarySiteRegionId'] = request.secondary_site_region_id
        if not DaraCore.is_null(request.secondary_site_type):
            body['SecondarySiteType'] = request.secondary_site_type
        if not DaraCore.is_null(request.secondary_site_vpc_id):
            body['SecondarySiteVpcId'] = request.secondary_site_vpc_id
        if not DaraCore.is_null(request.secondary_site_zone_id):
            body['SecondarySiteZoneId'] = request.secondary_site_zone_id
        if not DaraCore.is_null(request.site_pair_type):
            body['SitePairType'] = request.site_pair_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDrSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDrSitePairResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_dr_site_pair(
        self,
        request: main_models.CreateDrSitePairRequest,
    ) -> main_models.CreateDrSitePairResponse:
        runtime = RuntimeOptions()
        return self.create_dr_site_pair_with_options(request, runtime)

    async def create_dr_site_pair_async(
        self,
        request: main_models.CreateDrSitePairRequest,
    ) -> main_models.CreateDrSitePairResponse:
        runtime = RuntimeOptions()
        return await self.create_dr_site_pair_with_options_async(request, runtime)

    def create_network_mapping_with_options(
        self,
        request: main_models.CreateNetworkMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateNetworkMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.primary_infrastructure_id):
            body['PrimaryInfrastructureId'] = request.primary_infrastructure_id
        if not DaraCore.is_null(request.primary_network_id):
            body['PrimaryNetworkId'] = request.primary_network_id
        if not DaraCore.is_null(request.secondary_infrastructure_id):
            body['SecondaryInfrastructureId'] = request.secondary_infrastructure_id
        if not DaraCore.is_null(request.secondary_network_id):
            body['SecondaryNetworkId'] = request.secondary_network_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNetworkMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNetworkMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_network_mapping_with_options_async(
        self,
        request: main_models.CreateNetworkMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateNetworkMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.primary_infrastructure_id):
            body['PrimaryInfrastructureId'] = request.primary_infrastructure_id
        if not DaraCore.is_null(request.primary_network_id):
            body['PrimaryNetworkId'] = request.primary_network_id
        if not DaraCore.is_null(request.secondary_infrastructure_id):
            body['SecondaryInfrastructureId'] = request.secondary_infrastructure_id
        if not DaraCore.is_null(request.secondary_network_id):
            body['SecondaryNetworkId'] = request.secondary_network_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNetworkMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNetworkMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_network_mapping(
        self,
        request: main_models.CreateNetworkMappingRequest,
    ) -> main_models.CreateNetworkMappingResponse:
        runtime = RuntimeOptions()
        return self.create_network_mapping_with_options(request, runtime)

    async def create_network_mapping_async(
        self,
        request: main_models.CreateNetworkMappingRequest,
    ) -> main_models.CreateNetworkMappingResponse:
        runtime = RuntimeOptions()
        return await self.create_network_mapping_with_options_async(request, runtime)

    def create_protection_group_with_options(
        self,
        request: main_models.CreateProtectionGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProtectionGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dr_storage_set_id):
            body['DrStorageSetId'] = request.dr_storage_set_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.primary_infrastructure_id):
            body['PrimaryInfrastructureId'] = request.primary_infrastructure_id
        if not DaraCore.is_null(request.primary_zone_id):
            body['PrimaryZoneId'] = request.primary_zone_id
        if not DaraCore.is_null(request.product_storage_set_id):
            body['ProductStorageSetId'] = request.product_storage_set_id
        if not DaraCore.is_null(request.replica_bandwidth):
            body['ReplicaBandwidth'] = request.replica_bandwidth
        if not DaraCore.is_null(request.rpo):
            body['Rpo'] = request.rpo
        if not DaraCore.is_null(request.secondary_infrastructure_id):
            body['SecondaryInfrastructureId'] = request.secondary_infrastructure_id
        if not DaraCore.is_null(request.secondary_zone_id):
            body['SecondaryZoneId'] = request.secondary_zone_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateProtectionGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProtectionGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_protection_group_with_options_async(
        self,
        request: main_models.CreateProtectionGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProtectionGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dr_storage_set_id):
            body['DrStorageSetId'] = request.dr_storage_set_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.primary_infrastructure_id):
            body['PrimaryInfrastructureId'] = request.primary_infrastructure_id
        if not DaraCore.is_null(request.primary_zone_id):
            body['PrimaryZoneId'] = request.primary_zone_id
        if not DaraCore.is_null(request.product_storage_set_id):
            body['ProductStorageSetId'] = request.product_storage_set_id
        if not DaraCore.is_null(request.replica_bandwidth):
            body['ReplicaBandwidth'] = request.replica_bandwidth
        if not DaraCore.is_null(request.rpo):
            body['Rpo'] = request.rpo
        if not DaraCore.is_null(request.secondary_infrastructure_id):
            body['SecondaryInfrastructureId'] = request.secondary_infrastructure_id
        if not DaraCore.is_null(request.secondary_zone_id):
            body['SecondaryZoneId'] = request.secondary_zone_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateProtectionGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProtectionGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_protection_group(
        self,
        request: main_models.CreateProtectionGroupRequest,
    ) -> main_models.CreateProtectionGroupResponse:
        runtime = RuntimeOptions()
        return self.create_protection_group_with_options(request, runtime)

    async def create_protection_group_async(
        self,
        request: main_models.CreateProtectionGroupRequest,
    ) -> main_models.CreateProtectionGroupResponse:
        runtime = RuntimeOptions()
        return await self.create_protection_group_with_options_async(request, runtime)

    def create_recovery_plan_with_options(
        self,
        request: main_models.CreateRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.content):
            query['Content'] = request.content
        if not DaraCore.is_null(request.direction):
            query['Direction'] = request.direction
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateRecoveryPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_recovery_plan_with_options_async(
        self,
        request: main_models.CreateRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.content):
            query['Content'] = request.content
        if not DaraCore.is_null(request.direction):
            query['Direction'] = request.direction
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateRecoveryPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_recovery_plan(
        self,
        request: main_models.CreateRecoveryPlanRequest,
    ) -> main_models.CreateRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return self.create_recovery_plan_with_options(request, runtime)

    async def create_recovery_plan_async(
        self,
        request: main_models.CreateRecoveryPlanRequest,
    ) -> main_models.CreateRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return await self.create_recovery_plan_with_options_async(request, runtime)

    def create_security_group_mapping_with_options(
        self,
        request: main_models.CreateSecurityGroupMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSecurityGroupMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_create_security_group):
            body['AutoCreateSecurityGroup'] = request.auto_create_security_group
        if not DaraCore.is_null(request.auto_sync_rule):
            body['AutoSyncRule'] = request.auto_sync_rule
        if not DaraCore.is_null(request.create_security_group_name):
            body['CreateSecurityGroupName'] = request.create_security_group_name
        if not DaraCore.is_null(request.primary_infrastructure_id):
            body['PrimaryInfrastructureId'] = request.primary_infrastructure_id
        if not DaraCore.is_null(request.primary_security_group_id):
            body['PrimarySecurityGroupId'] = request.primary_security_group_id
        if not DaraCore.is_null(request.secondary_infrastructure_id):
            body['SecondaryInfrastructureId'] = request.secondary_infrastructure_id
        if not DaraCore.is_null(request.secondary_security_group_id):
            body['SecondarySecurityGroupId'] = request.secondary_security_group_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSecurityGroupMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSecurityGroupMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_security_group_mapping_with_options_async(
        self,
        request: main_models.CreateSecurityGroupMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSecurityGroupMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_create_security_group):
            body['AutoCreateSecurityGroup'] = request.auto_create_security_group
        if not DaraCore.is_null(request.auto_sync_rule):
            body['AutoSyncRule'] = request.auto_sync_rule
        if not DaraCore.is_null(request.create_security_group_name):
            body['CreateSecurityGroupName'] = request.create_security_group_name
        if not DaraCore.is_null(request.primary_infrastructure_id):
            body['PrimaryInfrastructureId'] = request.primary_infrastructure_id
        if not DaraCore.is_null(request.primary_security_group_id):
            body['PrimarySecurityGroupId'] = request.primary_security_group_id
        if not DaraCore.is_null(request.secondary_infrastructure_id):
            body['SecondaryInfrastructureId'] = request.secondary_infrastructure_id
        if not DaraCore.is_null(request.secondary_security_group_id):
            body['SecondarySecurityGroupId'] = request.secondary_security_group_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSecurityGroupMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSecurityGroupMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_security_group_mapping(
        self,
        request: main_models.CreateSecurityGroupMappingRequest,
    ) -> main_models.CreateSecurityGroupMappingResponse:
        runtime = RuntimeOptions()
        return self.create_security_group_mapping_with_options(request, runtime)

    async def create_security_group_mapping_async(
        self,
        request: main_models.CreateSecurityGroupMappingRequest,
    ) -> main_models.CreateSecurityGroupMappingResponse:
        runtime = RuntimeOptions()
        return await self.create_security_group_mapping_with_options_async(request, runtime)

    def create_site_pair_with_options(
        self,
        request: main_models.CreateSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSitePairResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.primary_site_name):
            query['PrimarySiteName'] = request.primary_site_name
        if not DaraCore.is_null(request.primary_site_region_id):
            query['PrimarySiteRegionId'] = request.primary_site_region_id
        if not DaraCore.is_null(request.primary_site_type):
            query['PrimarySiteType'] = request.primary_site_type
        if not DaraCore.is_null(request.primary_site_vpc_id):
            query['PrimarySiteVpcId'] = request.primary_site_vpc_id
        if not DaraCore.is_null(request.primary_site_zone_id):
            query['PrimarySiteZoneId'] = request.primary_site_zone_id
        if not DaraCore.is_null(request.secondary_site_name):
            query['SecondarySiteName'] = request.secondary_site_name
        if not DaraCore.is_null(request.secondary_site_region_id):
            query['SecondarySiteRegionId'] = request.secondary_site_region_id
        if not DaraCore.is_null(request.secondary_site_type):
            query['SecondarySiteType'] = request.secondary_site_type
        if not DaraCore.is_null(request.secondary_site_vpc_id):
            query['SecondarySiteVpcId'] = request.secondary_site_vpc_id
        if not DaraCore.is_null(request.secondary_site_zone_id):
            query['SecondarySiteZoneId'] = request.secondary_site_zone_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_type):
            query['SitePairType'] = request.site_pair_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSitePairResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_site_pair_with_options_async(
        self,
        request: main_models.CreateSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSitePairResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.primary_site_name):
            query['PrimarySiteName'] = request.primary_site_name
        if not DaraCore.is_null(request.primary_site_region_id):
            query['PrimarySiteRegionId'] = request.primary_site_region_id
        if not DaraCore.is_null(request.primary_site_type):
            query['PrimarySiteType'] = request.primary_site_type
        if not DaraCore.is_null(request.primary_site_vpc_id):
            query['PrimarySiteVpcId'] = request.primary_site_vpc_id
        if not DaraCore.is_null(request.primary_site_zone_id):
            query['PrimarySiteZoneId'] = request.primary_site_zone_id
        if not DaraCore.is_null(request.secondary_site_name):
            query['SecondarySiteName'] = request.secondary_site_name
        if not DaraCore.is_null(request.secondary_site_region_id):
            query['SecondarySiteRegionId'] = request.secondary_site_region_id
        if not DaraCore.is_null(request.secondary_site_type):
            query['SecondarySiteType'] = request.secondary_site_type
        if not DaraCore.is_null(request.secondary_site_vpc_id):
            query['SecondarySiteVpcId'] = request.secondary_site_vpc_id
        if not DaraCore.is_null(request.secondary_site_zone_id):
            query['SecondarySiteZoneId'] = request.secondary_site_zone_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_type):
            query['SitePairType'] = request.site_pair_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSitePairResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_site_pair(
        self,
        request: main_models.CreateSitePairRequest,
    ) -> main_models.CreateSitePairResponse:
        runtime = RuntimeOptions()
        return self.create_site_pair_with_options(request, runtime)

    async def create_site_pair_async(
        self,
        request: main_models.CreateSitePairRequest,
    ) -> main_models.CreateSitePairResponse:
        runtime = RuntimeOptions()
        return await self.create_site_pair_with_options_async(request, runtime)

    def create_zone_mapping_with_options(
        self,
        request: main_models.CreateZoneMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateZoneMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.primary_zone_id):
            body['PrimaryZoneId'] = request.primary_zone_id
        if not DaraCore.is_null(request.secondary_zone_id):
            body['SecondaryZoneId'] = request.secondary_zone_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateZoneMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateZoneMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_zone_mapping_with_options_async(
        self,
        request: main_models.CreateZoneMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateZoneMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.primary_zone_id):
            body['PrimaryZoneId'] = request.primary_zone_id
        if not DaraCore.is_null(request.secondary_zone_id):
            body['SecondaryZoneId'] = request.secondary_zone_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateZoneMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateZoneMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_zone_mapping(
        self,
        request: main_models.CreateZoneMappingRequest,
    ) -> main_models.CreateZoneMappingResponse:
        runtime = RuntimeOptions()
        return self.create_zone_mapping_with_options(request, runtime)

    async def create_zone_mapping_async(
        self,
        request: main_models.CreateZoneMappingRequest,
    ) -> main_models.CreateZoneMappingResponse:
        runtime = RuntimeOptions()
        return await self.create_zone_mapping_with_options_async(request, runtime)

    def delete_dr_site_pair_with_options(
        self,
        request: main_models.DeleteDrSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDrSitePairResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDrSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDrSitePairResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_dr_site_pair_with_options_async(
        self,
        request: main_models.DeleteDrSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDrSitePairResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDrSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDrSitePairResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_dr_site_pair(
        self,
        request: main_models.DeleteDrSitePairRequest,
    ) -> main_models.DeleteDrSitePairResponse:
        runtime = RuntimeOptions()
        return self.delete_dr_site_pair_with_options(request, runtime)

    async def delete_dr_site_pair_async(
        self,
        request: main_models.DeleteDrSitePairRequest,
    ) -> main_models.DeleteDrSitePairResponse:
        runtime = RuntimeOptions()
        return await self.delete_dr_site_pair_with_options_async(request, runtime)

    def delete_network_mapping_with_options(
        self,
        request: main_models.DeleteNetworkMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNetworkMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.network_mapping_id):
            body['NetworkMappingId'] = request.network_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNetworkMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNetworkMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_network_mapping_with_options_async(
        self,
        request: main_models.DeleteNetworkMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNetworkMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.network_mapping_id):
            body['NetworkMappingId'] = request.network_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNetworkMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNetworkMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_network_mapping(
        self,
        request: main_models.DeleteNetworkMappingRequest,
    ) -> main_models.DeleteNetworkMappingResponse:
        runtime = RuntimeOptions()
        return self.delete_network_mapping_with_options(request, runtime)

    async def delete_network_mapping_async(
        self,
        request: main_models.DeleteNetworkMappingRequest,
    ) -> main_models.DeleteNetworkMappingResponse:
        runtime = RuntimeOptions()
        return await self.delete_network_mapping_with_options_async(request, runtime)

    def delete_protection_group_with_options(
        self,
        request: main_models.DeleteProtectionGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProtectionGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProtectionGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProtectionGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_protection_group_with_options_async(
        self,
        request: main_models.DeleteProtectionGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProtectionGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProtectionGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProtectionGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_protection_group(
        self,
        request: main_models.DeleteProtectionGroupRequest,
    ) -> main_models.DeleteProtectionGroupResponse:
        runtime = RuntimeOptions()
        return self.delete_protection_group_with_options(request, runtime)

    async def delete_protection_group_async(
        self,
        request: main_models.DeleteProtectionGroupRequest,
    ) -> main_models.DeleteProtectionGroupResponse:
        runtime = RuntimeOptions()
        return await self.delete_protection_group_with_options_async(request, runtime)

    def delete_recovery_plan_with_options(
        self,
        request: main_models.DeleteRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.recovery_plan_id):
            query['RecoveryPlanId'] = request.recovery_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRecoveryPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_recovery_plan_with_options_async(
        self,
        request: main_models.DeleteRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.recovery_plan_id):
            query['RecoveryPlanId'] = request.recovery_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRecoveryPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_recovery_plan(
        self,
        request: main_models.DeleteRecoveryPlanRequest,
    ) -> main_models.DeleteRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return self.delete_recovery_plan_with_options(request, runtime)

    async def delete_recovery_plan_async(
        self,
        request: main_models.DeleteRecoveryPlanRequest,
    ) -> main_models.DeleteRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return await self.delete_recovery_plan_with_options_async(request, runtime)

    def delete_security_group_mapping_with_options(
        self,
        request: main_models.DeleteSecurityGroupMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSecurityGroupMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.security_group_mapping_id):
            body['SecurityGroupMappingId'] = request.security_group_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSecurityGroupMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSecurityGroupMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_security_group_mapping_with_options_async(
        self,
        request: main_models.DeleteSecurityGroupMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSecurityGroupMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.security_group_mapping_id):
            body['SecurityGroupMappingId'] = request.security_group_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSecurityGroupMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSecurityGroupMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_security_group_mapping(
        self,
        request: main_models.DeleteSecurityGroupMappingRequest,
    ) -> main_models.DeleteSecurityGroupMappingResponse:
        runtime = RuntimeOptions()
        return self.delete_security_group_mapping_with_options(request, runtime)

    async def delete_security_group_mapping_async(
        self,
        request: main_models.DeleteSecurityGroupMappingRequest,
    ) -> main_models.DeleteSecurityGroupMappingResponse:
        runtime = RuntimeOptions()
        return await self.delete_security_group_mapping_with_options_async(request, runtime)

    def delete_site_pair_with_options(
        self,
        request: main_models.DeleteSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSitePairResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSitePairResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_site_pair_with_options_async(
        self,
        request: main_models.DeleteSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSitePairResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSitePairResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_site_pair(
        self,
        request: main_models.DeleteSitePairRequest,
    ) -> main_models.DeleteSitePairResponse:
        runtime = RuntimeOptions()
        return self.delete_site_pair_with_options(request, runtime)

    async def delete_site_pair_async(
        self,
        request: main_models.DeleteSitePairRequest,
    ) -> main_models.DeleteSitePairResponse:
        runtime = RuntimeOptions()
        return await self.delete_site_pair_with_options_async(request, runtime)

    def delete_zone_mapping_with_options(
        self,
        request: main_models.DeleteZoneMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteZoneMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteZoneMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteZoneMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_zone_mapping_with_options_async(
        self,
        request: main_models.DeleteZoneMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteZoneMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteZoneMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteZoneMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_zone_mapping(
        self,
        request: main_models.DeleteZoneMappingRequest,
    ) -> main_models.DeleteZoneMappingResponse:
        runtime = RuntimeOptions()
        return self.delete_zone_mapping_with_options(request, runtime)

    async def delete_zone_mapping_async(
        self,
        request: main_models.DeleteZoneMappingRequest,
    ) -> main_models.DeleteZoneMappingResponse:
        runtime = RuntimeOptions()
        return await self.delete_zone_mapping_with_options_async(request, runtime)

    def describe_available_instance_types_with_options(
        self,
        request: main_models.DescribeAvailableInstanceTypesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAvailableInstanceTypesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.disk_type):
            query['DiskType'] = request.disk_type
        if not DaraCore.is_null(request.filter):
            query['Filter'] = request.filter
        if not DaraCore.is_null(request.io_optimized):
            query['IoOptimized'] = request.io_optimized
        if not DaraCore.is_null(request.network):
            query['Network'] = request.network
        if not DaraCore.is_null(request.order):
            query['Order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.user_client):
            query['UserClient'] = request.user_client
        if not DaraCore.is_null(request.zone_id):
            query['ZoneId'] = request.zone_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAvailableInstanceTypes',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAvailableInstanceTypesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_available_instance_types_with_options_async(
        self,
        request: main_models.DescribeAvailableInstanceTypesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAvailableInstanceTypesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.disk_type):
            query['DiskType'] = request.disk_type
        if not DaraCore.is_null(request.filter):
            query['Filter'] = request.filter
        if not DaraCore.is_null(request.io_optimized):
            query['IoOptimized'] = request.io_optimized
        if not DaraCore.is_null(request.network):
            query['Network'] = request.network
        if not DaraCore.is_null(request.order):
            query['Order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.user_client):
            query['UserClient'] = request.user_client
        if not DaraCore.is_null(request.zone_id):
            query['ZoneId'] = request.zone_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAvailableInstanceTypes',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAvailableInstanceTypesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_available_instance_types(
        self,
        request: main_models.DescribeAvailableInstanceTypesRequest,
    ) -> main_models.DescribeAvailableInstanceTypesResponse:
        runtime = RuntimeOptions()
        return self.describe_available_instance_types_with_options(request, runtime)

    async def describe_available_instance_types_async(
        self,
        request: main_models.DescribeAvailableInstanceTypesRequest,
    ) -> main_models.DescribeAvailableInstanceTypesResponse:
        runtime = RuntimeOptions()
        return await self.describe_available_instance_types_with_options_async(request, runtime)

    def describe_dr_site_pairs_with_options(
        self,
        request: main_models.DescribeDrSitePairsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDrSitePairsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.site_pair_ids):
            body['SitePairIds'] = request.site_pair_ids
        if not DaraCore.is_null(request.site_pair_type):
            body['SitePairType'] = request.site_pair_type
        if not DaraCore.is_null(request.statistics):
            body['Statistics'] = request.statistics
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDrSitePairs',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDrSitePairsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dr_site_pairs_with_options_async(
        self,
        request: main_models.DescribeDrSitePairsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDrSitePairsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.site_pair_ids):
            body['SitePairIds'] = request.site_pair_ids
        if not DaraCore.is_null(request.site_pair_type):
            body['SitePairType'] = request.site_pair_type
        if not DaraCore.is_null(request.statistics):
            body['Statistics'] = request.statistics
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDrSitePairs',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDrSitePairsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dr_site_pairs(
        self,
        request: main_models.DescribeDrSitePairsRequest,
    ) -> main_models.DescribeDrSitePairsResponse:
        runtime = RuntimeOptions()
        return self.describe_dr_site_pairs_with_options(request, runtime)

    async def describe_dr_site_pairs_async(
        self,
        request: main_models.DescribeDrSitePairsRequest,
    ) -> main_models.DescribeDrSitePairsResponse:
        runtime = RuntimeOptions()
        return await self.describe_dr_site_pairs_with_options_async(request, runtime)

    def describe_infrastructures_with_options(
        self,
        request: main_models.DescribeInfrastructuresRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInfrastructuresResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_id):
            query['SiteId'] = request.site_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInfrastructures',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInfrastructuresResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_infrastructures_with_options_async(
        self,
        request: main_models.DescribeInfrastructuresRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInfrastructuresResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_id):
            query['SiteId'] = request.site_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInfrastructures',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInfrastructuresResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_infrastructures(
        self,
        request: main_models.DescribeInfrastructuresRequest,
    ) -> main_models.DescribeInfrastructuresResponse:
        runtime = RuntimeOptions()
        return self.describe_infrastructures_with_options(request, runtime)

    async def describe_infrastructures_async(
        self,
        request: main_models.DescribeInfrastructuresRequest,
    ) -> main_models.DescribeInfrastructuresResponse:
        runtime = RuntimeOptions()
        return await self.describe_infrastructures_with_options_async(request, runtime)

    def describe_network_mappings_with_options(
        self,
        request: main_models.DescribeNetworkMappingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeNetworkMappingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.network_mapping_id):
            body['NetworkMappingId'] = request.network_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeNetworkMappings',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeNetworkMappingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_network_mappings_with_options_async(
        self,
        request: main_models.DescribeNetworkMappingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeNetworkMappingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.network_mapping_id):
            body['NetworkMappingId'] = request.network_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeNetworkMappings',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeNetworkMappingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_network_mappings(
        self,
        request: main_models.DescribeNetworkMappingsRequest,
    ) -> main_models.DescribeNetworkMappingsResponse:
        runtime = RuntimeOptions()
        return self.describe_network_mappings_with_options(request, runtime)

    async def describe_network_mappings_async(
        self,
        request: main_models.DescribeNetworkMappingsRequest,
    ) -> main_models.DescribeNetworkMappingsResponse:
        runtime = RuntimeOptions()
        return await self.describe_network_mappings_with_options_async(request, runtime)

    def describe_protection_entities_with_options(
        self,
        request: main_models.DescribeProtectionEntitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionEntitiesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.protection_instance_id):
            body['ProtectionInstanceId'] = request.protection_instance_id
        if not DaraCore.is_null(request.statuses):
            body['Statuses'] = request.statuses
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionEntities',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionEntitiesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_protection_entities_with_options_async(
        self,
        request: main_models.DescribeProtectionEntitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionEntitiesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.protection_instance_id):
            body['ProtectionInstanceId'] = request.protection_instance_id
        if not DaraCore.is_null(request.statuses):
            body['Statuses'] = request.statuses
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionEntities',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionEntitiesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_protection_entities(
        self,
        request: main_models.DescribeProtectionEntitiesRequest,
    ) -> main_models.DescribeProtectionEntitiesResponse:
        runtime = RuntimeOptions()
        return self.describe_protection_entities_with_options(request, runtime)

    async def describe_protection_entities_async(
        self,
        request: main_models.DescribeProtectionEntitiesRequest,
    ) -> main_models.DescribeProtectionEntitiesResponse:
        runtime = RuntimeOptions()
        return await self.describe_protection_entities_with_options_async(request, runtime)

    def describe_protection_groups_with_options(
        self,
        request: main_models.DescribeProtectionGroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionGroupsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.directions):
            body['Directions'] = request.directions
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.remote_cloud_id):
            body['RemoteCloudId'] = request.remote_cloud_id
        if not DaraCore.is_null(request.replication_types):
            body['ReplicationTypes'] = request.replication_types
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_pair_types):
            body['SitePairTypes'] = request.site_pair_types
        if not DaraCore.is_null(request.statuses):
            body['Statuses'] = request.statuses
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionGroups',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_protection_groups_with_options_async(
        self,
        request: main_models.DescribeProtectionGroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionGroupsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.directions):
            body['Directions'] = request.directions
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.remote_cloud_id):
            body['RemoteCloudId'] = request.remote_cloud_id
        if not DaraCore.is_null(request.replication_types):
            body['ReplicationTypes'] = request.replication_types
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_pair_types):
            body['SitePairTypes'] = request.site_pair_types
        if not DaraCore.is_null(request.statuses):
            body['Statuses'] = request.statuses
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionGroups',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_protection_groups(
        self,
        request: main_models.DescribeProtectionGroupsRequest,
    ) -> main_models.DescribeProtectionGroupsResponse:
        runtime = RuntimeOptions()
        return self.describe_protection_groups_with_options(request, runtime)

    async def describe_protection_groups_async(
        self,
        request: main_models.DescribeProtectionGroupsRequest,
    ) -> main_models.DescribeProtectionGroupsResponse:
        runtime = RuntimeOptions()
        return await self.describe_protection_groups_with_options_async(request, runtime)

    def describe_recovery_plan_with_options(
        self,
        request: main_models.DescribeRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.recovery_plan_id):
            query['RecoveryPlanId'] = request.recovery_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRecoveryPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_recovery_plan_with_options_async(
        self,
        request: main_models.DescribeRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.recovery_plan_id):
            query['RecoveryPlanId'] = request.recovery_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRecoveryPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_recovery_plan(
        self,
        request: main_models.DescribeRecoveryPlanRequest,
    ) -> main_models.DescribeRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return self.describe_recovery_plan_with_options(request, runtime)

    async def describe_recovery_plan_async(
        self,
        request: main_models.DescribeRecoveryPlanRequest,
    ) -> main_models.DescribeRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return await self.describe_recovery_plan_with_options_async(request, runtime)

    def describe_recovery_plans_with_options(
        self,
        request: main_models.DescribeRecoveryPlansRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRecoveryPlansResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRecoveryPlans',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRecoveryPlansResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_recovery_plans_with_options_async(
        self,
        request: main_models.DescribeRecoveryPlansRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRecoveryPlansResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRecoveryPlans',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRecoveryPlansResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_recovery_plans(
        self,
        request: main_models.DescribeRecoveryPlansRequest,
    ) -> main_models.DescribeRecoveryPlansResponse:
        runtime = RuntimeOptions()
        return self.describe_recovery_plans_with_options(request, runtime)

    async def describe_recovery_plans_async(
        self,
        request: main_models.DescribeRecoveryPlansRequest,
    ) -> main_models.DescribeRecoveryPlansResponse:
        runtime = RuntimeOptions()
        return await self.describe_recovery_plans_with_options_async(request, runtime)

    def describe_recovery_points_with_options(
        self,
        request: main_models.DescribeRecoveryPointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRecoveryPointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRecoveryPoints',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRecoveryPointsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_recovery_points_with_options_async(
        self,
        request: main_models.DescribeRecoveryPointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRecoveryPointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRecoveryPoints',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRecoveryPointsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_recovery_points(
        self,
        request: main_models.DescribeRecoveryPointsRequest,
    ) -> main_models.DescribeRecoveryPointsResponse:
        runtime = RuntimeOptions()
        return self.describe_recovery_points_with_options(request, runtime)

    async def describe_recovery_points_async(
        self,
        request: main_models.DescribeRecoveryPointsRequest,
    ) -> main_models.DescribeRecoveryPointsResponse:
        runtime = RuntimeOptions()
        return await self.describe_recovery_points_with_options_async(request, runtime)

    def describe_server_with_options(
        self,
        request: main_models.DescribeServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeServer',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_server_with_options_async(
        self,
        request: main_models.DescribeServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeServer',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_server(
        self,
        request: main_models.DescribeServerRequest,
    ) -> main_models.DescribeServerResponse:
        runtime = RuntimeOptions()
        return self.describe_server_with_options(request, runtime)

    async def describe_server_async(
        self,
        request: main_models.DescribeServerRequest,
    ) -> main_models.DescribeServerResponse:
        runtime = RuntimeOptions()
        return await self.describe_server_with_options_async(request, runtime)

    def describe_servers_with_options(
        self,
        request: main_models.DescribeServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_ids):
            query['ServerIds'] = request.server_ids
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeServers',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeServersResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_servers_with_options_async(
        self,
        request: main_models.DescribeServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_ids):
            query['ServerIds'] = request.server_ids
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeServers',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeServersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_servers(
        self,
        request: main_models.DescribeServersRequest,
    ) -> main_models.DescribeServersResponse:
        runtime = RuntimeOptions()
        return self.describe_servers_with_options(request, runtime)

    async def describe_servers_async(
        self,
        request: main_models.DescribeServersRequest,
    ) -> main_models.DescribeServersResponse:
        runtime = RuntimeOptions()
        return await self.describe_servers_with_options_async(request, runtime)

    def describe_site_with_options(
        self,
        request: main_models.DescribeSiteRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSiteResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.site_id):
            query['SiteId'] = request.site_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSite',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSiteResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_site_with_options_async(
        self,
        request: main_models.DescribeSiteRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSiteResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.site_id):
            query['SiteId'] = request.site_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSite',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSiteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_site(
        self,
        request: main_models.DescribeSiteRequest,
    ) -> main_models.DescribeSiteResponse:
        runtime = RuntimeOptions()
        return self.describe_site_with_options(request, runtime)

    async def describe_site_async(
        self,
        request: main_models.DescribeSiteRequest,
    ) -> main_models.DescribeSiteResponse:
        runtime = RuntimeOptions()
        return await self.describe_site_with_options_async(request, runtime)

    def describe_site_pair_with_options(
        self,
        request: main_models.DescribeSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_site_pair_with_options_async(
        self,
        request: main_models.DescribeSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_site_pair(
        self,
        request: main_models.DescribeSitePairRequest,
    ) -> main_models.DescribeSitePairResponse:
        runtime = RuntimeOptions()
        return self.describe_site_pair_with_options(request, runtime)

    async def describe_site_pair_async(
        self,
        request: main_models.DescribeSitePairRequest,
    ) -> main_models.DescribeSitePairResponse:
        runtime = RuntimeOptions()
        return await self.describe_site_pair_with_options_async(request, runtime)

    def describe_site_pair_security_group_mappings_with_options(
        self,
        request: main_models.DescribeSitePairSecurityGroupMappingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairSecurityGroupMappingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.security_group_mapping_id):
            body['SecurityGroupMappingId'] = request.security_group_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePairSecurityGroupMappings',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairSecurityGroupMappingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_site_pair_security_group_mappings_with_options_async(
        self,
        request: main_models.DescribeSitePairSecurityGroupMappingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairSecurityGroupMappingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.security_group_mapping_id):
            body['SecurityGroupMappingId'] = request.security_group_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePairSecurityGroupMappings',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairSecurityGroupMappingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_site_pair_security_group_mappings(
        self,
        request: main_models.DescribeSitePairSecurityGroupMappingsRequest,
    ) -> main_models.DescribeSitePairSecurityGroupMappingsResponse:
        runtime = RuntimeOptions()
        return self.describe_site_pair_security_group_mappings_with_options(request, runtime)

    async def describe_site_pair_security_group_mappings_async(
        self,
        request: main_models.DescribeSitePairSecurityGroupMappingsRequest,
    ) -> main_models.DescribeSitePairSecurityGroupMappingsResponse:
        runtime = RuntimeOptions()
        return await self.describe_site_pair_security_group_mappings_with_options_async(request, runtime)

    def describe_site_pair_statistics_with_options(
        self,
        request: main_models.DescribeSitePairStatisticsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairStatisticsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePairStatistics',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairStatisticsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_site_pair_statistics_with_options_async(
        self,
        request: main_models.DescribeSitePairStatisticsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairStatisticsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePairStatistics',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairStatisticsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_site_pair_statistics(
        self,
        request: main_models.DescribeSitePairStatisticsRequest,
    ) -> main_models.DescribeSitePairStatisticsResponse:
        runtime = RuntimeOptions()
        return self.describe_site_pair_statistics_with_options(request, runtime)

    async def describe_site_pair_statistics_async(
        self,
        request: main_models.DescribeSitePairStatisticsRequest,
    ) -> main_models.DescribeSitePairStatisticsResponse:
        runtime = RuntimeOptions()
        return await self.describe_site_pair_statistics_with_options_async(request, runtime)

    def describe_site_pairs_with_options(
        self,
        request: main_models.DescribeSitePairsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.site_pair_type):
            query['SitePairType'] = request.site_pair_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePairs',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_site_pairs_with_options_async(
        self,
        request: main_models.DescribeSitePairsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSitePairsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.site_pair_type):
            query['SitePairType'] = request.site_pair_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSitePairs',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSitePairsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_site_pairs(
        self,
        request: main_models.DescribeSitePairsRequest,
    ) -> main_models.DescribeSitePairsResponse:
        runtime = RuntimeOptions()
        return self.describe_site_pairs_with_options(request, runtime)

    async def describe_site_pairs_async(
        self,
        request: main_models.DescribeSitePairsRequest,
    ) -> main_models.DescribeSitePairsResponse:
        runtime = RuntimeOptions()
        return await self.describe_site_pairs_with_options_async(request, runtime)

    def describe_summary_with_options(
        self,
        request: main_models.DescribeSummaryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSummary',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_summary_with_options_async(
        self,
        request: main_models.DescribeSummaryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSummary',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_summary(
        self,
        request: main_models.DescribeSummaryRequest,
    ) -> main_models.DescribeSummaryResponse:
        runtime = RuntimeOptions()
        return self.describe_summary_with_options(request, runtime)

    async def describe_summary_async(
        self,
        request: main_models.DescribeSummaryRequest,
    ) -> main_models.DescribeSummaryResponse:
        runtime = RuntimeOptions()
        return await self.describe_summary_with_options_async(request, runtime)

    def describe_task_with_options(
        self,
        request: main_models.DescribeTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTask',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_task_with_options_async(
        self,
        request: main_models.DescribeTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTask',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_task(
        self,
        request: main_models.DescribeTaskRequest,
    ) -> main_models.DescribeTaskResponse:
        runtime = RuntimeOptions()
        return self.describe_task_with_options(request, runtime)

    async def describe_task_async(
        self,
        request: main_models.DescribeTaskRequest,
    ) -> main_models.DescribeTaskResponse:
        runtime = RuntimeOptions()
        return await self.describe_task_with_options_async(request, runtime)

    def describe_tasks_with_options(
        self,
        request: main_models.DescribeTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTasks',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_tasks_with_options_async(
        self,
        request: main_models.DescribeTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTasks',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_tasks(
        self,
        request: main_models.DescribeTasksRequest,
    ) -> main_models.DescribeTasksResponse:
        runtime = RuntimeOptions()
        return self.describe_tasks_with_options(request, runtime)

    async def describe_tasks_async(
        self,
        request: main_models.DescribeTasksRequest,
    ) -> main_models.DescribeTasksResponse:
        runtime = RuntimeOptions()
        return await self.describe_tasks_with_options_async(request, runtime)

    def describe_zone_mappings_with_options(
        self,
        request: main_models.DescribeZoneMappingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeZoneMappingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeZoneMappings',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeZoneMappingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_zone_mappings_with_options_async(
        self,
        request: main_models.DescribeZoneMappingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeZoneMappingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        if not DaraCore.is_null(request.zone_mapping_id):
            body['ZoneMappingId'] = request.zone_mapping_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeZoneMappings',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeZoneMappingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_zone_mappings(
        self,
        request: main_models.DescribeZoneMappingsRequest,
    ) -> main_models.DescribeZoneMappingsResponse:
        runtime = RuntimeOptions()
        return self.describe_zone_mappings_with_options(request, runtime)

    async def describe_zone_mappings_async(
        self,
        request: main_models.DescribeZoneMappingsRequest,
    ) -> main_models.DescribeZoneMappingsResponse:
        runtime = RuntimeOptions()
        return await self.describe_zone_mappings_with_options_async(request, runtime)

    def disable_replication_with_options(
        self,
        request: main_models.DisableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_replication_with_options_async(
        self,
        request: main_models.DisableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_replication(
        self,
        request: main_models.DisableReplicationRequest,
    ) -> main_models.DisableReplicationResponse:
        runtime = RuntimeOptions()
        return self.disable_replication_with_options(request, runtime)

    async def disable_replication_async(
        self,
        request: main_models.DisableReplicationRequest,
    ) -> main_models.DisableReplicationResponse:
        runtime = RuntimeOptions()
        return await self.disable_replication_with_options_async(request, runtime)

    def enable_replication_with_options(
        self,
        request: main_models.EnableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EnableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.crash_consistent_point_policy):
            query['CrashConsistentPointPolicy'] = request.crash_consistent_point_policy
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.replication_network):
            query['ReplicationNetwork'] = request.replication_network
        if not DaraCore.is_null(request.replication_use_essd):
            query['ReplicationUseEssd'] = request.replication_use_essd
        if not DaraCore.is_null(request.replication_use_ssd):
            query['ReplicationUseSsd'] = request.replication_use_ssd
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_replication_with_options_async(
        self,
        request: main_models.EnableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EnableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.crash_consistent_point_policy):
            query['CrashConsistentPointPolicy'] = request.crash_consistent_point_policy
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.replication_network):
            query['ReplicationNetwork'] = request.replication_network
        if not DaraCore.is_null(request.replication_use_essd):
            query['ReplicationUseEssd'] = request.replication_use_essd
        if not DaraCore.is_null(request.replication_use_ssd):
            query['ReplicationUseSsd'] = request.replication_use_ssd
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_replication(
        self,
        request: main_models.EnableReplicationRequest,
    ) -> main_models.EnableReplicationResponse:
        runtime = RuntimeOptions()
        return self.enable_replication_with_options(request, runtime)

    async def enable_replication_async(
        self,
        request: main_models.EnableReplicationRequest,
    ) -> main_models.EnableReplicationResponse:
        runtime = RuntimeOptions()
        return await self.enable_replication_with_options_async(request, runtime)

    def failback_with_options(
        self,
        request: main_models.FailbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FailbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_infrastructure_id):
            query['RecoveryInfrastructureId'] = request.recovery_infrastructure_id
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Failback',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FailbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def failback_with_options_async(
        self,
        request: main_models.FailbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FailbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_infrastructure_id):
            query['RecoveryInfrastructureId'] = request.recovery_infrastructure_id
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Failback',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FailbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def failback(
        self,
        request: main_models.FailbackRequest,
    ) -> main_models.FailbackResponse:
        runtime = RuntimeOptions()
        return self.failback_with_options(request, runtime)

    async def failback_async(
        self,
        request: main_models.FailbackRequest,
    ) -> main_models.FailbackResponse:
        runtime = RuntimeOptions()
        return await self.failback_with_options_async(request, runtime)

    def forced_failover_with_options(
        self,
        request: main_models.ForcedFailoverRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ForcedFailoverResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.eip_address_id):
            query['EipAddressId'] = request.eip_address_id
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_essd_performance_level):
            query['RecoveryEssdPerformanceLevel'] = request.recovery_essd_performance_level
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_point_time):
            query['RecoveryPointTime'] = request.recovery_point_time
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.recovery_use_essd):
            query['RecoveryUseEssd'] = request.recovery_use_essd
        if not DaraCore.is_null(request.recovery_use_ssd):
            query['RecoveryUseSsd'] = request.recovery_use_ssd
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ForcedFailover',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ForcedFailoverResponse(),
            self.call_api(params, req, runtime)
        )

    async def forced_failover_with_options_async(
        self,
        request: main_models.ForcedFailoverRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ForcedFailoverResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.eip_address_id):
            query['EipAddressId'] = request.eip_address_id
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_essd_performance_level):
            query['RecoveryEssdPerformanceLevel'] = request.recovery_essd_performance_level
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_point_time):
            query['RecoveryPointTime'] = request.recovery_point_time
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.recovery_use_essd):
            query['RecoveryUseEssd'] = request.recovery_use_essd
        if not DaraCore.is_null(request.recovery_use_ssd):
            query['RecoveryUseSsd'] = request.recovery_use_ssd
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ForcedFailover',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ForcedFailoverResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def forced_failover(
        self,
        request: main_models.ForcedFailoverRequest,
    ) -> main_models.ForcedFailoverResponse:
        runtime = RuntimeOptions()
        return self.forced_failover_with_options(request, runtime)

    async def forced_failover_async(
        self,
        request: main_models.ForcedFailoverRequest,
    ) -> main_models.ForcedFailoverResponse:
        runtime = RuntimeOptions()
        return await self.forced_failover_with_options_async(request, runtime)

    def register_servers_with_options(
        self,
        request: main_models.RegisterServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RegisterServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_port):
            query['AgentPort'] = request.agent_port
        if not DaraCore.is_null(request.server_instances_info):
            query['ServerInstancesInfo'] = request.server_instances_info
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RegisterServers',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RegisterServersResponse(),
            self.call_api(params, req, runtime)
        )

    async def register_servers_with_options_async(
        self,
        request: main_models.RegisterServersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RegisterServersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_port):
            query['AgentPort'] = request.agent_port
        if not DaraCore.is_null(request.server_instances_info):
            query['ServerInstancesInfo'] = request.server_instances_info
        if not DaraCore.is_null(request.site_pair_id):
            query['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RegisterServers',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RegisterServersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def register_servers(
        self,
        request: main_models.RegisterServersRequest,
    ) -> main_models.RegisterServersResponse:
        runtime = RuntimeOptions()
        return self.register_servers_with_options(request, runtime)

    async def register_servers_async(
        self,
        request: main_models.RegisterServersRequest,
    ) -> main_models.RegisterServersResponse:
        runtime = RuntimeOptions()
        return await self.register_servers_with_options_async(request, runtime)

    def remove_protection_entities_from_group_with_options(
        self,
        request: main_models.RemoveProtectionEntitiesFromGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveProtectionEntitiesFromGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.deletion_protection):
            body['DeletionProtection'] = request.deletion_protection
        if not DaraCore.is_null(request.entity_ids):
            body['EntityIds'] = request.entity_ids
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveProtectionEntitiesFromGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveProtectionEntitiesFromGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_protection_entities_from_group_with_options_async(
        self,
        request: main_models.RemoveProtectionEntitiesFromGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveProtectionEntitiesFromGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.deletion_protection):
            body['DeletionProtection'] = request.deletion_protection
        if not DaraCore.is_null(request.entity_ids):
            body['EntityIds'] = request.entity_ids
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveProtectionEntitiesFromGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveProtectionEntitiesFromGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_protection_entities_from_group(
        self,
        request: main_models.RemoveProtectionEntitiesFromGroupRequest,
    ) -> main_models.RemoveProtectionEntitiesFromGroupResponse:
        runtime = RuntimeOptions()
        return self.remove_protection_entities_from_group_with_options(request, runtime)

    async def remove_protection_entities_from_group_async(
        self,
        request: main_models.RemoveProtectionEntitiesFromGroupRequest,
    ) -> main_models.RemoveProtectionEntitiesFromGroupResponse:
        runtime = RuntimeOptions()
        return await self.remove_protection_entities_from_group_with_options_async(request, runtime)

    def reversed_disable_replication_with_options(
        self,
        request: main_models.ReversedDisableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReversedDisableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ReversedDisableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReversedDisableReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def reversed_disable_replication_with_options_async(
        self,
        request: main_models.ReversedDisableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReversedDisableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ReversedDisableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReversedDisableReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reversed_disable_replication(
        self,
        request: main_models.ReversedDisableReplicationRequest,
    ) -> main_models.ReversedDisableReplicationResponse:
        runtime = RuntimeOptions()
        return self.reversed_disable_replication_with_options(request, runtime)

    async def reversed_disable_replication_async(
        self,
        request: main_models.ReversedDisableReplicationRequest,
    ) -> main_models.ReversedDisableReplicationResponse:
        runtime = RuntimeOptions()
        return await self.reversed_disable_replication_with_options_async(request, runtime)

    def reversed_enable_replication_with_options(
        self,
        request: main_models.ReversedEnableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReversedEnableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_consistent_point_policy):
            query['AppConsistentPointPolicy'] = request.app_consistent_point_policy
        if not DaraCore.is_null(request.crash_consistent_point_policy):
            query['CrashConsistentPointPolicy'] = request.crash_consistent_point_policy
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.replication_compute_resource):
            query['ReplicationComputeResource'] = request.replication_compute_resource
        if not DaraCore.is_null(request.replication_datastore):
            query['ReplicationDatastore'] = request.replication_datastore
        if not DaraCore.is_null(request.replication_dns):
            query['ReplicationDns'] = request.replication_dns
        if not DaraCore.is_null(request.replication_gateway):
            query['ReplicationGateway'] = request.replication_gateway
        if not DaraCore.is_null(request.replication_infrastructure_id):
            query['ReplicationInfrastructureId'] = request.replication_infrastructure_id
        if not DaraCore.is_null(request.replication_ip_address):
            query['ReplicationIpAddress'] = request.replication_ip_address
        if not DaraCore.is_null(request.replication_location):
            query['ReplicationLocation'] = request.replication_location
        if not DaraCore.is_null(request.replication_net_mask):
            query['ReplicationNetMask'] = request.replication_net_mask
        if not DaraCore.is_null(request.replication_network):
            query['ReplicationNetwork'] = request.replication_network
        if not DaraCore.is_null(request.replication_use_dhcp):
            query['ReplicationUseDhcp'] = request.replication_use_dhcp
        if not DaraCore.is_null(request.replication_use_original_instance):
            query['ReplicationUseOriginalInstance'] = request.replication_use_original_instance
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        if not DaraCore.is_null(request.shadow_instance_type):
            query['ShadowInstanceType'] = request.shadow_instance_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ReversedEnableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReversedEnableReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def reversed_enable_replication_with_options_async(
        self,
        request: main_models.ReversedEnableReplicationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReversedEnableReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_consistent_point_policy):
            query['AppConsistentPointPolicy'] = request.app_consistent_point_policy
        if not DaraCore.is_null(request.crash_consistent_point_policy):
            query['CrashConsistentPointPolicy'] = request.crash_consistent_point_policy
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.replication_compute_resource):
            query['ReplicationComputeResource'] = request.replication_compute_resource
        if not DaraCore.is_null(request.replication_datastore):
            query['ReplicationDatastore'] = request.replication_datastore
        if not DaraCore.is_null(request.replication_dns):
            query['ReplicationDns'] = request.replication_dns
        if not DaraCore.is_null(request.replication_gateway):
            query['ReplicationGateway'] = request.replication_gateway
        if not DaraCore.is_null(request.replication_infrastructure_id):
            query['ReplicationInfrastructureId'] = request.replication_infrastructure_id
        if not DaraCore.is_null(request.replication_ip_address):
            query['ReplicationIpAddress'] = request.replication_ip_address
        if not DaraCore.is_null(request.replication_location):
            query['ReplicationLocation'] = request.replication_location
        if not DaraCore.is_null(request.replication_net_mask):
            query['ReplicationNetMask'] = request.replication_net_mask
        if not DaraCore.is_null(request.replication_network):
            query['ReplicationNetwork'] = request.replication_network
        if not DaraCore.is_null(request.replication_use_dhcp):
            query['ReplicationUseDhcp'] = request.replication_use_dhcp
        if not DaraCore.is_null(request.replication_use_original_instance):
            query['ReplicationUseOriginalInstance'] = request.replication_use_original_instance
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        if not DaraCore.is_null(request.shadow_instance_type):
            query['ShadowInstanceType'] = request.shadow_instance_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ReversedEnableReplication',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReversedEnableReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reversed_enable_replication(
        self,
        request: main_models.ReversedEnableReplicationRequest,
    ) -> main_models.ReversedEnableReplicationResponse:
        runtime = RuntimeOptions()
        return self.reversed_enable_replication_with_options(request, runtime)

    async def reversed_enable_replication_async(
        self,
        request: main_models.ReversedEnableReplicationRequest,
    ) -> main_models.ReversedEnableReplicationResponse:
        runtime = RuntimeOptions()
        return await self.reversed_enable_replication_with_options_async(request, runtime)

    def reversed_register_server_with_options(
        self,
        request: main_models.ReversedRegisterServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReversedRegisterServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_version):
            query['AgentVersion'] = request.agent_version
        if not DaraCore.is_null(request.boot_mode):
            query['BootMode'] = request.boot_mode
        if not DaraCore.is_null(request.cpu):
            query['Cpu'] = request.cpu
        if not DaraCore.is_null(request.disks):
            query['Disks'] = request.disks
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.hostname):
            query['Hostname'] = request.hostname
        if not DaraCore.is_null(request.ip_address):
            query['IpAddress'] = request.ip_address
        if not DaraCore.is_null(request.memory):
            query['Memory'] = request.memory
        if not DaraCore.is_null(request.os_detail):
            query['OsDetail'] = request.os_detail
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        if not DaraCore.is_null(request.user_uid):
            query['UserUid'] = request.user_uid
        if not DaraCore.is_null(request.volumes):
            query['Volumes'] = request.volumes
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ReversedRegisterServer',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReversedRegisterServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def reversed_register_server_with_options_async(
        self,
        request: main_models.ReversedRegisterServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReversedRegisterServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_version):
            query['AgentVersion'] = request.agent_version
        if not DaraCore.is_null(request.boot_mode):
            query['BootMode'] = request.boot_mode
        if not DaraCore.is_null(request.cpu):
            query['Cpu'] = request.cpu
        if not DaraCore.is_null(request.disks):
            query['Disks'] = request.disks
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.hostname):
            query['Hostname'] = request.hostname
        if not DaraCore.is_null(request.ip_address):
            query['IpAddress'] = request.ip_address
        if not DaraCore.is_null(request.memory):
            query['Memory'] = request.memory
        if not DaraCore.is_null(request.os_detail):
            query['OsDetail'] = request.os_detail
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        if not DaraCore.is_null(request.user_uid):
            query['UserUid'] = request.user_uid
        if not DaraCore.is_null(request.volumes):
            query['Volumes'] = request.volumes
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ReversedRegisterServer',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReversedRegisterServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reversed_register_server(
        self,
        request: main_models.ReversedRegisterServerRequest,
    ) -> main_models.ReversedRegisterServerResponse:
        runtime = RuntimeOptions()
        return self.reversed_register_server_with_options(request, runtime)

    async def reversed_register_server_async(
        self,
        request: main_models.ReversedRegisterServerRequest,
    ) -> main_models.ReversedRegisterServerResponse:
        runtime = RuntimeOptions()
        return await self.reversed_register_server_with_options_async(request, runtime)

    def test_cleanup_with_options(
        self,
        request: main_models.TestCleanupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestCleanupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestCleanup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestCleanupResponse(),
            self.call_api(params, req, runtime)
        )

    async def test_cleanup_with_options_async(
        self,
        request: main_models.TestCleanupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestCleanupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestCleanup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestCleanupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def test_cleanup(
        self,
        request: main_models.TestCleanupRequest,
    ) -> main_models.TestCleanupResponse:
        runtime = RuntimeOptions()
        return self.test_cleanup_with_options(request, runtime)

    async def test_cleanup_async(
        self,
        request: main_models.TestCleanupRequest,
    ) -> main_models.TestCleanupResponse:
        runtime = RuntimeOptions()
        return await self.test_cleanup_with_options_async(request, runtime)

    def test_failover_with_options(
        self,
        request: main_models.TestFailoverRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestFailoverResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.eip_address_id):
            query['EipAddressId'] = request.eip_address_id
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_essd_performance_level):
            query['RecoveryEssdPerformanceLevel'] = request.recovery_essd_performance_level
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_point_time):
            query['RecoveryPointTime'] = request.recovery_point_time
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.recovery_use_essd):
            query['RecoveryUseEssd'] = request.recovery_use_essd
        if not DaraCore.is_null(request.recovery_use_ssd):
            query['RecoveryUseSsd'] = request.recovery_use_ssd
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestFailover',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestFailoverResponse(),
            self.call_api(params, req, runtime)
        )

    async def test_failover_with_options_async(
        self,
        request: main_models.TestFailoverRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestFailoverResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.eip_address_id):
            query['EipAddressId'] = request.eip_address_id
        if not DaraCore.is_null(request.recovery_cpu):
            query['RecoveryCpu'] = request.recovery_cpu
        if not DaraCore.is_null(request.recovery_essd_performance_level):
            query['RecoveryEssdPerformanceLevel'] = request.recovery_essd_performance_level
        if not DaraCore.is_null(request.recovery_instance_name):
            query['RecoveryInstanceName'] = request.recovery_instance_name
        if not DaraCore.is_null(request.recovery_instance_type):
            query['RecoveryInstanceType'] = request.recovery_instance_type
        if not DaraCore.is_null(request.recovery_ip_address):
            query['RecoveryIpAddress'] = request.recovery_ip_address
        if not DaraCore.is_null(request.recovery_memory):
            query['RecoveryMemory'] = request.recovery_memory
        if not DaraCore.is_null(request.recovery_network):
            query['RecoveryNetwork'] = request.recovery_network
        if not DaraCore.is_null(request.recovery_point_id):
            query['RecoveryPointId'] = request.recovery_point_id
        if not DaraCore.is_null(request.recovery_point_time):
            query['RecoveryPointTime'] = request.recovery_point_time
        if not DaraCore.is_null(request.recovery_post_script_content):
            query['RecoveryPostScriptContent'] = request.recovery_post_script_content
        if not DaraCore.is_null(request.recovery_post_script_type):
            query['RecoveryPostScriptType'] = request.recovery_post_script_type
        if not DaraCore.is_null(request.recovery_reserve_ip):
            query['RecoveryReserveIp'] = request.recovery_reserve_ip
        if not DaraCore.is_null(request.recovery_use_dhcp):
            query['RecoveryUseDhcp'] = request.recovery_use_dhcp
        if not DaraCore.is_null(request.recovery_use_essd):
            query['RecoveryUseEssd'] = request.recovery_use_essd
        if not DaraCore.is_null(request.recovery_use_ssd):
            query['RecoveryUseSsd'] = request.recovery_use_ssd
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestFailover',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestFailoverResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def test_failover(
        self,
        request: main_models.TestFailoverRequest,
    ) -> main_models.TestFailoverResponse:
        runtime = RuntimeOptions()
        return self.test_failover_with_options(request, runtime)

    async def test_failover_async(
        self,
        request: main_models.TestFailoverRequest,
    ) -> main_models.TestFailoverResponse:
        runtime = RuntimeOptions()
        return await self.test_failover_with_options_async(request, runtime)

    def trigger_reversed_register_with_options(
        self,
        request: main_models.TriggerReversedRegisterRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TriggerReversedRegisterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TriggerReversedRegister',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerReversedRegisterResponse(),
            self.call_api(params, req, runtime)
        )

    async def trigger_reversed_register_with_options_async(
        self,
        request: main_models.TriggerReversedRegisterRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TriggerReversedRegisterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TriggerReversedRegister',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerReversedRegisterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def trigger_reversed_register(
        self,
        request: main_models.TriggerReversedRegisterRequest,
    ) -> main_models.TriggerReversedRegisterResponse:
        runtime = RuntimeOptions()
        return self.trigger_reversed_register_with_options(request, runtime)

    async def trigger_reversed_register_async(
        self,
        request: main_models.TriggerReversedRegisterRequest,
    ) -> main_models.TriggerReversedRegisterResponse:
        runtime = RuntimeOptions()
        return await self.trigger_reversed_register_with_options_async(request, runtime)

    def unregister_server_with_options(
        self,
        request: main_models.UnregisterServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnregisterServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UnregisterServer',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnregisterServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def unregister_server_with_options_async(
        self,
        request: main_models.UnregisterServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnregisterServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_id):
            query['ServerId'] = request.server_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UnregisterServer',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnregisterServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def unregister_server(
        self,
        request: main_models.UnregisterServerRequest,
    ) -> main_models.UnregisterServerResponse:
        runtime = RuntimeOptions()
        return self.unregister_server_with_options(request, runtime)

    async def unregister_server_async(
        self,
        request: main_models.UnregisterServerRequest,
    ) -> main_models.UnregisterServerResponse:
        runtime = RuntimeOptions()
        return await self.unregister_server_with_options_async(request, runtime)

    def update_dr_site_pair_with_options(
        self,
        request: main_models.UpdateDrSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDrSitePairResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.primary_site_name):
            body['PrimarySiteName'] = request.primary_site_name
        if not DaraCore.is_null(request.secondary_site_name):
            body['SecondarySiteName'] = request.secondary_site_name
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDrSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDrSitePairResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_dr_site_pair_with_options_async(
        self,
        request: main_models.UpdateDrSitePairRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDrSitePairResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.primary_site_name):
            body['PrimarySiteName'] = request.primary_site_name
        if not DaraCore.is_null(request.secondary_site_name):
            body['SecondarySiteName'] = request.secondary_site_name
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDrSitePair',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDrSitePairResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_dr_site_pair(
        self,
        request: main_models.UpdateDrSitePairRequest,
    ) -> main_models.UpdateDrSitePairResponse:
        runtime = RuntimeOptions()
        return self.update_dr_site_pair_with_options(request, runtime)

    async def update_dr_site_pair_async(
        self,
        request: main_models.UpdateDrSitePairRequest,
    ) -> main_models.UpdateDrSitePairResponse:
        runtime = RuntimeOptions()
        return await self.update_dr_site_pair_with_options_async(request, runtime)

    def update_network_mapping_with_options(
        self,
        request: main_models.UpdateNetworkMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNetworkMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dr_infrastructure_id):
            body['DrInfrastructureId'] = request.dr_infrastructure_id
        if not DaraCore.is_null(request.network_mapping_id):
            body['NetworkMappingId'] = request.network_mapping_id
        if not DaraCore.is_null(request.primary_network_id):
            body['PrimaryNetworkId'] = request.primary_network_id
        if not DaraCore.is_null(request.product_infrastructure_id):
            body['ProductInfrastructureId'] = request.product_infrastructure_id
        if not DaraCore.is_null(request.secondary_network_id):
            body['SecondaryNetworkId'] = request.secondary_network_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNetworkMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNetworkMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_network_mapping_with_options_async(
        self,
        request: main_models.UpdateNetworkMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNetworkMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dr_infrastructure_id):
            body['DrInfrastructureId'] = request.dr_infrastructure_id
        if not DaraCore.is_null(request.network_mapping_id):
            body['NetworkMappingId'] = request.network_mapping_id
        if not DaraCore.is_null(request.primary_network_id):
            body['PrimaryNetworkId'] = request.primary_network_id
        if not DaraCore.is_null(request.product_infrastructure_id):
            body['ProductInfrastructureId'] = request.product_infrastructure_id
        if not DaraCore.is_null(request.secondary_network_id):
            body['SecondaryNetworkId'] = request.secondary_network_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNetworkMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNetworkMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_network_mapping(
        self,
        request: main_models.UpdateNetworkMappingRequest,
    ) -> main_models.UpdateNetworkMappingResponse:
        runtime = RuntimeOptions()
        return self.update_network_mapping_with_options(request, runtime)

    async def update_network_mapping_async(
        self,
        request: main_models.UpdateNetworkMappingRequest,
    ) -> main_models.UpdateNetworkMappingResponse:
        runtime = RuntimeOptions()
        return await self.update_network_mapping_with_options_async(request, runtime)

    def update_protection_group_with_options(
        self,
        request: main_models.UpdateProtectionGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProtectionGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dr_storage_set_id):
            body['DrStorageSetId'] = request.dr_storage_set_id
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.product_storage_set_id):
            body['ProductStorageSetId'] = request.product_storage_set_id
        if not DaraCore.is_null(request.replica_bandwidth):
            body['ReplicaBandwidth'] = request.replica_bandwidth
        if not DaraCore.is_null(request.rpo):
            body['Rpo'] = request.rpo
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProtectionGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProtectionGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_protection_group_with_options_async(
        self,
        request: main_models.UpdateProtectionGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProtectionGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dr_storage_set_id):
            body['DrStorageSetId'] = request.dr_storage_set_id
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.product_storage_set_id):
            body['ProductStorageSetId'] = request.product_storage_set_id
        if not DaraCore.is_null(request.replica_bandwidth):
            body['ReplicaBandwidth'] = request.replica_bandwidth
        if not DaraCore.is_null(request.rpo):
            body['Rpo'] = request.rpo
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProtectionGroup',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProtectionGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_protection_group(
        self,
        request: main_models.UpdateProtectionGroupRequest,
    ) -> main_models.UpdateProtectionGroupResponse:
        runtime = RuntimeOptions()
        return self.update_protection_group_with_options(request, runtime)

    async def update_protection_group_async(
        self,
        request: main_models.UpdateProtectionGroupRequest,
    ) -> main_models.UpdateProtectionGroupResponse:
        runtime = RuntimeOptions()
        return await self.update_protection_group_with_options_async(request, runtime)

    def update_recovery_plan_with_options(
        self,
        request: main_models.UpdateRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.content):
            query['Content'] = request.content
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.recovery_plan_id):
            query['RecoveryPlanId'] = request.recovery_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateRecoveryPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_recovery_plan_with_options_async(
        self,
        request: main_models.UpdateRecoveryPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateRecoveryPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.content):
            query['Content'] = request.content
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.recovery_plan_id):
            query['RecoveryPlanId'] = request.recovery_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateRecoveryPlan',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateRecoveryPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_recovery_plan(
        self,
        request: main_models.UpdateRecoveryPlanRequest,
    ) -> main_models.UpdateRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return self.update_recovery_plan_with_options(request, runtime)

    async def update_recovery_plan_async(
        self,
        request: main_models.UpdateRecoveryPlanRequest,
    ) -> main_models.UpdateRecoveryPlanResponse:
        runtime = RuntimeOptions()
        return await self.update_recovery_plan_with_options_async(request, runtime)

    def update_security_group_mapping_with_options(
        self,
        request: main_models.UpdateSecurityGroupMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSecurityGroupMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_create_security_group):
            body['AutoCreateSecurityGroup'] = request.auto_create_security_group
        if not DaraCore.is_null(request.auto_sync_rule):
            body['AutoSyncRule'] = request.auto_sync_rule
        if not DaraCore.is_null(request.create_security_group_name):
            body['CreateSecurityGroupName'] = request.create_security_group_name
        if not DaraCore.is_null(request.dr_infrastructure_id):
            body['DrInfrastructureId'] = request.dr_infrastructure_id
        if not DaraCore.is_null(request.primary_security_group_id):
            body['PrimarySecurityGroupId'] = request.primary_security_group_id
        if not DaraCore.is_null(request.product_infrastructure_id):
            body['ProductInfrastructureId'] = request.product_infrastructure_id
        if not DaraCore.is_null(request.secondary_security_group_id):
            body['SecondarySecurityGroupId'] = request.secondary_security_group_id
        if not DaraCore.is_null(request.security_group_mapping_id):
            body['SecurityGroupMappingId'] = request.security_group_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSecurityGroupMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSecurityGroupMappingResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_security_group_mapping_with_options_async(
        self,
        request: main_models.UpdateSecurityGroupMappingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSecurityGroupMappingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_create_security_group):
            body['AutoCreateSecurityGroup'] = request.auto_create_security_group
        if not DaraCore.is_null(request.auto_sync_rule):
            body['AutoSyncRule'] = request.auto_sync_rule
        if not DaraCore.is_null(request.create_security_group_name):
            body['CreateSecurityGroupName'] = request.create_security_group_name
        if not DaraCore.is_null(request.dr_infrastructure_id):
            body['DrInfrastructureId'] = request.dr_infrastructure_id
        if not DaraCore.is_null(request.primary_security_group_id):
            body['PrimarySecurityGroupId'] = request.primary_security_group_id
        if not DaraCore.is_null(request.product_infrastructure_id):
            body['ProductInfrastructureId'] = request.product_infrastructure_id
        if not DaraCore.is_null(request.secondary_security_group_id):
            body['SecondarySecurityGroupId'] = request.secondary_security_group_id
        if not DaraCore.is_null(request.security_group_mapping_id):
            body['SecurityGroupMappingId'] = request.security_group_mapping_id
        if not DaraCore.is_null(request.site_pair_id):
            body['SitePairId'] = request.site_pair_id
        if not DaraCore.is_null(request.site_scope_type):
            body['SiteScopeType'] = request.site_scope_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSecurityGroupMapping',
            version = '2017-09-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSecurityGroupMappingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_security_group_mapping(
        self,
        request: main_models.UpdateSecurityGroupMappingRequest,
    ) -> main_models.UpdateSecurityGroupMappingResponse:
        runtime = RuntimeOptions()
        return self.update_security_group_mapping_with_options(request, runtime)

    async def update_security_group_mapping_async(
        self,
        request: main_models.UpdateSecurityGroupMappingRequest,
    ) -> main_models.UpdateSecurityGroupMappingResponse:
        runtime = RuntimeOptions()
        return await self.update_security_group_mapping_with_options_async(request, runtime)
