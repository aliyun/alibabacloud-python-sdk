# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from alibabacloud_waf_openapi20190910 import models as main_models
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
        self._product_id = 'waf-openapi'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'cn-qingdao': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-beijing': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-chengdu': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-zhangjiakou': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-huhehaote': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-hangzhou': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-shanghai': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-shenzhen': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-heyuan': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-wulanchabu': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-hongkong': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'ap-southeast-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'ap-southeast-2': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'ap-southeast-3': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'ap-southeast-5': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'eu-west-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'us-west-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'us-east-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'eu-central-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'me-east-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'ap-south-1': 'wafopenapi.ap-southeast-1.aliyuncs.com',
            'cn-shanghai-finance-1': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-shenzhen-finance-1': 'wafopenapi.cn-hangzhou.aliyuncs.com',
            'cn-north-2-gov-1': 'wafopenapi.cn-hangzhou.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('waf-openapi', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def create_certificate_with_options(
        self,
        request: main_models.CreateCertificateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCertificateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.certificate):
            query['Certificate'] = request.certificate
        if not DaraCore.is_null(request.certificate_name):
            query['CertificateName'] = request.certificate_name
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.private_key):
            query['PrivateKey'] = request.private_key
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCertificate',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCertificateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_certificate_with_options_async(
        self,
        request: main_models.CreateCertificateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCertificateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.certificate):
            query['Certificate'] = request.certificate
        if not DaraCore.is_null(request.certificate_name):
            query['CertificateName'] = request.certificate_name
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.private_key):
            query['PrivateKey'] = request.private_key
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCertificate',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCertificateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_certificate(
        self,
        request: main_models.CreateCertificateRequest,
    ) -> main_models.CreateCertificateResponse:
        runtime = RuntimeOptions()
        return self.create_certificate_with_options(request, runtime)

    async def create_certificate_async(
        self,
        request: main_models.CreateCertificateRequest,
    ) -> main_models.CreateCertificateResponse:
        runtime = RuntimeOptions()
        return await self.create_certificate_with_options_async(request, runtime)

    def create_certificate_by_certificate_id_with_options(
        self,
        request: main_models.CreateCertificateByCertificateIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCertificateByCertificateIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.certificate_id):
            query['CertificateId'] = request.certificate_id
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCertificateByCertificateId',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCertificateByCertificateIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_certificate_by_certificate_id_with_options_async(
        self,
        request: main_models.CreateCertificateByCertificateIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCertificateByCertificateIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.certificate_id):
            query['CertificateId'] = request.certificate_id
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCertificateByCertificateId',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCertificateByCertificateIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_certificate_by_certificate_id(
        self,
        request: main_models.CreateCertificateByCertificateIdRequest,
    ) -> main_models.CreateCertificateByCertificateIdResponse:
        runtime = RuntimeOptions()
        return self.create_certificate_by_certificate_id_with_options(request, runtime)

    async def create_certificate_by_certificate_id_async(
        self,
        request: main_models.CreateCertificateByCertificateIdRequest,
    ) -> main_models.CreateCertificateByCertificateIdResponse:
        runtime = RuntimeOptions()
        return await self.create_certificate_by_certificate_id_with_options_async(request, runtime)

    def create_domain_with_options(
        self,
        request: main_models.CreateDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_header_mode):
            query['AccessHeaderMode'] = request.access_header_mode
        if not DaraCore.is_null(request.access_headers):
            query['AccessHeaders'] = request.access_headers
        if not DaraCore.is_null(request.access_type):
            query['AccessType'] = request.access_type
        if not DaraCore.is_null(request.cloud_native_instances):
            query['CloudNativeInstances'] = request.cloud_native_instances
        if not DaraCore.is_null(request.cluster_type):
            query['ClusterType'] = request.cluster_type
        if not DaraCore.is_null(request.connection_time):
            query['ConnectionTime'] = request.connection_time
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.http_2port):
            query['Http2Port'] = request.http_2port
        if not DaraCore.is_null(request.http_port):
            query['HttpPort'] = request.http_port
        if not DaraCore.is_null(request.http_to_user_ip):
            query['HttpToUserIp'] = request.http_to_user_ip
        if not DaraCore.is_null(request.https_port):
            query['HttpsPort'] = request.https_port
        if not DaraCore.is_null(request.https_redirect):
            query['HttpsRedirect'] = request.https_redirect
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.ip_follow_status):
            query['IpFollowStatus'] = request.ip_follow_status
        if not DaraCore.is_null(request.is_access_product):
            query['IsAccessProduct'] = request.is_access_product
        if not DaraCore.is_null(request.keepalive):
            query['Keepalive'] = request.keepalive
        if not DaraCore.is_null(request.keepalive_requests):
            query['KeepaliveRequests'] = request.keepalive_requests
        if not DaraCore.is_null(request.keepalive_timeout):
            query['KeepaliveTimeout'] = request.keepalive_timeout
        if not DaraCore.is_null(request.load_balancing):
            query['LoadBalancing'] = request.load_balancing
        if not DaraCore.is_null(request.log_headers):
            query['LogHeaders'] = request.log_headers
        if not DaraCore.is_null(request.read_time):
            query['ReadTime'] = request.read_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.retry):
            query['Retry'] = request.retry
        if not DaraCore.is_null(request.sni_host):
            query['SniHost'] = request.sni_host
        if not DaraCore.is_null(request.sni_status):
            query['SniStatus'] = request.sni_status
        if not DaraCore.is_null(request.source_ips):
            query['SourceIps'] = request.source_ips
        if not DaraCore.is_null(request.write_time):
            query['WriteTime'] = request.write_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_domain_with_options_async(
        self,
        request: main_models.CreateDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_header_mode):
            query['AccessHeaderMode'] = request.access_header_mode
        if not DaraCore.is_null(request.access_headers):
            query['AccessHeaders'] = request.access_headers
        if not DaraCore.is_null(request.access_type):
            query['AccessType'] = request.access_type
        if not DaraCore.is_null(request.cloud_native_instances):
            query['CloudNativeInstances'] = request.cloud_native_instances
        if not DaraCore.is_null(request.cluster_type):
            query['ClusterType'] = request.cluster_type
        if not DaraCore.is_null(request.connection_time):
            query['ConnectionTime'] = request.connection_time
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.http_2port):
            query['Http2Port'] = request.http_2port
        if not DaraCore.is_null(request.http_port):
            query['HttpPort'] = request.http_port
        if not DaraCore.is_null(request.http_to_user_ip):
            query['HttpToUserIp'] = request.http_to_user_ip
        if not DaraCore.is_null(request.https_port):
            query['HttpsPort'] = request.https_port
        if not DaraCore.is_null(request.https_redirect):
            query['HttpsRedirect'] = request.https_redirect
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.ip_follow_status):
            query['IpFollowStatus'] = request.ip_follow_status
        if not DaraCore.is_null(request.is_access_product):
            query['IsAccessProduct'] = request.is_access_product
        if not DaraCore.is_null(request.keepalive):
            query['Keepalive'] = request.keepalive
        if not DaraCore.is_null(request.keepalive_requests):
            query['KeepaliveRequests'] = request.keepalive_requests
        if not DaraCore.is_null(request.keepalive_timeout):
            query['KeepaliveTimeout'] = request.keepalive_timeout
        if not DaraCore.is_null(request.load_balancing):
            query['LoadBalancing'] = request.load_balancing
        if not DaraCore.is_null(request.log_headers):
            query['LogHeaders'] = request.log_headers
        if not DaraCore.is_null(request.read_time):
            query['ReadTime'] = request.read_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.retry):
            query['Retry'] = request.retry
        if not DaraCore.is_null(request.sni_host):
            query['SniHost'] = request.sni_host
        if not DaraCore.is_null(request.sni_status):
            query['SniStatus'] = request.sni_status
        if not DaraCore.is_null(request.source_ips):
            query['SourceIps'] = request.source_ips
        if not DaraCore.is_null(request.write_time):
            query['WriteTime'] = request.write_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_domain(
        self,
        request: main_models.CreateDomainRequest,
    ) -> main_models.CreateDomainResponse:
        runtime = RuntimeOptions()
        return self.create_domain_with_options(request, runtime)

    async def create_domain_async(
        self,
        request: main_models.CreateDomainRequest,
    ) -> main_models.CreateDomainResponse:
        runtime = RuntimeOptions()
        return await self.create_domain_with_options_async(request, runtime)

    def create_protection_module_rule_with_options(
        self,
        request: main_models.CreateProtectionModuleRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProtectionModuleRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProtectionModuleRule',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProtectionModuleRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_protection_module_rule_with_options_async(
        self,
        request: main_models.CreateProtectionModuleRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProtectionModuleRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProtectionModuleRule',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProtectionModuleRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_protection_module_rule(
        self,
        request: main_models.CreateProtectionModuleRuleRequest,
    ) -> main_models.CreateProtectionModuleRuleResponse:
        runtime = RuntimeOptions()
        return self.create_protection_module_rule_with_options(request, runtime)

    async def create_protection_module_rule_async(
        self,
        request: main_models.CreateProtectionModuleRuleRequest,
    ) -> main_models.CreateProtectionModuleRuleResponse:
        runtime = RuntimeOptions()
        return await self.create_protection_module_rule_with_options_async(request, runtime)

    def delete_domain_with_options(
        self,
        request: main_models.DeleteDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_domain_with_options_async(
        self,
        request: main_models.DeleteDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_domain(
        self,
        request: main_models.DeleteDomainRequest,
    ) -> main_models.DeleteDomainResponse:
        runtime = RuntimeOptions()
        return self.delete_domain_with_options(request, runtime)

    async def delete_domain_async(
        self,
        request: main_models.DeleteDomainRequest,
    ) -> main_models.DeleteDomainResponse:
        runtime = RuntimeOptions()
        return await self.delete_domain_with_options_async(request, runtime)

    def delete_instance_with_options(
        self,
        request: main_models.DeleteInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInstance',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_instance_with_options_async(
        self,
        request: main_models.DeleteInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInstance',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_instance(
        self,
        request: main_models.DeleteInstanceRequest,
    ) -> main_models.DeleteInstanceResponse:
        runtime = RuntimeOptions()
        return self.delete_instance_with_options(request, runtime)

    async def delete_instance_async(
        self,
        request: main_models.DeleteInstanceRequest,
    ) -> main_models.DeleteInstanceResponse:
        runtime = RuntimeOptions()
        return await self.delete_instance_with_options_async(request, runtime)

    def delete_protection_module_rule_with_options(
        self,
        request: main_models.DeleteProtectionModuleRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProtectionModuleRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProtectionModuleRule',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProtectionModuleRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_protection_module_rule_with_options_async(
        self,
        request: main_models.DeleteProtectionModuleRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProtectionModuleRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProtectionModuleRule',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProtectionModuleRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_protection_module_rule(
        self,
        request: main_models.DeleteProtectionModuleRuleRequest,
    ) -> main_models.DeleteProtectionModuleRuleResponse:
        runtime = RuntimeOptions()
        return self.delete_protection_module_rule_with_options(request, runtime)

    async def delete_protection_module_rule_async(
        self,
        request: main_models.DeleteProtectionModuleRuleRequest,
    ) -> main_models.DeleteProtectionModuleRuleResponse:
        runtime = RuntimeOptions()
        return await self.delete_protection_module_rule_with_options_async(request, runtime)

    def describe_cert_match_status_with_options(
        self,
        request: main_models.DescribeCertMatchStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCertMatchStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.certificate):
            query['Certificate'] = request.certificate
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.private_key):
            query['PrivateKey'] = request.private_key
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCertMatchStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCertMatchStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_cert_match_status_with_options_async(
        self,
        request: main_models.DescribeCertMatchStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCertMatchStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.certificate):
            query['Certificate'] = request.certificate
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.private_key):
            query['PrivateKey'] = request.private_key
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCertMatchStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCertMatchStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_cert_match_status(
        self,
        request: main_models.DescribeCertMatchStatusRequest,
    ) -> main_models.DescribeCertMatchStatusResponse:
        runtime = RuntimeOptions()
        return self.describe_cert_match_status_with_options(request, runtime)

    async def describe_cert_match_status_async(
        self,
        request: main_models.DescribeCertMatchStatusRequest,
    ) -> main_models.DescribeCertMatchStatusResponse:
        runtime = RuntimeOptions()
        return await self.describe_cert_match_status_with_options_async(request, runtime)

    def describe_certificates_with_options(
        self,
        request: main_models.DescribeCertificatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCertificatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCertificates',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCertificatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_certificates_with_options_async(
        self,
        request: main_models.DescribeCertificatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCertificatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCertificates',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCertificatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_certificates(
        self,
        request: main_models.DescribeCertificatesRequest,
    ) -> main_models.DescribeCertificatesResponse:
        runtime = RuntimeOptions()
        return self.describe_certificates_with_options(request, runtime)

    async def describe_certificates_async(
        self,
        request: main_models.DescribeCertificatesRequest,
    ) -> main_models.DescribeCertificatesResponse:
        runtime = RuntimeOptions()
        return await self.describe_certificates_with_options_async(request, runtime)

    def describe_domain_with_options(
        self,
        request: main_models.DescribeDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_domain_with_options_async(
        self,
        request: main_models.DescribeDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_domain(
        self,
        request: main_models.DescribeDomainRequest,
    ) -> main_models.DescribeDomainResponse:
        runtime = RuntimeOptions()
        return self.describe_domain_with_options(request, runtime)

    async def describe_domain_async(
        self,
        request: main_models.DescribeDomainRequest,
    ) -> main_models.DescribeDomainResponse:
        runtime = RuntimeOptions()
        return await self.describe_domain_with_options_async(request, runtime)

    def describe_domain_advance_configs_with_options(
        self,
        request: main_models.DescribeDomainAdvanceConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainAdvanceConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_list):
            query['DomainList'] = request.domain_list
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainAdvanceConfigs',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainAdvanceConfigsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_domain_advance_configs_with_options_async(
        self,
        request: main_models.DescribeDomainAdvanceConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainAdvanceConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_list):
            query['DomainList'] = request.domain_list
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainAdvanceConfigs',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainAdvanceConfigsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_domain_advance_configs(
        self,
        request: main_models.DescribeDomainAdvanceConfigsRequest,
    ) -> main_models.DescribeDomainAdvanceConfigsResponse:
        runtime = RuntimeOptions()
        return self.describe_domain_advance_configs_with_options(request, runtime)

    async def describe_domain_advance_configs_async(
        self,
        request: main_models.DescribeDomainAdvanceConfigsRequest,
    ) -> main_models.DescribeDomainAdvanceConfigsResponse:
        runtime = RuntimeOptions()
        return await self.describe_domain_advance_configs_with_options_async(request, runtime)

    def describe_domain_basic_configs_with_options(
        self,
        request: main_models.DescribeDomainBasicConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainBasicConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_type):
            query['AccessType'] = request.access_type
        if not DaraCore.is_null(request.cloud_native_product_id):
            query['CloudNativeProductId'] = request.cloud_native_product_id
        if not DaraCore.is_null(request.domain_key):
            query['DomainKey'] = request.domain_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainBasicConfigs',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainBasicConfigsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_domain_basic_configs_with_options_async(
        self,
        request: main_models.DescribeDomainBasicConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainBasicConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_type):
            query['AccessType'] = request.access_type
        if not DaraCore.is_null(request.cloud_native_product_id):
            query['CloudNativeProductId'] = request.cloud_native_product_id
        if not DaraCore.is_null(request.domain_key):
            query['DomainKey'] = request.domain_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainBasicConfigs',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainBasicConfigsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_domain_basic_configs(
        self,
        request: main_models.DescribeDomainBasicConfigsRequest,
    ) -> main_models.DescribeDomainBasicConfigsResponse:
        runtime = RuntimeOptions()
        return self.describe_domain_basic_configs_with_options(request, runtime)

    async def describe_domain_basic_configs_async(
        self,
        request: main_models.DescribeDomainBasicConfigsRequest,
    ) -> main_models.DescribeDomainBasicConfigsResponse:
        runtime = RuntimeOptions()
        return await self.describe_domain_basic_configs_with_options_async(request, runtime)

    def describe_domain_list_with_options(
        self,
        request: main_models.DescribeDomainListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_name):
            query['DomainName'] = request.domain_name
        if not DaraCore.is_null(request.domain_names):
            query['DomainNames'] = request.domain_names
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.is_sub):
            query['IsSub'] = request.is_sub
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainList',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_domain_list_with_options_async(
        self,
        request: main_models.DescribeDomainListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_name):
            query['DomainName'] = request.domain_name
        if not DaraCore.is_null(request.domain_names):
            query['DomainNames'] = request.domain_names
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.is_sub):
            query['IsSub'] = request.is_sub
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainList',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_domain_list(
        self,
        request: main_models.DescribeDomainListRequest,
    ) -> main_models.DescribeDomainListResponse:
        runtime = RuntimeOptions()
        return self.describe_domain_list_with_options(request, runtime)

    async def describe_domain_list_async(
        self,
        request: main_models.DescribeDomainListRequest,
    ) -> main_models.DescribeDomainListResponse:
        runtime = RuntimeOptions()
        return await self.describe_domain_list_with_options_async(request, runtime)

    def describe_domain_names_with_options(
        self,
        request: main_models.DescribeDomainNamesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainNamesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainNames',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainNamesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_domain_names_with_options_async(
        self,
        request: main_models.DescribeDomainNamesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainNamesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainNames',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainNamesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_domain_names(
        self,
        request: main_models.DescribeDomainNamesRequest,
    ) -> main_models.DescribeDomainNamesResponse:
        runtime = RuntimeOptions()
        return self.describe_domain_names_with_options(request, runtime)

    async def describe_domain_names_async(
        self,
        request: main_models.DescribeDomainNamesRequest,
    ) -> main_models.DescribeDomainNamesResponse:
        runtime = RuntimeOptions()
        return await self.describe_domain_names_with_options_async(request, runtime)

    def describe_domain_rule_group_with_options(
        self,
        request: main_models.DescribeDomainRuleGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainRuleGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainRuleGroup',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainRuleGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_domain_rule_group_with_options_async(
        self,
        request: main_models.DescribeDomainRuleGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDomainRuleGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDomainRuleGroup',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDomainRuleGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_domain_rule_group(
        self,
        request: main_models.DescribeDomainRuleGroupRequest,
    ) -> main_models.DescribeDomainRuleGroupResponse:
        runtime = RuntimeOptions()
        return self.describe_domain_rule_group_with_options(request, runtime)

    async def describe_domain_rule_group_async(
        self,
        request: main_models.DescribeDomainRuleGroupRequest,
    ) -> main_models.DescribeDomainRuleGroupResponse:
        runtime = RuntimeOptions()
        return await self.describe_domain_rule_group_with_options_async(request, runtime)

    def describe_instance_info_with_options(
        self,
        request: main_models.DescribeInstanceInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceInfo',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_info_with_options_async(
        self,
        request: main_models.DescribeInstanceInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceInfo',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_info(
        self,
        request: main_models.DescribeInstanceInfoRequest,
    ) -> main_models.DescribeInstanceInfoResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_info_with_options(request, runtime)

    async def describe_instance_info_async(
        self,
        request: main_models.DescribeInstanceInfoRequest,
    ) -> main_models.DescribeInstanceInfoResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_info_with_options_async(request, runtime)

    def describe_instance_spec_info_with_options(
        self,
        request: main_models.DescribeInstanceSpecInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceSpecInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceSpecInfo',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceSpecInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_spec_info_with_options_async(
        self,
        request: main_models.DescribeInstanceSpecInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceSpecInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceSpecInfo',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceSpecInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_spec_info(
        self,
        request: main_models.DescribeInstanceSpecInfoRequest,
    ) -> main_models.DescribeInstanceSpecInfoResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_spec_info_with_options(request, runtime)

    async def describe_instance_spec_info_async(
        self,
        request: main_models.DescribeInstanceSpecInfoRequest,
    ) -> main_models.DescribeInstanceSpecInfoResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_spec_info_with_options_async(request, runtime)

    def describe_log_service_status_with_options(
        self,
        request: main_models.DescribeLogServiceStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLogServiceStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_names):
            query['DomainNames'] = request.domain_names
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLogServiceStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLogServiceStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_log_service_status_with_options_async(
        self,
        request: main_models.DescribeLogServiceStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLogServiceStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_names):
            query['DomainNames'] = request.domain_names
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLogServiceStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLogServiceStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_log_service_status(
        self,
        request: main_models.DescribeLogServiceStatusRequest,
    ) -> main_models.DescribeLogServiceStatusResponse:
        runtime = RuntimeOptions()
        return self.describe_log_service_status_with_options(request, runtime)

    async def describe_log_service_status_async(
        self,
        request: main_models.DescribeLogServiceStatusRequest,
    ) -> main_models.DescribeLogServiceStatusResponse:
        runtime = RuntimeOptions()
        return await self.describe_log_service_status_with_options_async(request, runtime)

    def describe_protection_module_code_config_with_options(
        self,
        request: main_models.DescribeProtectionModuleCodeConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleCodeConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code_type):
            query['CodeType'] = request.code_type
        if not DaraCore.is_null(request.code_value):
            query['CodeValue'] = request.code_value
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleCodeConfig',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleCodeConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_protection_module_code_config_with_options_async(
        self,
        request: main_models.DescribeProtectionModuleCodeConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleCodeConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code_type):
            query['CodeType'] = request.code_type
        if not DaraCore.is_null(request.code_value):
            query['CodeValue'] = request.code_value
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleCodeConfig',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleCodeConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_protection_module_code_config(
        self,
        request: main_models.DescribeProtectionModuleCodeConfigRequest,
    ) -> main_models.DescribeProtectionModuleCodeConfigResponse:
        runtime = RuntimeOptions()
        return self.describe_protection_module_code_config_with_options(request, runtime)

    async def describe_protection_module_code_config_async(
        self,
        request: main_models.DescribeProtectionModuleCodeConfigRequest,
    ) -> main_models.DescribeProtectionModuleCodeConfigResponse:
        runtime = RuntimeOptions()
        return await self.describe_protection_module_code_config_with_options_async(request, runtime)

    def describe_protection_module_mode_with_options(
        self,
        request: main_models.DescribeProtectionModuleModeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleModeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleMode',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleModeResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_protection_module_mode_with_options_async(
        self,
        request: main_models.DescribeProtectionModuleModeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleModeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleMode',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleModeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_protection_module_mode(
        self,
        request: main_models.DescribeProtectionModuleModeRequest,
    ) -> main_models.DescribeProtectionModuleModeResponse:
        runtime = RuntimeOptions()
        return self.describe_protection_module_mode_with_options(request, runtime)

    async def describe_protection_module_mode_async(
        self,
        request: main_models.DescribeProtectionModuleModeRequest,
    ) -> main_models.DescribeProtectionModuleModeResponse:
        runtime = RuntimeOptions()
        return await self.describe_protection_module_mode_with_options_async(request, runtime)

    def describe_protection_module_rules_with_options(
        self,
        request: main_models.DescribeProtectionModuleRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleRules',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_protection_module_rules_with_options_async(
        self,
        request: main_models.DescribeProtectionModuleRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleRules',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_protection_module_rules(
        self,
        request: main_models.DescribeProtectionModuleRulesRequest,
    ) -> main_models.DescribeProtectionModuleRulesResponse:
        runtime = RuntimeOptions()
        return self.describe_protection_module_rules_with_options(request, runtime)

    async def describe_protection_module_rules_async(
        self,
        request: main_models.DescribeProtectionModuleRulesRequest,
    ) -> main_models.DescribeProtectionModuleRulesResponse:
        runtime = RuntimeOptions()
        return await self.describe_protection_module_rules_with_options_async(request, runtime)

    def describe_protection_module_status_with_options(
        self,
        request: main_models.DescribeProtectionModuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_protection_module_status_with_options_async(
        self,
        request: main_models.DescribeProtectionModuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProtectionModuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProtectionModuleStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProtectionModuleStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_protection_module_status(
        self,
        request: main_models.DescribeProtectionModuleStatusRequest,
    ) -> main_models.DescribeProtectionModuleStatusResponse:
        runtime = RuntimeOptions()
        return self.describe_protection_module_status_with_options(request, runtime)

    async def describe_protection_module_status_async(
        self,
        request: main_models.DescribeProtectionModuleStatusRequest,
    ) -> main_models.DescribeProtectionModuleStatusResponse:
        runtime = RuntimeOptions()
        return await self.describe_protection_module_status_with_options_async(request, runtime)

    def describe_rule_groups_with_options(
        self,
        request: main_models.DescribeRuleGroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRuleGroupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.policy_id):
            query['PolicyId'] = request.policy_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.source_ip):
            query['SourceIp'] = request.source_ip
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.waf_lang):
            query['WafLang'] = request.waf_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRuleGroups',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRuleGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_rule_groups_with_options_async(
        self,
        request: main_models.DescribeRuleGroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRuleGroupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.policy_id):
            query['PolicyId'] = request.policy_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.source_ip):
            query['SourceIp'] = request.source_ip
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.waf_lang):
            query['WafLang'] = request.waf_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRuleGroups',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRuleGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_rule_groups(
        self,
        request: main_models.DescribeRuleGroupsRequest,
    ) -> main_models.DescribeRuleGroupsResponse:
        runtime = RuntimeOptions()
        return self.describe_rule_groups_with_options(request, runtime)

    async def describe_rule_groups_async(
        self,
        request: main_models.DescribeRuleGroupsRequest,
    ) -> main_models.DescribeRuleGroupsResponse:
        runtime = RuntimeOptions()
        return await self.describe_rule_groups_with_options_async(request, runtime)

    def describe_rules_with_options(
        self,
        request: main_models.DescribeRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.application_type):
            query['ApplicationType'] = request.application_type
        if not DaraCore.is_null(request.cve_id_key):
            query['CveIdKey'] = request.cve_id_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.protection_type):
            query['ProtectionType'] = request.protection_type
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.rule_group_id):
            query['RuleGroupId'] = request.rule_group_id
        if not DaraCore.is_null(request.rule_id_key):
            query['RuleIdKey'] = request.rule_id_key
        if not DaraCore.is_null(request.source_ip):
            query['SourceIp'] = request.source_ip
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRules',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_rules_with_options_async(
        self,
        request: main_models.DescribeRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.application_type):
            query['ApplicationType'] = request.application_type
        if not DaraCore.is_null(request.cve_id_key):
            query['CveIdKey'] = request.cve_id_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.protection_type):
            query['ProtectionType'] = request.protection_type
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.rule_group_id):
            query['RuleGroupId'] = request.rule_group_id
        if not DaraCore.is_null(request.rule_id_key):
            query['RuleIdKey'] = request.rule_id_key
        if not DaraCore.is_null(request.source_ip):
            query['SourceIp'] = request.source_ip
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRules',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_rules(
        self,
        request: main_models.DescribeRulesRequest,
    ) -> main_models.DescribeRulesResponse:
        runtime = RuntimeOptions()
        return self.describe_rules_with_options(request, runtime)

    async def describe_rules_async(
        self,
        request: main_models.DescribeRulesRequest,
    ) -> main_models.DescribeRulesResponse:
        runtime = RuntimeOptions()
        return await self.describe_rules_with_options_async(request, runtime)

    def describe_waf_source_ip_segment_with_options(
        self,
        request: main_models.DescribeWafSourceIpSegmentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWafSourceIpSegmentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWafSourceIpSegment',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWafSourceIpSegmentResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_waf_source_ip_segment_with_options_async(
        self,
        request: main_models.DescribeWafSourceIpSegmentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWafSourceIpSegmentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWafSourceIpSegment',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWafSourceIpSegmentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_waf_source_ip_segment(
        self,
        request: main_models.DescribeWafSourceIpSegmentRequest,
    ) -> main_models.DescribeWafSourceIpSegmentResponse:
        runtime = RuntimeOptions()
        return self.describe_waf_source_ip_segment_with_options(request, runtime)

    async def describe_waf_source_ip_segment_async(
        self,
        request: main_models.DescribeWafSourceIpSegmentRequest,
    ) -> main_models.DescribeWafSourceIpSegmentResponse:
        runtime = RuntimeOptions()
        return await self.describe_waf_source_ip_segment_with_options_async(request, runtime)

    def modify_domain_with_options(
        self,
        request: main_models.ModifyDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_header_mode):
            query['AccessHeaderMode'] = request.access_header_mode
        if not DaraCore.is_null(request.access_headers):
            query['AccessHeaders'] = request.access_headers
        if not DaraCore.is_null(request.access_type):
            query['AccessType'] = request.access_type
        if not DaraCore.is_null(request.cloud_native_instances):
            query['CloudNativeInstances'] = request.cloud_native_instances
        if not DaraCore.is_null(request.cluster_type):
            query['ClusterType'] = request.cluster_type
        if not DaraCore.is_null(request.connection_time):
            query['ConnectionTime'] = request.connection_time
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.http_2port):
            query['Http2Port'] = request.http_2port
        if not DaraCore.is_null(request.http_port):
            query['HttpPort'] = request.http_port
        if not DaraCore.is_null(request.http_to_user_ip):
            query['HttpToUserIp'] = request.http_to_user_ip
        if not DaraCore.is_null(request.https_port):
            query['HttpsPort'] = request.https_port
        if not DaraCore.is_null(request.https_redirect):
            query['HttpsRedirect'] = request.https_redirect
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.ip_follow_status):
            query['IpFollowStatus'] = request.ip_follow_status
        if not DaraCore.is_null(request.is_access_product):
            query['IsAccessProduct'] = request.is_access_product
        if not DaraCore.is_null(request.keepalive):
            query['Keepalive'] = request.keepalive
        if not DaraCore.is_null(request.keepalive_requests):
            query['KeepaliveRequests'] = request.keepalive_requests
        if not DaraCore.is_null(request.keepalive_timeout):
            query['KeepaliveTimeout'] = request.keepalive_timeout
        if not DaraCore.is_null(request.load_balancing):
            query['LoadBalancing'] = request.load_balancing
        if not DaraCore.is_null(request.log_headers):
            query['LogHeaders'] = request.log_headers
        if not DaraCore.is_null(request.read_time):
            query['ReadTime'] = request.read_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.retry):
            query['Retry'] = request.retry
        if not DaraCore.is_null(request.sni_host):
            query['SniHost'] = request.sni_host
        if not DaraCore.is_null(request.sni_status):
            query['SniStatus'] = request.sni_status
        if not DaraCore.is_null(request.source_ips):
            query['SourceIps'] = request.source_ips
        if not DaraCore.is_null(request.write_time):
            query['WriteTime'] = request.write_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_domain_with_options_async(
        self,
        request: main_models.ModifyDomainRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDomainResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_header_mode):
            query['AccessHeaderMode'] = request.access_header_mode
        if not DaraCore.is_null(request.access_headers):
            query['AccessHeaders'] = request.access_headers
        if not DaraCore.is_null(request.access_type):
            query['AccessType'] = request.access_type
        if not DaraCore.is_null(request.cloud_native_instances):
            query['CloudNativeInstances'] = request.cloud_native_instances
        if not DaraCore.is_null(request.cluster_type):
            query['ClusterType'] = request.cluster_type
        if not DaraCore.is_null(request.connection_time):
            query['ConnectionTime'] = request.connection_time
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.http_2port):
            query['Http2Port'] = request.http_2port
        if not DaraCore.is_null(request.http_port):
            query['HttpPort'] = request.http_port
        if not DaraCore.is_null(request.http_to_user_ip):
            query['HttpToUserIp'] = request.http_to_user_ip
        if not DaraCore.is_null(request.https_port):
            query['HttpsPort'] = request.https_port
        if not DaraCore.is_null(request.https_redirect):
            query['HttpsRedirect'] = request.https_redirect
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.ip_follow_status):
            query['IpFollowStatus'] = request.ip_follow_status
        if not DaraCore.is_null(request.is_access_product):
            query['IsAccessProduct'] = request.is_access_product
        if not DaraCore.is_null(request.keepalive):
            query['Keepalive'] = request.keepalive
        if not DaraCore.is_null(request.keepalive_requests):
            query['KeepaliveRequests'] = request.keepalive_requests
        if not DaraCore.is_null(request.keepalive_timeout):
            query['KeepaliveTimeout'] = request.keepalive_timeout
        if not DaraCore.is_null(request.load_balancing):
            query['LoadBalancing'] = request.load_balancing
        if not DaraCore.is_null(request.log_headers):
            query['LogHeaders'] = request.log_headers
        if not DaraCore.is_null(request.read_time):
            query['ReadTime'] = request.read_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.retry):
            query['Retry'] = request.retry
        if not DaraCore.is_null(request.sni_host):
            query['SniHost'] = request.sni_host
        if not DaraCore.is_null(request.sni_status):
            query['SniStatus'] = request.sni_status
        if not DaraCore.is_null(request.source_ips):
            query['SourceIps'] = request.source_ips
        if not DaraCore.is_null(request.write_time):
            query['WriteTime'] = request.write_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDomain',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_domain(
        self,
        request: main_models.ModifyDomainRequest,
    ) -> main_models.ModifyDomainResponse:
        runtime = RuntimeOptions()
        return self.modify_domain_with_options(request, runtime)

    async def modify_domain_async(
        self,
        request: main_models.ModifyDomainRequest,
    ) -> main_models.ModifyDomainResponse:
        runtime = RuntimeOptions()
        return await self.modify_domain_with_options_async(request, runtime)

    def modify_domain_ipv_6status_with_options(
        self,
        request: main_models.ModifyDomainIpv6StatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDomainIpv6StatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDomainIpv6Status',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDomainIpv6StatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_domain_ipv_6status_with_options_async(
        self,
        request: main_models.ModifyDomainIpv6StatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDomainIpv6StatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDomainIpv6Status',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDomainIpv6StatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_domain_ipv_6status(
        self,
        request: main_models.ModifyDomainIpv6StatusRequest,
    ) -> main_models.ModifyDomainIpv6StatusResponse:
        runtime = RuntimeOptions()
        return self.modify_domain_ipv_6status_with_options(request, runtime)

    async def modify_domain_ipv_6status_async(
        self,
        request: main_models.ModifyDomainIpv6StatusRequest,
    ) -> main_models.ModifyDomainIpv6StatusResponse:
        runtime = RuntimeOptions()
        return await self.modify_domain_ipv_6status_with_options_async(request, runtime)

    def modify_log_retrieval_status_with_options(
        self,
        request: main_models.ModifyLogRetrievalStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLogRetrievalStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLogRetrievalStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLogRetrievalStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_log_retrieval_status_with_options_async(
        self,
        request: main_models.ModifyLogRetrievalStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLogRetrievalStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLogRetrievalStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLogRetrievalStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_log_retrieval_status(
        self,
        request: main_models.ModifyLogRetrievalStatusRequest,
    ) -> main_models.ModifyLogRetrievalStatusResponse:
        runtime = RuntimeOptions()
        return self.modify_log_retrieval_status_with_options(request, runtime)

    async def modify_log_retrieval_status_async(
        self,
        request: main_models.ModifyLogRetrievalStatusRequest,
    ) -> main_models.ModifyLogRetrievalStatusResponse:
        runtime = RuntimeOptions()
        return await self.modify_log_retrieval_status_with_options_async(request, runtime)

    def modify_log_service_status_with_options(
        self,
        request: main_models.ModifyLogServiceStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLogServiceStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLogServiceStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLogServiceStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_log_service_status_with_options_async(
        self,
        request: main_models.ModifyLogServiceStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLogServiceStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLogServiceStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLogServiceStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_log_service_status(
        self,
        request: main_models.ModifyLogServiceStatusRequest,
    ) -> main_models.ModifyLogServiceStatusResponse:
        runtime = RuntimeOptions()
        return self.modify_log_service_status_with_options(request, runtime)

    async def modify_log_service_status_async(
        self,
        request: main_models.ModifyLogServiceStatusRequest,
    ) -> main_models.ModifyLogServiceStatusResponse:
        runtime = RuntimeOptions()
        return await self.modify_log_service_status_with_options_async(request, runtime)

    def modify_protection_module_mode_with_options(
        self,
        request: main_models.ModifyProtectionModuleModeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionModuleModeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionModuleMode',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionModuleModeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_protection_module_mode_with_options_async(
        self,
        request: main_models.ModifyProtectionModuleModeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionModuleModeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionModuleMode',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionModuleModeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_protection_module_mode(
        self,
        request: main_models.ModifyProtectionModuleModeRequest,
    ) -> main_models.ModifyProtectionModuleModeResponse:
        runtime = RuntimeOptions()
        return self.modify_protection_module_mode_with_options(request, runtime)

    async def modify_protection_module_mode_async(
        self,
        request: main_models.ModifyProtectionModuleModeRequest,
    ) -> main_models.ModifyProtectionModuleModeResponse:
        runtime = RuntimeOptions()
        return await self.modify_protection_module_mode_with_options_async(request, runtime)

    def modify_protection_module_rule_with_options(
        self,
        request: main_models.ModifyProtectionModuleRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionModuleRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lock_version):
            query['LockVersion'] = request.lock_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionModuleRule',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionModuleRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_protection_module_rule_with_options_async(
        self,
        request: main_models.ModifyProtectionModuleRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionModuleRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lock_version):
            query['LockVersion'] = request.lock_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionModuleRule',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionModuleRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_protection_module_rule(
        self,
        request: main_models.ModifyProtectionModuleRuleRequest,
    ) -> main_models.ModifyProtectionModuleRuleResponse:
        runtime = RuntimeOptions()
        return self.modify_protection_module_rule_with_options(request, runtime)

    async def modify_protection_module_rule_async(
        self,
        request: main_models.ModifyProtectionModuleRuleRequest,
    ) -> main_models.ModifyProtectionModuleRuleResponse:
        runtime = RuntimeOptions()
        return await self.modify_protection_module_rule_with_options_async(request, runtime)

    def modify_protection_module_status_with_options(
        self,
        request: main_models.ModifyProtectionModuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionModuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.module_status):
            query['ModuleStatus'] = request.module_status
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionModuleStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionModuleStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_protection_module_status_with_options_async(
        self,
        request: main_models.ModifyProtectionModuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionModuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.module_status):
            query['ModuleStatus'] = request.module_status
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionModuleStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionModuleStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_protection_module_status(
        self,
        request: main_models.ModifyProtectionModuleStatusRequest,
    ) -> main_models.ModifyProtectionModuleStatusResponse:
        runtime = RuntimeOptions()
        return self.modify_protection_module_status_with_options(request, runtime)

    async def modify_protection_module_status_async(
        self,
        request: main_models.ModifyProtectionModuleStatusRequest,
    ) -> main_models.ModifyProtectionModuleStatusResponse:
        runtime = RuntimeOptions()
        return await self.modify_protection_module_status_with_options_async(request, runtime)

    def modify_protection_rule_cache_status_with_options(
        self,
        request: main_models.ModifyProtectionRuleCacheStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionRuleCacheStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionRuleCacheStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionRuleCacheStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_protection_rule_cache_status_with_options_async(
        self,
        request: main_models.ModifyProtectionRuleCacheStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionRuleCacheStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionRuleCacheStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionRuleCacheStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_protection_rule_cache_status(
        self,
        request: main_models.ModifyProtectionRuleCacheStatusRequest,
    ) -> main_models.ModifyProtectionRuleCacheStatusResponse:
        runtime = RuntimeOptions()
        return self.modify_protection_rule_cache_status_with_options(request, runtime)

    async def modify_protection_rule_cache_status_async(
        self,
        request: main_models.ModifyProtectionRuleCacheStatusRequest,
    ) -> main_models.ModifyProtectionRuleCacheStatusResponse:
        runtime = RuntimeOptions()
        return await self.modify_protection_rule_cache_status_with_options_async(request, runtime)

    def modify_protection_rule_status_with_options(
        self,
        request: main_models.ModifyProtectionRuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionRuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lock_version):
            query['LockVersion'] = request.lock_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        if not DaraCore.is_null(request.rule_status):
            query['RuleStatus'] = request.rule_status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionRuleStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionRuleStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_protection_rule_status_with_options_async(
        self,
        request: main_models.ModifyProtectionRuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProtectionRuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.defense_type):
            query['DefenseType'] = request.defense_type
        if not DaraCore.is_null(request.domain):
            query['Domain'] = request.domain
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.lock_version):
            query['LockVersion'] = request.lock_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        if not DaraCore.is_null(request.rule_status):
            query['RuleStatus'] = request.rule_status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProtectionRuleStatus',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProtectionRuleStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_protection_rule_status(
        self,
        request: main_models.ModifyProtectionRuleStatusRequest,
    ) -> main_models.ModifyProtectionRuleStatusResponse:
        runtime = RuntimeOptions()
        return self.modify_protection_rule_status_with_options(request, runtime)

    async def modify_protection_rule_status_async(
        self,
        request: main_models.ModifyProtectionRuleStatusRequest,
    ) -> main_models.ModifyProtectionRuleStatusResponse:
        runtime = RuntimeOptions()
        return await self.modify_protection_rule_status_with_options_async(request, runtime)

    def move_resource_group_with_options(
        self,
        request: main_models.MoveResourceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MoveResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MoveResourceGroup',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MoveResourceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def move_resource_group_with_options_async(
        self,
        request: main_models.MoveResourceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MoveResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MoveResourceGroup',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MoveResourceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def move_resource_group(
        self,
        request: main_models.MoveResourceGroupRequest,
    ) -> main_models.MoveResourceGroupResponse:
        runtime = RuntimeOptions()
        return self.move_resource_group_with_options(request, runtime)

    async def move_resource_group_async(
        self,
        request: main_models.MoveResourceGroupRequest,
    ) -> main_models.MoveResourceGroupResponse:
        runtime = RuntimeOptions()
        return await self.move_resource_group_with_options_async(request, runtime)

    def set_domain_rule_group_with_options(
        self,
        request: main_models.SetDomainRuleGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetDomainRuleGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domains):
            query['Domains'] = request.domains
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_group_id):
            query['RuleGroupId'] = request.rule_group_id
        if not DaraCore.is_null(request.waf_ai_status):
            query['WafAiStatus'] = request.waf_ai_status
        if not DaraCore.is_null(request.waf_version):
            query['WafVersion'] = request.waf_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetDomainRuleGroup',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetDomainRuleGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_domain_rule_group_with_options_async(
        self,
        request: main_models.SetDomainRuleGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetDomainRuleGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domains):
            query['Domains'] = request.domains
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.rule_group_id):
            query['RuleGroupId'] = request.rule_group_id
        if not DaraCore.is_null(request.waf_ai_status):
            query['WafAiStatus'] = request.waf_ai_status
        if not DaraCore.is_null(request.waf_version):
            query['WafVersion'] = request.waf_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetDomainRuleGroup',
            version = '2019-09-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetDomainRuleGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_domain_rule_group(
        self,
        request: main_models.SetDomainRuleGroupRequest,
    ) -> main_models.SetDomainRuleGroupResponse:
        runtime = RuntimeOptions()
        return self.set_domain_rule_group_with_options(request, runtime)

    async def set_domain_rule_group_async(
        self,
        request: main_models.SetDomainRuleGroupRequest,
    ) -> main_models.SetDomainRuleGroupResponse:
        runtime = RuntimeOptions()
        return await self.set_domain_rule_group_with_options_async(request, runtime)
