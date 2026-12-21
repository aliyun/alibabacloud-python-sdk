# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_sasrasp20240727 import models as main_models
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
        self._product_id = 'SasRasp'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('sasrasp', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def describe_attack_protection_count_with_options(
        self,
        request: main_models.DescribeAttackProtectionCountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAttackProtectionCountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['AgentType'] = request.agent_type
        if not DaraCore.is_null(request.end_timestamp):
            query['EndTimestamp'] = request.end_timestamp
        if not DaraCore.is_null(request.start_timestamp):
            query['StartTimestamp'] = request.start_timestamp
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAttackProtectionCount',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAttackProtectionCountResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_attack_protection_count_with_options_async(
        self,
        request: main_models.DescribeAttackProtectionCountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAttackProtectionCountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['AgentType'] = request.agent_type
        if not DaraCore.is_null(request.end_timestamp):
            query['EndTimestamp'] = request.end_timestamp
        if not DaraCore.is_null(request.start_timestamp):
            query['StartTimestamp'] = request.start_timestamp
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAttackProtectionCount',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAttackProtectionCountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_attack_protection_count(
        self,
        request: main_models.DescribeAttackProtectionCountRequest,
    ) -> main_models.DescribeAttackProtectionCountResponse:
        runtime = RuntimeOptions()
        return self.describe_attack_protection_count_with_options(request, runtime)

    async def describe_attack_protection_count_async(
        self,
        request: main_models.DescribeAttackProtectionCountRequest,
    ) -> main_models.DescribeAttackProtectionCountResponse:
        runtime = RuntimeOptions()
        return await self.describe_attack_protection_count_with_options_async(request, runtime)

    def describe_attacks_with_options(
        self,
        request: main_models.DescribeAttacksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAttacksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['AgentType'] = request.agent_type
        if not DaraCore.is_null(request.application_id):
            query['ApplicationId'] = request.application_id
        if not DaraCore.is_null(request.attack_host_id):
            query['AttackHostId'] = request.attack_host_id
        if not DaraCore.is_null(request.attack_type):
            query['AttackType'] = request.attack_type
        if not DaraCore.is_null(request.attack_url):
            query['AttackUrl'] = request.attack_url
        if not DaraCore.is_null(request.end_timestamp):
            query['EndTimestamp'] = request.end_timestamp
        if not DaraCore.is_null(request.handle_status):
            query['HandleStatus'] = request.handle_status
        if not DaraCore.is_null(request.handler_type):
            query['HandlerType'] = request.handler_type
        if not DaraCore.is_null(request.hostname):
            query['Hostname'] = request.hostname
        if not DaraCore.is_null(request.ip):
            query['Ip'] = request.ip
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.pid):
            query['Pid'] = request.pid
        if not DaraCore.is_null(request.rasp_type):
            query['RaspType'] = request.rasp_type
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.remote):
            query['Remote'] = request.remote
        if not DaraCore.is_null(request.severity):
            query['Severity'] = request.severity
        if not DaraCore.is_null(request.start_timestamp):
            query['StartTimestamp'] = request.start_timestamp
        if not DaraCore.is_null(request.union_id):
            query['UnionId'] = request.union_id
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAttacks',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAttacksResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_attacks_with_options_async(
        self,
        request: main_models.DescribeAttacksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAttacksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['AgentType'] = request.agent_type
        if not DaraCore.is_null(request.application_id):
            query['ApplicationId'] = request.application_id
        if not DaraCore.is_null(request.attack_host_id):
            query['AttackHostId'] = request.attack_host_id
        if not DaraCore.is_null(request.attack_type):
            query['AttackType'] = request.attack_type
        if not DaraCore.is_null(request.attack_url):
            query['AttackUrl'] = request.attack_url
        if not DaraCore.is_null(request.end_timestamp):
            query['EndTimestamp'] = request.end_timestamp
        if not DaraCore.is_null(request.handle_status):
            query['HandleStatus'] = request.handle_status
        if not DaraCore.is_null(request.handler_type):
            query['HandlerType'] = request.handler_type
        if not DaraCore.is_null(request.hostname):
            query['Hostname'] = request.hostname
        if not DaraCore.is_null(request.ip):
            query['Ip'] = request.ip
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.pid):
            query['Pid'] = request.pid
        if not DaraCore.is_null(request.rasp_type):
            query['RaspType'] = request.rasp_type
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.remote):
            query['Remote'] = request.remote
        if not DaraCore.is_null(request.severity):
            query['Severity'] = request.severity
        if not DaraCore.is_null(request.start_timestamp):
            query['StartTimestamp'] = request.start_timestamp
        if not DaraCore.is_null(request.union_id):
            query['UnionId'] = request.union_id
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAttacks',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAttacksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_attacks(
        self,
        request: main_models.DescribeAttacksRequest,
    ) -> main_models.DescribeAttacksResponse:
        runtime = RuntimeOptions()
        return self.describe_attacks_with_options(request, runtime)

    async def describe_attacks_async(
        self,
        request: main_models.DescribeAttacksRequest,
    ) -> main_models.DescribeAttacksResponse:
        runtime = RuntimeOptions()
        return await self.describe_attacks_with_options_async(request, runtime)

    def describe_sae_msg_by_pod_list_with_options(
        self,
        request: main_models.DescribeSaeMsgByPodListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSaeMsgByPodListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.pod_id_list):
            query['PodIdList'] = request.pod_id_list
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSaeMsgByPodList',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSaeMsgByPodListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sae_msg_by_pod_list_with_options_async(
        self,
        request: main_models.DescribeSaeMsgByPodListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSaeMsgByPodListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.pod_id_list):
            query['PodIdList'] = request.pod_id_list
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSaeMsgByPodList',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSaeMsgByPodListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sae_msg_by_pod_list(
        self,
        request: main_models.DescribeSaeMsgByPodListRequest,
    ) -> main_models.DescribeSaeMsgByPodListResponse:
        runtime = RuntimeOptions()
        return self.describe_sae_msg_by_pod_list_with_options(request, runtime)

    async def describe_sae_msg_by_pod_list_async(
        self,
        request: main_models.DescribeSaeMsgByPodListRequest,
    ) -> main_models.DescribeSaeMsgByPodListResponse:
        runtime = RuntimeOptions()
        return await self.describe_sae_msg_by_pod_list_with_options_async(request, runtime)

    def describe_sas_applications_with_options(
        self,
        request: main_models.DescribeSasApplicationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasApplicationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.application_name):
            query['ApplicationName'] = request.application_name
        if not DaraCore.is_null(request.exclude_has_ip_task):
            query['ExcludeHasIpTask'] = request.exclude_has_ip_task
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.protection_mode):
            query['ProtectionMode'] = request.protection_mode
        if not DaraCore.is_null(request.protection_switch):
            query['ProtectionSwitch'] = request.protection_switch
        if not DaraCore.is_null(request.rasp_type):
            query['RaspType'] = request.rasp_type
        if not DaraCore.is_null(request.sort_field):
            query['SortField'] = request.sort_field
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasApplications',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasApplicationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sas_applications_with_options_async(
        self,
        request: main_models.DescribeSasApplicationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasApplicationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.application_name):
            query['ApplicationName'] = request.application_name
        if not DaraCore.is_null(request.exclude_has_ip_task):
            query['ExcludeHasIpTask'] = request.exclude_has_ip_task
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.protection_mode):
            query['ProtectionMode'] = request.protection_mode
        if not DaraCore.is_null(request.protection_switch):
            query['ProtectionSwitch'] = request.protection_switch
        if not DaraCore.is_null(request.rasp_type):
            query['RaspType'] = request.rasp_type
        if not DaraCore.is_null(request.sort_field):
            query['SortField'] = request.sort_field
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasApplications',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasApplicationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sas_applications(
        self,
        request: main_models.DescribeSasApplicationsRequest,
    ) -> main_models.DescribeSasApplicationsResponse:
        runtime = RuntimeOptions()
        return self.describe_sas_applications_with_options(request, runtime)

    async def describe_sas_applications_async(
        self,
        request: main_models.DescribeSasApplicationsRequest,
    ) -> main_models.DescribeSasApplicationsResponse:
        runtime = RuntimeOptions()
        return await self.describe_sas_applications_with_options_async(request, runtime)

    def describe_sas_attach_records_with_options(
        self,
        request: main_models.DescribeSasAttachRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasAttachRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.application_id):
            query['ApplicationId'] = request.application_id
        if not DaraCore.is_null(request.attach_region_id):
            query['AttachRegionId'] = request.attach_region_id
        if not DaraCore.is_null(request.attach_state):
            query['AttachState'] = request.attach_state
        if not DaraCore.is_null(request.attach_switch):
            query['AttachSwitch'] = request.attach_switch
        if not DaraCore.is_null(request.ecs_uu_id):
            query['EcsUuID'] = request.ecs_uu_id
        if not DaraCore.is_null(request.host_id_list):
            query['HostIdList'] = request.host_id_list
        if not DaraCore.is_null(request.install_state):
            query['InstallState'] = request.install_state
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.internet_ip):
            query['InternetIp'] = request.internet_ip
        if not DaraCore.is_null(request.intranet_ip):
            query['IntranetIp'] = request.intranet_ip
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sae_app_id):
            query['SaeAppId'] = request.sae_app_id
        if not DaraCore.is_null(request.vendor_name):
            query['VendorName'] = request.vendor_name
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasAttachRecords',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasAttachRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sas_attach_records_with_options_async(
        self,
        request: main_models.DescribeSasAttachRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasAttachRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.application_id):
            query['ApplicationId'] = request.application_id
        if not DaraCore.is_null(request.attach_region_id):
            query['AttachRegionId'] = request.attach_region_id
        if not DaraCore.is_null(request.attach_state):
            query['AttachState'] = request.attach_state
        if not DaraCore.is_null(request.attach_switch):
            query['AttachSwitch'] = request.attach_switch
        if not DaraCore.is_null(request.ecs_uu_id):
            query['EcsUuID'] = request.ecs_uu_id
        if not DaraCore.is_null(request.host_id_list):
            query['HostIdList'] = request.host_id_list
        if not DaraCore.is_null(request.install_state):
            query['InstallState'] = request.install_state
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.internet_ip):
            query['InternetIp'] = request.internet_ip
        if not DaraCore.is_null(request.intranet_ip):
            query['IntranetIp'] = request.intranet_ip
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sae_app_id):
            query['SaeAppId'] = request.sae_app_id
        if not DaraCore.is_null(request.vendor_name):
            query['VendorName'] = request.vendor_name
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasAttachRecords',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasAttachRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sas_attach_records(
        self,
        request: main_models.DescribeSasAttachRecordsRequest,
    ) -> main_models.DescribeSasAttachRecordsResponse:
        runtime = RuntimeOptions()
        return self.describe_sas_attach_records_with_options(request, runtime)

    async def describe_sas_attach_records_async(
        self,
        request: main_models.DescribeSasAttachRecordsRequest,
    ) -> main_models.DescribeSasAttachRecordsResponse:
        runtime = RuntimeOptions()
        return await self.describe_sas_attach_records_with_options_async(request, runtime)

    def describe_sas_ecs_attach_msg_with_options(
        self,
        request: main_models.DescribeSasEcsAttachMsgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasEcsAttachMsgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ecs_uu_id):
            query['EcsUuID'] = request.ecs_uu_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasEcsAttachMsg',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasEcsAttachMsgResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sas_ecs_attach_msg_with_options_async(
        self,
        request: main_models.DescribeSasEcsAttachMsgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasEcsAttachMsgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ecs_uu_id):
            query['EcsUuID'] = request.ecs_uu_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        body = {}
        if not DaraCore.is_null(request.lang):
            body['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasEcsAttachMsg',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasEcsAttachMsgResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sas_ecs_attach_msg(
        self,
        request: main_models.DescribeSasEcsAttachMsgRequest,
    ) -> main_models.DescribeSasEcsAttachMsgResponse:
        runtime = RuntimeOptions()
        return self.describe_sas_ecs_attach_msg_with_options(request, runtime)

    async def describe_sas_ecs_attach_msg_async(
        self,
        request: main_models.DescribeSasEcsAttachMsgRequest,
    ) -> main_models.DescribeSasEcsAttachMsgResponse:
        runtime = RuntimeOptions()
        return await self.describe_sas_ecs_attach_msg_with_options_async(request, runtime)

    def describe_sas_instances_with_options(
        self,
        request: main_models.DescribeSasInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_method):
            query['AccessMethod'] = request.access_method
        if not DaraCore.is_null(request.agent_version):
            query['AgentVersion'] = request.agent_version
        if not DaraCore.is_null(request.application_id):
            query['ApplicationId'] = request.application_id
        if not DaraCore.is_null(request.circuit_switch):
            query['CircuitSwitch'] = request.circuit_switch
        if not DaraCore.is_null(request.host_id_list):
            query['HostIdList'] = request.host_id_list
        if not DaraCore.is_null(request.host_name):
            query['HostName'] = request.host_name
        if not DaraCore.is_null(request.hostname):
            query['Hostname'] = request.hostname
        if not DaraCore.is_null(request.ip):
            query['Ip'] = request.ip
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.rasp_type):
            query['RaspType'] = request.rasp_type
        if not DaraCore.is_null(request.sale_validity):
            query['SaleValidity'] = request.sale_validity
        if not DaraCore.is_null(request.state):
            query['State'] = request.state
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasInstances',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sas_instances_with_options_async(
        self,
        request: main_models.DescribeSasInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSasInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_method):
            query['AccessMethod'] = request.access_method
        if not DaraCore.is_null(request.agent_version):
            query['AgentVersion'] = request.agent_version
        if not DaraCore.is_null(request.application_id):
            query['ApplicationId'] = request.application_id
        if not DaraCore.is_null(request.circuit_switch):
            query['CircuitSwitch'] = request.circuit_switch
        if not DaraCore.is_null(request.host_id_list):
            query['HostIdList'] = request.host_id_list
        if not DaraCore.is_null(request.host_name):
            query['HostName'] = request.host_name
        if not DaraCore.is_null(request.hostname):
            query['Hostname'] = request.hostname
        if not DaraCore.is_null(request.ip):
            query['Ip'] = request.ip
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.rasp_type):
            query['RaspType'] = request.rasp_type
        if not DaraCore.is_null(request.sale_validity):
            query['SaleValidity'] = request.sale_validity
        if not DaraCore.is_null(request.state):
            query['State'] = request.state
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSasInstances',
            version = '2024-07-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSasInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sas_instances(
        self,
        request: main_models.DescribeSasInstancesRequest,
    ) -> main_models.DescribeSasInstancesResponse:
        runtime = RuntimeOptions()
        return self.describe_sas_instances_with_options(request, runtime)

    async def describe_sas_instances_async(
        self,
        request: main_models.DescribeSasInstancesRequest,
    ) -> main_models.DescribeSasInstancesResponse:
        runtime = RuntimeOptions()
        return await self.describe_sas_instances_with_options_async(request, runtime)
