# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_foasconsole20211028 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.core import DaraCore
from darabonba.runtime import RuntimeOptions

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'foasconsole'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'central'
        self._endpoint_map = {
            'cn-wulanchabu': 'foasconsole.cn-wulanchabu.aliyuncs.com',
            'cn-beijing': 'foasconsole.cn-beijing.aliyuncs.com',
            'cn-qingdao': 'foasconsole.cn-qingdao.aliyuncs.com',
            'cn-shanghai': 'foasconsole.cn-shanghai.aliyuncs.com',
            'cn-hongkong': 'foasconsole.cn-hongkong.aliyuncs.com',
            'cn-zhangjiakou': 'foasconsole.cn-zhangjiakou.aliyuncs.com',
            'cn-shenzhen': 'foasconsole.cn-shenzhen.aliyuncs.com',
            'ap-northeast-1': 'foasconsole.ap-northeast-1.aliyuncs.com',
            'ap-southeast-1': 'foasconsole.ap-southeast-1.aliyuncs.com',
            'ap-southeast-3': 'foasconsole.ap-southeast-3.aliyuncs.com',
            'ap-southeast-5': 'foasconsole.ap-southeast-5.aliyuncs.com',
            'cn-hangzhou': 'foasconsole.cn-hangzhou.aliyuncs.com',
            'us-east-1': 'foasconsole.us-east-1.aliyuncs.com',
            'eu-west-1': 'foasconsole.eu-west-1.aliyuncs.com',
            'us-west-1': 'foasconsole.us-west-1.aliyuncs.com',
            'eu-central-1': 'foasconsole.eu-central-1.aliyuncs.com',
            'cn-shenzhen-finance-1': 'foasconsole.cn-shenzhen-finance-1.aliyuncs.com',
            'cn-shanghai-finance-1': 'foasconsole.cn-shanghai-finance-1.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('foasconsole', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def buy_lx_commodity_with_options(
        self,
        request: main_models.BuyLxCommodityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BuyLxCommodityResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.buy_lx_commodity_request):
            body_flat['BuyLxCommodityRequest'] = request.buy_lx_commodity_request
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BuyLxCommodity',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BuyLxCommodityResponse(),
            self.call_api(params, req, runtime)
        )

    async def buy_lx_commodity_with_options_async(
        self,
        request: main_models.BuyLxCommodityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BuyLxCommodityResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.buy_lx_commodity_request):
            body_flat['BuyLxCommodityRequest'] = request.buy_lx_commodity_request
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BuyLxCommodity',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BuyLxCommodityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def buy_lx_commodity(
        self,
        request: main_models.BuyLxCommodityRequest,
    ) -> main_models.BuyLxCommodityResponse:
        runtime = RuntimeOptions()
        return self.buy_lx_commodity_with_options(request, runtime)

    async def buy_lx_commodity_async(
        self,
        request: main_models.BuyLxCommodityRequest,
    ) -> main_models.BuyLxCommodityResponse:
        runtime = RuntimeOptions()
        return await self.buy_lx_commodity_with_options_async(request, runtime)

    def cancel_clone_namespace_with_options(
        self,
        request: main_models.CancelCloneNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelCloneNamespaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            query['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelCloneNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelCloneNamespaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_clone_namespace_with_options_async(
        self,
        request: main_models.CancelCloneNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelCloneNamespaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            query['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelCloneNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelCloneNamespaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_clone_namespace(
        self,
        request: main_models.CancelCloneNamespaceRequest,
    ) -> main_models.CancelCloneNamespaceResponse:
        runtime = RuntimeOptions()
        return self.cancel_clone_namespace_with_options(request, runtime)

    async def cancel_clone_namespace_async(
        self,
        request: main_models.CancelCloneNamespaceRequest,
    ) -> main_models.CancelCloneNamespaceResponse:
        runtime = RuntimeOptions()
        return await self.cancel_clone_namespace_with_options_async(request, runtime)

    def change_resource_group_with_options(
        self,
        request: main_models.ChangeResourceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChangeResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeResourceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def change_resource_group_with_options_async(
        self,
        request: main_models.ChangeResourceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChangeResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeResourceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def change_resource_group(
        self,
        request: main_models.ChangeResourceGroupRequest,
    ) -> main_models.ChangeResourceGroupResponse:
        runtime = RuntimeOptions()
        return self.change_resource_group_with_options(request, runtime)

    async def change_resource_group_async(
        self,
        request: main_models.ChangeResourceGroupRequest,
    ) -> main_models.ChangeResourceGroupResponse:
        runtime = RuntimeOptions()
        return await self.change_resource_group_with_options_async(request, runtime)

    def clone_namespace_with_options(
        self,
        tmp_req: main_models.CloneNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CloneNamespaceResponse:
        tmp_req.validate()
        request = main_models.CloneNamespaceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.deployment_ids):
            request.deployment_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.deployment_ids, 'DeploymentIds', 'json')
        if not DaraCore.is_null(tmp_req.selected_clone_types):
            request.selected_clone_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.selected_clone_types, 'SelectedCloneTypes', 'json')
        query = {}
        if not DaraCore.is_null(request.clone_deployment_with_state):
            query['CloneDeploymentWithState'] = request.clone_deployment_with_state
        if not DaraCore.is_null(request.clone_type):
            query['CloneType'] = request.clone_type
        if not DaraCore.is_null(request.clone_version):
            query['CloneVersion'] = request.clone_version
        if not DaraCore.is_null(request.deployment_clone_type):
            query['DeploymentCloneType'] = request.deployment_clone_type
        if not DaraCore.is_null(request.deployment_ids_shrink):
            query['DeploymentIds'] = request.deployment_ids_shrink
        if not DaraCore.is_null(request.error_handling_mode):
            query['ErrorHandlingMode'] = request.error_handling_mode
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.running_stream_deployment_clone_mode):
            query['RunningStreamDeploymentCloneMode'] = request.running_stream_deployment_clone_mode
        if not DaraCore.is_null(request.selected_clone_types_shrink):
            query['SelectedCloneTypes'] = request.selected_clone_types_shrink
        if not DaraCore.is_null(request.source_instance_id):
            query['SourceInstanceId'] = request.source_instance_id
        if not DaraCore.is_null(request.source_namespace):
            query['SourceNamespace'] = request.source_namespace
        if not DaraCore.is_null(request.target_instance_id):
            query['TargetInstanceId'] = request.target_instance_id
        if not DaraCore.is_null(request.target_namespace):
            query['TargetNamespace'] = request.target_namespace
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CloneNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloneNamespaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def clone_namespace_with_options_async(
        self,
        tmp_req: main_models.CloneNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CloneNamespaceResponse:
        tmp_req.validate()
        request = main_models.CloneNamespaceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.deployment_ids):
            request.deployment_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.deployment_ids, 'DeploymentIds', 'json')
        if not DaraCore.is_null(tmp_req.selected_clone_types):
            request.selected_clone_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.selected_clone_types, 'SelectedCloneTypes', 'json')
        query = {}
        if not DaraCore.is_null(request.clone_deployment_with_state):
            query['CloneDeploymentWithState'] = request.clone_deployment_with_state
        if not DaraCore.is_null(request.clone_type):
            query['CloneType'] = request.clone_type
        if not DaraCore.is_null(request.clone_version):
            query['CloneVersion'] = request.clone_version
        if not DaraCore.is_null(request.deployment_clone_type):
            query['DeploymentCloneType'] = request.deployment_clone_type
        if not DaraCore.is_null(request.deployment_ids_shrink):
            query['DeploymentIds'] = request.deployment_ids_shrink
        if not DaraCore.is_null(request.error_handling_mode):
            query['ErrorHandlingMode'] = request.error_handling_mode
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.running_stream_deployment_clone_mode):
            query['RunningStreamDeploymentCloneMode'] = request.running_stream_deployment_clone_mode
        if not DaraCore.is_null(request.selected_clone_types_shrink):
            query['SelectedCloneTypes'] = request.selected_clone_types_shrink
        if not DaraCore.is_null(request.source_instance_id):
            query['SourceInstanceId'] = request.source_instance_id
        if not DaraCore.is_null(request.source_namespace):
            query['SourceNamespace'] = request.source_namespace
        if not DaraCore.is_null(request.target_instance_id):
            query['TargetInstanceId'] = request.target_instance_id
        if not DaraCore.is_null(request.target_namespace):
            query['TargetNamespace'] = request.target_namespace
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CloneNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloneNamespaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def clone_namespace(
        self,
        request: main_models.CloneNamespaceRequest,
    ) -> main_models.CloneNamespaceResponse:
        runtime = RuntimeOptions()
        return self.clone_namespace_with_options(request, runtime)

    async def clone_namespace_async(
        self,
        request: main_models.CloneNamespaceRequest,
    ) -> main_models.CloneNamespaceResponse:
        runtime = RuntimeOptions()
        return await self.clone_namespace_with_options_async(request, runtime)

    def close_flink_ai_service_with_options(
        self,
        request: main_models.CloseFlinkAiServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CloseFlinkAiServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CloseFlinkAiService',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloseFlinkAiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def close_flink_ai_service_with_options_async(
        self,
        request: main_models.CloseFlinkAiServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CloseFlinkAiServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CloseFlinkAiService',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloseFlinkAiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def close_flink_ai_service(
        self,
        request: main_models.CloseFlinkAiServiceRequest,
    ) -> main_models.CloseFlinkAiServiceResponse:
        runtime = RuntimeOptions()
        return self.close_flink_ai_service_with_options(request, runtime)

    async def close_flink_ai_service_async(
        self,
        request: main_models.CloseFlinkAiServiceRequest,
    ) -> main_models.CloseFlinkAiServiceResponse:
        runtime = RuntimeOptions()
        return await self.close_flink_ai_service_with_options_async(request, runtime)

    def convert_hybrid_instance_with_options(
        self,
        tmp_req: main_models.ConvertHybridInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConvertHybridInstanceResponse:
        tmp_req.validate()
        request = main_models.ConvertHybridInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            query['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ConvertHybridInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConvertHybridInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def convert_hybrid_instance_with_options_async(
        self,
        tmp_req: main_models.ConvertHybridInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConvertHybridInstanceResponse:
        tmp_req.validate()
        request = main_models.ConvertHybridInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            query['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ConvertHybridInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConvertHybridInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def convert_hybrid_instance(
        self,
        request: main_models.ConvertHybridInstanceRequest,
    ) -> main_models.ConvertHybridInstanceResponse:
        runtime = RuntimeOptions()
        return self.convert_hybrid_instance_with_options(request, runtime)

    async def convert_hybrid_instance_async(
        self,
        request: main_models.ConvertHybridInstanceRequest,
    ) -> main_models.ConvertHybridInstanceResponse:
        runtime = RuntimeOptions()
        return await self.convert_hybrid_instance_with_options_async(request, runtime)

    def convert_instance_with_options(
        self,
        tmp_req: main_models.ConvertInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConvertInstanceResponse:
        tmp_req.validate()
        request = main_models.ConvertInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.namespace_resource_specs):
            request.namespace_resource_specs_shrink = Utils.array_to_string_with_specified_style(tmp_req.namespace_resource_specs, 'NamespaceResourceSpecs', 'json')
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.is_auto_renew):
            body['IsAutoRenew'] = request.is_auto_renew
        if not DaraCore.is_null(request.namespace_resource_specs_shrink):
            body['NamespaceResourceSpecs'] = request.namespace_resource_specs_shrink
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConvertInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConvertInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def convert_instance_with_options_async(
        self,
        tmp_req: main_models.ConvertInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConvertInstanceResponse:
        tmp_req.validate()
        request = main_models.ConvertInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.namespace_resource_specs):
            request.namespace_resource_specs_shrink = Utils.array_to_string_with_specified_style(tmp_req.namespace_resource_specs, 'NamespaceResourceSpecs', 'json')
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.is_auto_renew):
            body['IsAutoRenew'] = request.is_auto_renew
        if not DaraCore.is_null(request.namespace_resource_specs_shrink):
            body['NamespaceResourceSpecs'] = request.namespace_resource_specs_shrink
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConvertInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConvertInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def convert_instance(
        self,
        request: main_models.ConvertInstanceRequest,
    ) -> main_models.ConvertInstanceResponse:
        runtime = RuntimeOptions()
        return self.convert_instance_with_options(request, runtime)

    async def convert_instance_async(
        self,
        request: main_models.ConvertInstanceRequest,
    ) -> main_models.ConvertInstanceResponse:
        runtime = RuntimeOptions()
        return await self.convert_instance_with_options_async(request, runtime)

    def convert_prepay_instance_with_options(
        self,
        request: main_models.ConvertPrepayInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConvertPrepayInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConvertPrepayInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConvertPrepayInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def convert_prepay_instance_with_options_async(
        self,
        request: main_models.ConvertPrepayInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConvertPrepayInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConvertPrepayInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConvertPrepayInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def convert_prepay_instance(
        self,
        request: main_models.ConvertPrepayInstanceRequest,
    ) -> main_models.ConvertPrepayInstanceResponse:
        runtime = RuntimeOptions()
        return self.convert_prepay_instance_with_options(request, runtime)

    async def convert_prepay_instance_async(
        self,
        request: main_models.ConvertPrepayInstanceRequest,
    ) -> main_models.ConvertPrepayInstanceResponse:
        runtime = RuntimeOptions()
        return await self.convert_prepay_instance_with_options_async(request, runtime)

    def create_fluss_instance_with_options(
        self,
        tmp_req: main_models.CreateFlussInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateFlussInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateFlussInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.fluss_resource_spec):
            request.fluss_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.fluss_resource_spec, 'FlussResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.fluss_resource_spec_shrink):
            body['FlussResourceSpec'] = request.fluss_resource_spec_shrink
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateFlussInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateFlussInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_fluss_instance_with_options_async(
        self,
        tmp_req: main_models.CreateFlussInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateFlussInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateFlussInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.fluss_resource_spec):
            request.fluss_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.fluss_resource_spec, 'FlussResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.fluss_resource_spec_shrink):
            body['FlussResourceSpec'] = request.fluss_resource_spec_shrink
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateFlussInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateFlussInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_fluss_instance(
        self,
        request: main_models.CreateFlussInstanceRequest,
    ) -> main_models.CreateFlussInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_fluss_instance_with_options(request, runtime)

    async def create_fluss_instance_async(
        self,
        request: main_models.CreateFlussInstanceRequest,
    ) -> main_models.CreateFlussInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_fluss_instance_with_options_async(request, runtime)

    def create_instance_with_options(
        self,
        tmp_req: main_models.CreateInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.default_ha_namespace_resource_spec):
            request.default_ha_namespace_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.default_ha_namespace_resource_spec, 'DefaultHaNamespaceResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.default_namespace_resource_spec):
            request.default_namespace_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.default_namespace_resource_spec, 'DefaultNamespaceResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.storage):
            request.storage_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage, 'Storage', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'Tag', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.architecture_type):
            body['ArchitectureType'] = request.architecture_type
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.default_ha_namespace_resource_spec_shrink):
            body['DefaultHaNamespaceResourceSpec'] = request.default_ha_namespace_resource_spec_shrink
        if not DaraCore.is_null(request.default_namespace_resource_spec_shrink):
            body['DefaultNamespaceResourceSpec'] = request.default_namespace_resource_spec_shrink
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.extra):
            body['Extra'] = request.extra
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.monitor_type):
            body['MonitorType'] = request.monitor_type
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_group_id):
            body['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.storage_shrink):
            body['Storage'] = request.storage_shrink
        if not DaraCore.is_null(request.tag_shrink):
            body['Tag'] = request.tag_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_instance_with_options_async(
        self,
        tmp_req: main_models.CreateInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.default_ha_namespace_resource_spec):
            request.default_ha_namespace_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.default_ha_namespace_resource_spec, 'DefaultHaNamespaceResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.default_namespace_resource_spec):
            request.default_namespace_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.default_namespace_resource_spec, 'DefaultNamespaceResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.storage):
            request.storage_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage, 'Storage', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'Tag', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.architecture_type):
            body['ArchitectureType'] = request.architecture_type
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.default_ha_namespace_resource_spec_shrink):
            body['DefaultHaNamespaceResourceSpec'] = request.default_ha_namespace_resource_spec_shrink
        if not DaraCore.is_null(request.default_namespace_resource_spec_shrink):
            body['DefaultNamespaceResourceSpec'] = request.default_namespace_resource_spec_shrink
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.extra):
            body['Extra'] = request.extra
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.monitor_type):
            body['MonitorType'] = request.monitor_type
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_group_id):
            body['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.storage_shrink):
            body['Storage'] = request.storage_shrink
        if not DaraCore.is_null(request.tag_shrink):
            body['Tag'] = request.tag_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_instance(
        self,
        request: main_models.CreateInstanceRequest,
    ) -> main_models.CreateInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_instance_with_options(request, runtime)

    async def create_instance_async(
        self,
        request: main_models.CreateInstanceRequest,
    ) -> main_models.CreateInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_instance_with_options_async(request, runtime)

    def create_namespace_with_options(
        self,
        tmp_req: main_models.CreateNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateNamespaceResponse:
        tmp_req.validate()
        request = main_models.CreateNamespaceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNamespaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_namespace_with_options_async(
        self,
        tmp_req: main_models.CreateNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateNamespaceResponse:
        tmp_req.validate()
        request = main_models.CreateNamespaceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNamespaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_namespace(
        self,
        request: main_models.CreateNamespaceRequest,
    ) -> main_models.CreateNamespaceResponse:
        runtime = RuntimeOptions()
        return self.create_namespace_with_options(request, runtime)

    async def create_namespace_async(
        self,
        request: main_models.CreateNamespaceRequest,
    ) -> main_models.CreateNamespaceResponse:
        runtime = RuntimeOptions()
        return await self.create_namespace_with_options_async(request, runtime)

    def delete_instance_with_options(
        self,
        request: main_models.DeleteInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInstance',
            version = '2021-10-28',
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
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInstance',
            version = '2021-10-28',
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

    def delete_namespace_with_options(
        self,
        request: main_models.DeleteNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNamespaceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNamespaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_namespace_with_options_async(
        self,
        request: main_models.DeleteNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNamespaceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNamespaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_namespace(
        self,
        request: main_models.DeleteNamespaceRequest,
    ) -> main_models.DeleteNamespaceResponse:
        runtime = RuntimeOptions()
        return self.delete_namespace_with_options(request, runtime)

    async def delete_namespace_async(
        self,
        request: main_models.DeleteNamespaceRequest,
    ) -> main_models.DeleteNamespaceResponse:
        runtime = RuntimeOptions()
        return await self.delete_namespace_with_options_async(request, runtime)

    def describe_clone_namespace_with_options(
        self,
        request: main_models.DescribeCloneNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCloneNamespaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_index):
            query['PageIndex'] = request.page_index
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCloneNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCloneNamespaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_clone_namespace_with_options_async(
        self,
        request: main_models.DescribeCloneNamespaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCloneNamespaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_index):
            query['PageIndex'] = request.page_index
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCloneNamespace',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCloneNamespaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_clone_namespace(
        self,
        request: main_models.DescribeCloneNamespaceRequest,
    ) -> main_models.DescribeCloneNamespaceResponse:
        runtime = RuntimeOptions()
        return self.describe_clone_namespace_with_options(request, runtime)

    async def describe_clone_namespace_async(
        self,
        request: main_models.DescribeCloneNamespaceRequest,
    ) -> main_models.DescribeCloneNamespaceResponse:
        runtime = RuntimeOptions()
        return await self.describe_clone_namespace_with_options_async(request, runtime)

    def describe_fluss_instances_with_options(
        self,
        request: main_models.DescribeFlussInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeFlussInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_index):
            query['PageIndex'] = request.page_index
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeFlussInstances',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeFlussInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_fluss_instances_with_options_async(
        self,
        request: main_models.DescribeFlussInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeFlussInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_index):
            query['PageIndex'] = request.page_index
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeFlussInstances',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeFlussInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_fluss_instances(
        self,
        request: main_models.DescribeFlussInstancesRequest,
    ) -> main_models.DescribeFlussInstancesResponse:
        runtime = RuntimeOptions()
        return self.describe_fluss_instances_with_options(request, runtime)

    async def describe_fluss_instances_async(
        self,
        request: main_models.DescribeFlussInstancesRequest,
    ) -> main_models.DescribeFlussInstancesResponse:
        runtime = RuntimeOptions()
        return await self.describe_fluss_instances_with_options_async(request, runtime)

    def describe_instances_with_options(
        self,
        tmp_req: main_models.DescribeInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstancesResponse:
        tmp_req.validate()
        request = main_models.DescribeInstancesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstances',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instances_with_options_async(
        self,
        tmp_req: main_models.DescribeInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstancesResponse:
        tmp_req.validate()
        request = main_models.DescribeInstancesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstances',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instances(
        self,
        request: main_models.DescribeInstancesRequest,
    ) -> main_models.DescribeInstancesResponse:
        runtime = RuntimeOptions()
        return self.describe_instances_with_options(request, runtime)

    async def describe_instances_async(
        self,
        request: main_models.DescribeInstancesRequest,
    ) -> main_models.DescribeInstancesResponse:
        runtime = RuntimeOptions()
        return await self.describe_instances_with_options_async(request, runtime)

    def describe_namespaces_with_options(
        self,
        tmp_req: main_models.DescribeNamespacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeNamespacesResponse:
        tmp_req.validate()
        request = main_models.DescribeNamespacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeNamespaces',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeNamespacesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_namespaces_with_options_async(
        self,
        tmp_req: main_models.DescribeNamespacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeNamespacesResponse:
        tmp_req.validate()
        request = main_models.DescribeNamespacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeNamespaces',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeNamespacesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_namespaces(
        self,
        request: main_models.DescribeNamespacesRequest,
    ) -> main_models.DescribeNamespacesResponse:
        runtime = RuntimeOptions()
        return self.describe_namespaces_with_options(request, runtime)

    async def describe_namespaces_async(
        self,
        request: main_models.DescribeNamespacesRequest,
    ) -> main_models.DescribeNamespacesResponse:
        runtime = RuntimeOptions()
        return await self.describe_namespaces_with_options_async(request, runtime)

    def describe_supported_regions_with_options(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSupportedRegionsResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'DescribeSupportedRegions',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSupportedRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_supported_regions_with_options_async(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSupportedRegionsResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'DescribeSupportedRegions',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSupportedRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_supported_regions(self) -> main_models.DescribeSupportedRegionsResponse:
        runtime = RuntimeOptions()
        return self.describe_supported_regions_with_options(runtime)

    async def describe_supported_regions_async(self) -> main_models.DescribeSupportedRegionsResponse:
        runtime = RuntimeOptions()
        return await self.describe_supported_regions_with_options_async(runtime)

    def describe_supported_zones_with_options(
        self,
        request: main_models.DescribeSupportedZonesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSupportedZonesResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSupportedZones',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSupportedZonesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_supported_zones_with_options_async(
        self,
        request: main_models.DescribeSupportedZonesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSupportedZonesResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSupportedZones',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSupportedZonesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_supported_zones(
        self,
        request: main_models.DescribeSupportedZonesRequest,
    ) -> main_models.DescribeSupportedZonesResponse:
        runtime = RuntimeOptions()
        return self.describe_supported_zones_with_options(request, runtime)

    async def describe_supported_zones_async(
        self,
        request: main_models.DescribeSupportedZonesRequest,
    ) -> main_models.DescribeSupportedZonesResponse:
        runtime = RuntimeOptions()
        return await self.describe_supported_zones_with_options_async(request, runtime)

    def get_flink_ai_service_with_options(
        self,
        request: main_models.GetFlinkAiServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFlinkAiServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFlinkAiService',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFlinkAiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_flink_ai_service_with_options_async(
        self,
        request: main_models.GetFlinkAiServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFlinkAiServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFlinkAiService',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFlinkAiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_flink_ai_service(
        self,
        request: main_models.GetFlinkAiServiceRequest,
    ) -> main_models.GetFlinkAiServiceResponse:
        runtime = RuntimeOptions()
        return self.get_flink_ai_service_with_options(request, runtime)

    async def get_flink_ai_service_async(
        self,
        request: main_models.GetFlinkAiServiceRequest,
    ) -> main_models.GetFlinkAiServiceResponse:
        runtime = RuntimeOptions()
        return await self.get_flink_ai_service_with_options_async(request, runtime)

    def get_flink_ai_service_free_quota_with_options(
        self,
        request: main_models.GetFlinkAiServiceFreeQuotaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFlinkAiServiceFreeQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetFlinkAiServiceFreeQuota',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFlinkAiServiceFreeQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_flink_ai_service_free_quota_with_options_async(
        self,
        request: main_models.GetFlinkAiServiceFreeQuotaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFlinkAiServiceFreeQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetFlinkAiServiceFreeQuota',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFlinkAiServiceFreeQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_flink_ai_service_free_quota(
        self,
        request: main_models.GetFlinkAiServiceFreeQuotaRequest,
    ) -> main_models.GetFlinkAiServiceFreeQuotaResponse:
        runtime = RuntimeOptions()
        return self.get_flink_ai_service_free_quota_with_options(request, runtime)

    async def get_flink_ai_service_free_quota_async(
        self,
        request: main_models.GetFlinkAiServiceFreeQuotaRequest,
    ) -> main_models.GetFlinkAiServiceFreeQuotaResponse:
        runtime = RuntimeOptions()
        return await self.get_flink_ai_service_free_quota_with_options_async(request, runtime)

    def list_tag_resources_with_options(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2021-10-28',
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
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2021-10-28',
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

    def modify_ai_service_protection_with_options(
        self,
        request: main_models.ModifyAiServiceProtectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAiServiceProtectionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.deletion_protection):
            body['DeletionProtection'] = request.deletion_protection
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAiServiceProtection',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAiServiceProtectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_ai_service_protection_with_options_async(
        self,
        request: main_models.ModifyAiServiceProtectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAiServiceProtectionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.deletion_protection):
            body['DeletionProtection'] = request.deletion_protection
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAiServiceProtection',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAiServiceProtectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_ai_service_protection(
        self,
        request: main_models.ModifyAiServiceProtectionRequest,
    ) -> main_models.ModifyAiServiceProtectionResponse:
        runtime = RuntimeOptions()
        return self.modify_ai_service_protection_with_options(request, runtime)

    async def modify_ai_service_protection_async(
        self,
        request: main_models.ModifyAiServiceProtectionRequest,
    ) -> main_models.ModifyAiServiceProtectionResponse:
        runtime = RuntimeOptions()
        return await self.modify_ai_service_protection_with_options_async(request, runtime)

    def modify_dns_with_options(
        self,
        tmp_req: main_models.ModifyDnsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDnsResponse:
        tmp_req.validate()
        request = main_models.ModifyDnsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.host_aliases):
            request.host_aliases_shrink = Utils.array_to_string_with_specified_style(tmp_req.host_aliases, 'HostAliases', 'json')
        body = {}
        if not DaraCore.is_null(request.cluster_id):
            body['ClusterId'] = request.cluster_id
        if not DaraCore.is_null(request.host_aliases_shrink):
            body['HostAliases'] = request.host_aliases_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDns',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDnsResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_dns_with_options_async(
        self,
        tmp_req: main_models.ModifyDnsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDnsResponse:
        tmp_req.validate()
        request = main_models.ModifyDnsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.host_aliases):
            request.host_aliases_shrink = Utils.array_to_string_with_specified_style(tmp_req.host_aliases, 'HostAliases', 'json')
        body = {}
        if not DaraCore.is_null(request.cluster_id):
            body['ClusterId'] = request.cluster_id
        if not DaraCore.is_null(request.host_aliases_shrink):
            body['HostAliases'] = request.host_aliases_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDns',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDnsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_dns(
        self,
        request: main_models.ModifyDnsRequest,
    ) -> main_models.ModifyDnsResponse:
        runtime = RuntimeOptions()
        return self.modify_dns_with_options(request, runtime)

    async def modify_dns_async(
        self,
        request: main_models.ModifyDnsRequest,
    ) -> main_models.ModifyDnsResponse:
        runtime = RuntimeOptions()
        return await self.modify_dns_with_options_async(request, runtime)

    def modify_elastic_resource_spec_with_options(
        self,
        tmp_req: main_models.ModifyElasticResourceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyElasticResourceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyElasticResourceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyElasticResourceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyElasticResourceSpecResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_elastic_resource_spec_with_options_async(
        self,
        tmp_req: main_models.ModifyElasticResourceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyElasticResourceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyElasticResourceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyElasticResourceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyElasticResourceSpecResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_elastic_resource_spec(
        self,
        request: main_models.ModifyElasticResourceSpecRequest,
    ) -> main_models.ModifyElasticResourceSpecResponse:
        runtime = RuntimeOptions()
        return self.modify_elastic_resource_spec_with_options(request, runtime)

    async def modify_elastic_resource_spec_async(
        self,
        request: main_models.ModifyElasticResourceSpecRequest,
    ) -> main_models.ModifyElasticResourceSpecResponse:
        runtime = RuntimeOptions()
        return await self.modify_elastic_resource_spec_with_options_async(request, runtime)

    def modify_fluss_instance_spec_with_options(
        self,
        tmp_req: main_models.ModifyFlussInstanceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyFlussInstanceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyFlussInstanceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.fluss_resource_spec):
            request.fluss_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.fluss_resource_spec, 'FlussResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.fluss_resource_spec_shrink):
            body['FlussResourceSpec'] = request.fluss_resource_spec_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyFlussInstanceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyFlussInstanceSpecResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_fluss_instance_spec_with_options_async(
        self,
        tmp_req: main_models.ModifyFlussInstanceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyFlussInstanceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyFlussInstanceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.fluss_resource_spec):
            request.fluss_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.fluss_resource_spec, 'FlussResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.fluss_resource_spec_shrink):
            body['FlussResourceSpec'] = request.fluss_resource_spec_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyFlussInstanceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyFlussInstanceSpecResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_fluss_instance_spec(
        self,
        request: main_models.ModifyFlussInstanceSpecRequest,
    ) -> main_models.ModifyFlussInstanceSpecResponse:
        runtime = RuntimeOptions()
        return self.modify_fluss_instance_spec_with_options(request, runtime)

    async def modify_fluss_instance_spec_async(
        self,
        request: main_models.ModifyFlussInstanceSpecRequest,
    ) -> main_models.ModifyFlussInstanceSpecResponse:
        runtime = RuntimeOptions()
        return await self.modify_fluss_instance_spec_with_options_async(request, runtime)

    def modify_instance_metadata_with_options(
        self,
        request: main_models.ModifyInstanceMetadataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceMetadataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceMetadata',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceMetadataResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_metadata_with_options_async(
        self,
        request: main_models.ModifyInstanceMetadataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceMetadataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceMetadata',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceMetadataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_metadata(
        self,
        request: main_models.ModifyInstanceMetadataRequest,
    ) -> main_models.ModifyInstanceMetadataResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_metadata_with_options(request, runtime)

    async def modify_instance_metadata_async(
        self,
        request: main_models.ModifyInstanceMetadataRequest,
    ) -> main_models.ModifyInstanceMetadataResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_metadata_with_options_async(request, runtime)

    def modify_instance_monitor_type_with_options(
        self,
        request: main_models.ModifyInstanceMonitorTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceMonitorTypeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.monitor_type):
            body['MonitorType'] = request.monitor_type
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.uid):
            body['Uid'] = request.uid
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceMonitorType',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceMonitorTypeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_monitor_type_with_options_async(
        self,
        request: main_models.ModifyInstanceMonitorTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceMonitorTypeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.monitor_type):
            body['MonitorType'] = request.monitor_type
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.uid):
            body['Uid'] = request.uid
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceMonitorType',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceMonitorTypeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_monitor_type(
        self,
        request: main_models.ModifyInstanceMonitorTypeRequest,
    ) -> main_models.ModifyInstanceMonitorTypeResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_monitor_type_with_options(request, runtime)

    async def modify_instance_monitor_type_async(
        self,
        request: main_models.ModifyInstanceMonitorTypeRequest,
    ) -> main_models.ModifyInstanceMonitorTypeResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_monitor_type_with_options_async(request, runtime)

    def modify_instance_spec_with_options(
        self,
        tmp_req: main_models.ModifyInstanceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceSpecResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_spec_with_options_async(
        self,
        tmp_req: main_models.ModifyInstanceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceSpecResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_spec(
        self,
        request: main_models.ModifyInstanceSpecRequest,
    ) -> main_models.ModifyInstanceSpecResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_spec_with_options(request, runtime)

    async def modify_instance_spec_async(
        self,
        request: main_models.ModifyInstanceSpecRequest,
    ) -> main_models.ModifyInstanceSpecResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_spec_with_options_async(request, runtime)

    def modify_instance_vswitch_with_options(
        self,
        tmp_req: main_models.ModifyInstanceVswitchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceVswitchResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceVswitchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceVswitch',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceVswitchResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_vswitch_with_options_async(
        self,
        tmp_req: main_models.ModifyInstanceVswitchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceVswitchResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceVswitchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceVswitch',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceVswitchResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_vswitch(
        self,
        request: main_models.ModifyInstanceVswitchRequest,
    ) -> main_models.ModifyInstanceVswitchResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_vswitch_with_options(request, runtime)

    async def modify_instance_vswitch_async(
        self,
        request: main_models.ModifyInstanceVswitchRequest,
    ) -> main_models.ModifyInstanceVswitchResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_vswitch_with_options_async(request, runtime)

    def modify_namespace_spec_v2with_options(
        self,
        tmp_req: main_models.ModifyNamespaceSpecV2Request,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyNamespaceSpecV2Response:
        tmp_req.validate()
        request = main_models.ModifyNamespaceSpecV2ShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.elastic_resource_spec):
            request.elastic_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.elastic_resource_spec, 'ElasticResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.guaranteed_resource_spec):
            request.guaranteed_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.guaranteed_resource_spec, 'GuaranteedResourceSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.ha):
            query['Ha'] = request.ha
        body = {}
        if not DaraCore.is_null(request.elastic_resource_spec_shrink):
            body['ElasticResourceSpec'] = request.elastic_resource_spec_shrink
        if not DaraCore.is_null(request.guaranteed_resource_spec_shrink):
            body['GuaranteedResourceSpec'] = request.guaranteed_resource_spec_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyNamespaceSpecV2',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyNamespaceSpecV2Response(),
            self.call_api(params, req, runtime)
        )

    async def modify_namespace_spec_v2with_options_async(
        self,
        tmp_req: main_models.ModifyNamespaceSpecV2Request,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyNamespaceSpecV2Response:
        tmp_req.validate()
        request = main_models.ModifyNamespaceSpecV2ShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.elastic_resource_spec):
            request.elastic_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.elastic_resource_spec, 'ElasticResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.guaranteed_resource_spec):
            request.guaranteed_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.guaranteed_resource_spec, 'GuaranteedResourceSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.ha):
            query['Ha'] = request.ha
        body = {}
        if not DaraCore.is_null(request.elastic_resource_spec_shrink):
            body['ElasticResourceSpec'] = request.elastic_resource_spec_shrink
        if not DaraCore.is_null(request.guaranteed_resource_spec_shrink):
            body['GuaranteedResourceSpec'] = request.guaranteed_resource_spec_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyNamespaceSpecV2',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyNamespaceSpecV2Response(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_namespace_spec_v2(
        self,
        request: main_models.ModifyNamespaceSpecV2Request,
    ) -> main_models.ModifyNamespaceSpecV2Response:
        runtime = RuntimeOptions()
        return self.modify_namespace_spec_v2with_options(request, runtime)

    async def modify_namespace_spec_v2_async(
        self,
        request: main_models.ModifyNamespaceSpecV2Request,
    ) -> main_models.ModifyNamespaceSpecV2Response:
        runtime = RuntimeOptions()
        return await self.modify_namespace_spec_v2with_options_async(request, runtime)

    def modify_prepay_instance_spec_with_options(
        self,
        tmp_req: main_models.ModifyPrepayInstanceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyPrepayInstanceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyPrepayInstanceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.ha_zone_id):
            body['HaZoneId'] = request.ha_zone_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyPrepayInstanceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyPrepayInstanceSpecResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_prepay_instance_spec_with_options_async(
        self,
        tmp_req: main_models.ModifyPrepayInstanceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyPrepayInstanceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyPrepayInstanceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.ha_zone_id):
            body['HaZoneId'] = request.ha_zone_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyPrepayInstanceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyPrepayInstanceSpecResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_prepay_instance_spec(
        self,
        request: main_models.ModifyPrepayInstanceSpecRequest,
    ) -> main_models.ModifyPrepayInstanceSpecResponse:
        runtime = RuntimeOptions()
        return self.modify_prepay_instance_spec_with_options(request, runtime)

    async def modify_prepay_instance_spec_async(
        self,
        request: main_models.ModifyPrepayInstanceSpecRequest,
    ) -> main_models.ModifyPrepayInstanceSpecResponse:
        runtime = RuntimeOptions()
        return await self.modify_prepay_instance_spec_with_options_async(request, runtime)

    def modify_prepay_namespace_spec_with_options(
        self,
        tmp_req: main_models.ModifyPrepayNamespaceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyPrepayNamespaceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyPrepayNamespaceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyPrepayNamespaceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyPrepayNamespaceSpecResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_prepay_namespace_spec_with_options_async(
        self,
        tmp_req: main_models.ModifyPrepayNamespaceSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyPrepayNamespaceSpecResponse:
        tmp_req.validate()
        request = main_models.ModifyPrepayNamespaceSpecShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.namespace):
            body['Namespace'] = request.namespace
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyPrepayNamespaceSpec',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyPrepayNamespaceSpecResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_prepay_namespace_spec(
        self,
        request: main_models.ModifyPrepayNamespaceSpecRequest,
    ) -> main_models.ModifyPrepayNamespaceSpecResponse:
        runtime = RuntimeOptions()
        return self.modify_prepay_namespace_spec_with_options(request, runtime)

    async def modify_prepay_namespace_spec_async(
        self,
        request: main_models.ModifyPrepayNamespaceSpecRequest,
    ) -> main_models.ModifyPrepayNamespaceSpecResponse:
        runtime = RuntimeOptions()
        return await self.modify_prepay_namespace_spec_with_options_async(request, runtime)

    def open_flink_ai_service_with_options(
        self,
        request: main_models.OpenFlinkAiServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OpenFlinkAiServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_mode):
            query['BillingMode'] = request.billing_mode
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'OpenFlinkAiService',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenFlinkAiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_flink_ai_service_with_options_async(
        self,
        request: main_models.OpenFlinkAiServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OpenFlinkAiServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_mode):
            query['BillingMode'] = request.billing_mode
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'OpenFlinkAiService',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenFlinkAiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_flink_ai_service(
        self,
        request: main_models.OpenFlinkAiServiceRequest,
    ) -> main_models.OpenFlinkAiServiceResponse:
        runtime = RuntimeOptions()
        return self.open_flink_ai_service_with_options(request, runtime)

    async def open_flink_ai_service_async(
        self,
        request: main_models.OpenFlinkAiServiceRequest,
    ) -> main_models.OpenFlinkAiServiceResponse:
        runtime = RuntimeOptions()
        return await self.open_flink_ai_service_with_options_async(request, runtime)

    def query_convert_instance_price_with_options(
        self,
        tmp_req: main_models.QueryConvertInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryConvertInstancePriceResponse:
        tmp_req.validate()
        request = main_models.QueryConvertInstancePriceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.namespace_resource_specs):
            request.namespace_resource_specs_shrink = Utils.array_to_string_with_specified_style(tmp_req.namespace_resource_specs, 'NamespaceResourceSpecs', 'json')
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.is_auto_renew):
            body['IsAutoRenew'] = request.is_auto_renew
        if not DaraCore.is_null(request.namespace_resource_specs_shrink):
            body['NamespaceResourceSpecs'] = request.namespace_resource_specs_shrink
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryConvertInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryConvertInstancePriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_convert_instance_price_with_options_async(
        self,
        tmp_req: main_models.QueryConvertInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryConvertInstancePriceResponse:
        tmp_req.validate()
        request = main_models.QueryConvertInstancePriceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.namespace_resource_specs):
            request.namespace_resource_specs_shrink = Utils.array_to_string_with_specified_style(tmp_req.namespace_resource_specs, 'NamespaceResourceSpecs', 'json')
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.is_auto_renew):
            body['IsAutoRenew'] = request.is_auto_renew
        if not DaraCore.is_null(request.namespace_resource_specs_shrink):
            body['NamespaceResourceSpecs'] = request.namespace_resource_specs_shrink
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryConvertInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryConvertInstancePriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_convert_instance_price(
        self,
        request: main_models.QueryConvertInstancePriceRequest,
    ) -> main_models.QueryConvertInstancePriceResponse:
        runtime = RuntimeOptions()
        return self.query_convert_instance_price_with_options(request, runtime)

    async def query_convert_instance_price_async(
        self,
        request: main_models.QueryConvertInstancePriceRequest,
    ) -> main_models.QueryConvertInstancePriceResponse:
        runtime = RuntimeOptions()
        return await self.query_convert_instance_price_with_options_async(request, runtime)

    def query_convert_prepay_instance_price_with_options(
        self,
        request: main_models.QueryConvertPrepayInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryConvertPrepayInstancePriceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryConvertPrepayInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryConvertPrepayInstancePriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_convert_prepay_instance_price_with_options_async(
        self,
        request: main_models.QueryConvertPrepayInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryConvertPrepayInstancePriceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryConvertPrepayInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryConvertPrepayInstancePriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_convert_prepay_instance_price(
        self,
        request: main_models.QueryConvertPrepayInstancePriceRequest,
    ) -> main_models.QueryConvertPrepayInstancePriceResponse:
        runtime = RuntimeOptions()
        return self.query_convert_prepay_instance_price_with_options(request, runtime)

    async def query_convert_prepay_instance_price_async(
        self,
        request: main_models.QueryConvertPrepayInstancePriceRequest,
    ) -> main_models.QueryConvertPrepayInstancePriceResponse:
        runtime = RuntimeOptions()
        return await self.query_convert_prepay_instance_price_with_options_async(request, runtime)

    def query_create_instance_price_with_options(
        self,
        tmp_req: main_models.QueryCreateInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryCreateInstancePriceResponse:
        tmp_req.validate()
        request = main_models.QueryCreateInstancePriceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.storage):
            request.storage_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage, 'Storage', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.architecture_type):
            body['ArchitectureType'] = request.architecture_type
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.extra):
            body['Extra'] = request.extra
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.storage_shrink):
            body['Storage'] = request.storage_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryCreateInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryCreateInstancePriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_create_instance_price_with_options_async(
        self,
        tmp_req: main_models.QueryCreateInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryCreateInstancePriceResponse:
        tmp_req.validate()
        request = main_models.QueryCreateInstancePriceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.storage):
            request.storage_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage, 'Storage', 'json')
        if not DaraCore.is_null(tmp_req.v_switch_ids):
            request.v_switch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.v_switch_ids, 'VSwitchIds', 'json')
        body = {}
        if not DaraCore.is_null(request.architecture_type):
            body['ArchitectureType'] = request.architecture_type
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.extra):
            body['Extra'] = request.extra
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.instance_name):
            body['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.storage_shrink):
            body['Storage'] = request.storage_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        if not DaraCore.is_null(request.v_switch_ids_shrink):
            body['VSwitchIds'] = request.v_switch_ids_shrink
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryCreateInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryCreateInstancePriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_create_instance_price(
        self,
        request: main_models.QueryCreateInstancePriceRequest,
    ) -> main_models.QueryCreateInstancePriceResponse:
        runtime = RuntimeOptions()
        return self.query_create_instance_price_with_options(request, runtime)

    async def query_create_instance_price_async(
        self,
        request: main_models.QueryCreateInstancePriceRequest,
    ) -> main_models.QueryCreateInstancePriceResponse:
        runtime = RuntimeOptions()
        return await self.query_create_instance_price_with_options_async(request, runtime)

    def query_modify_instance_price_with_options(
        self,
        tmp_req: main_models.QueryModifyInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryModifyInstancePriceResponse:
        tmp_req.validate()
        request = main_models.QueryModifyInstancePriceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryModifyInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryModifyInstancePriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_modify_instance_price_with_options_async(
        self,
        tmp_req: main_models.QueryModifyInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryModifyInstancePriceResponse:
        tmp_req.validate()
        request = main_models.QueryModifyInstancePriceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ha_resource_spec):
            request.ha_resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_resource_spec, 'HaResourceSpec', 'json')
        if not DaraCore.is_null(tmp_req.ha_vswitch_ids):
            request.ha_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.ha_vswitch_ids, 'HaVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.resource_spec):
            request.resource_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_spec, 'ResourceSpec', 'json')
        body = {}
        if not DaraCore.is_null(request.ha):
            body['Ha'] = request.ha
        if not DaraCore.is_null(request.ha_resource_spec_shrink):
            body['HaResourceSpec'] = request.ha_resource_spec_shrink
        if not DaraCore.is_null(request.ha_vswitch_ids_shrink):
            body['HaVSwitchIds'] = request.ha_vswitch_ids_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.resource_spec_shrink):
            body['ResourceSpec'] = request.resource_spec_shrink
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryModifyInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryModifyInstancePriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_modify_instance_price(
        self,
        request: main_models.QueryModifyInstancePriceRequest,
    ) -> main_models.QueryModifyInstancePriceResponse:
        runtime = RuntimeOptions()
        return self.query_modify_instance_price_with_options(request, runtime)

    async def query_modify_instance_price_async(
        self,
        request: main_models.QueryModifyInstancePriceRequest,
    ) -> main_models.QueryModifyInstancePriceResponse:
        runtime = RuntimeOptions()
        return await self.query_modify_instance_price_with_options_async(request, runtime)

    def query_renew_instance_price_with_options(
        self,
        request: main_models.QueryRenewInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryRenewInstancePriceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryRenewInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryRenewInstancePriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_renew_instance_price_with_options_async(
        self,
        request: main_models.QueryRenewInstancePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryRenewInstancePriceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryRenewInstancePrice',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryRenewInstancePriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_renew_instance_price(
        self,
        request: main_models.QueryRenewInstancePriceRequest,
    ) -> main_models.QueryRenewInstancePriceResponse:
        runtime = RuntimeOptions()
        return self.query_renew_instance_price_with_options(request, runtime)

    async def query_renew_instance_price_async(
        self,
        request: main_models.QueryRenewInstancePriceRequest,
    ) -> main_models.QueryRenewInstancePriceResponse:
        runtime = RuntimeOptions()
        return await self.query_renew_instance_price_with_options_async(request, runtime)

    def renew_instance_with_options(
        self,
        request: main_models.RenewInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenewInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RenewInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenewInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def renew_instance_with_options_async(
        self,
        request: main_models.RenewInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenewInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.duration):
            body['Duration'] = request.duration
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.pricing_cycle):
            body['PricingCycle'] = request.pricing_cycle
        if not DaraCore.is_null(request.promotion_code):
            body['PromotionCode'] = request.promotion_code
        if not DaraCore.is_null(request.region):
            body['Region'] = request.region
        if not DaraCore.is_null(request.use_promotion_code):
            body['UsePromotionCode'] = request.use_promotion_code
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RenewInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenewInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def renew_instance(
        self,
        request: main_models.RenewInstanceRequest,
    ) -> main_models.RenewInstanceResponse:
        runtime = RuntimeOptions()
        return self.renew_instance_with_options(request, runtime)

    async def renew_instance_async(
        self,
        request: main_models.RenewInstanceRequest,
    ) -> main_models.RenewInstanceResponse:
        runtime = RuntimeOptions()
        return await self.renew_instance_with_options_async(request, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2021-10-28',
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
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2021-10-28',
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

    def terminate_hybrid_instance_with_options(
        self,
        request: main_models.TerminateHybridInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TerminateHybridInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TerminateHybridInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TerminateHybridInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def terminate_hybrid_instance_with_options_async(
        self,
        request: main_models.TerminateHybridInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TerminateHybridInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TerminateHybridInstance',
            version = '2021-10-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TerminateHybridInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def terminate_hybrid_instance(
        self,
        request: main_models.TerminateHybridInstanceRequest,
    ) -> main_models.TerminateHybridInstanceResponse:
        runtime = RuntimeOptions()
        return self.terminate_hybrid_instance_with_options(request, runtime)

    async def terminate_hybrid_instance_async(
        self,
        request: main_models.TerminateHybridInstanceRequest,
    ) -> main_models.TerminateHybridInstanceResponse:
        runtime = RuntimeOptions()
        return await self.terminate_hybrid_instance_with_options_async(request, runtime)

    def untag_resources_with_options(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key):
            query['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2021-10-28',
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
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key):
            query['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2021-10-28',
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
