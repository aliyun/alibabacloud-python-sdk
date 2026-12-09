# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_ehpcinstant20230701 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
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
        self._product_id = 'EhpcInstant'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('ehpcinstant', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_image_with_options(
        self,
        tmp_req: main_models.AddImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddImageResponse:
        tmp_req.validate()
        request = main_models.AddImageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.container_image_spec):
            request.container_image_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.container_image_spec, 'ContainerImageSpec', 'json')
        if not DaraCore.is_null(tmp_req.vmimage_spec):
            request.vmimage_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.vmimage_spec, 'VMImageSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.container_image_spec_shrink):
            query['ContainerImageSpec'] = request.container_image_spec_shrink
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        if not DaraCore.is_null(request.image_version):
            query['ImageVersion'] = request.image_version
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.vmimage_spec_shrink):
            query['VMImageSpec'] = request.vmimage_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddImage',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_image_with_options_async(
        self,
        tmp_req: main_models.AddImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddImageResponse:
        tmp_req.validate()
        request = main_models.AddImageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.container_image_spec):
            request.container_image_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.container_image_spec, 'ContainerImageSpec', 'json')
        if not DaraCore.is_null(tmp_req.vmimage_spec):
            request.vmimage_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.vmimage_spec, 'VMImageSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.container_image_spec_shrink):
            query['ContainerImageSpec'] = request.container_image_spec_shrink
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        if not DaraCore.is_null(request.image_version):
            query['ImageVersion'] = request.image_version
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.vmimage_spec_shrink):
            query['VMImageSpec'] = request.vmimage_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddImage',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_image(
        self,
        request: main_models.AddImageRequest,
    ) -> main_models.AddImageResponse:
        runtime = RuntimeOptions()
        return self.add_image_with_options(request, runtime)

    async def add_image_async(
        self,
        request: main_models.AddImageRequest,
    ) -> main_models.AddImageResponse:
        runtime = RuntimeOptions()
        return await self.add_image_with_options_async(request, runtime)

    def create_action_plan_with_options(
        self,
        tmp_req: main_models.CreateActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateActionPlanResponse:
        tmp_req.validate()
        request = main_models.CreateActionPlanShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.regions):
            request.regions_shrink = Utils.array_to_string_with_specified_style(tmp_req.regions, 'Regions', 'json')
        if not DaraCore.is_null(tmp_req.resources):
            request.resources_shrink = Utils.array_to_string_with_specified_style(tmp_req.resources, 'Resources', 'json')
        query = {}
        if not DaraCore.is_null(request.action_plan_name):
            query['ActionPlanName'] = request.action_plan_name
        if not DaraCore.is_null(request.allocation_spec):
            query['AllocationSpec'] = request.allocation_spec
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.desired_capacity):
            query['DesiredCapacity'] = request.desired_capacity
        if not DaraCore.is_null(request.interval_minutes):
            query['IntervalMinutes'] = request.interval_minutes
        if not DaraCore.is_null(request.level):
            query['Level'] = request.level
        if not DaraCore.is_null(request.prolog_script):
            query['PrologScript'] = request.prolog_script
        if not DaraCore.is_null(request.regions_shrink):
            query['Regions'] = request.regions_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.resources_shrink):
            query['Resources'] = request.resources_shrink
        if not DaraCore.is_null(request.script):
            query['Script'] = request.script
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateActionPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_action_plan_with_options_async(
        self,
        tmp_req: main_models.CreateActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateActionPlanResponse:
        tmp_req.validate()
        request = main_models.CreateActionPlanShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.regions):
            request.regions_shrink = Utils.array_to_string_with_specified_style(tmp_req.regions, 'Regions', 'json')
        if not DaraCore.is_null(tmp_req.resources):
            request.resources_shrink = Utils.array_to_string_with_specified_style(tmp_req.resources, 'Resources', 'json')
        query = {}
        if not DaraCore.is_null(request.action_plan_name):
            query['ActionPlanName'] = request.action_plan_name
        if not DaraCore.is_null(request.allocation_spec):
            query['AllocationSpec'] = request.allocation_spec
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.desired_capacity):
            query['DesiredCapacity'] = request.desired_capacity
        if not DaraCore.is_null(request.interval_minutes):
            query['IntervalMinutes'] = request.interval_minutes
        if not DaraCore.is_null(request.level):
            query['Level'] = request.level
        if not DaraCore.is_null(request.prolog_script):
            query['PrologScript'] = request.prolog_script
        if not DaraCore.is_null(request.regions_shrink):
            query['Regions'] = request.regions_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.resources_shrink):
            query['Resources'] = request.resources_shrink
        if not DaraCore.is_null(request.script):
            query['Script'] = request.script
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateActionPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_action_plan(
        self,
        request: main_models.CreateActionPlanRequest,
    ) -> main_models.CreateActionPlanResponse:
        runtime = RuntimeOptions()
        return self.create_action_plan_with_options(request, runtime)

    async def create_action_plan_async(
        self,
        request: main_models.CreateActionPlanRequest,
    ) -> main_models.CreateActionPlanResponse:
        runtime = RuntimeOptions()
        return await self.create_action_plan_with_options_async(request, runtime)

    def create_firewall_policy_with_options(
        self,
        tmp_req: main_models.CreateFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateFirewallPolicyResponse:
        tmp_req.validate()
        request = main_models.CreateFirewallPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.firewall_rules):
            request.firewall_rules_shrink = Utils.array_to_string_with_specified_style(tmp_req.firewall_rules, 'FirewallRules', 'json')
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.firewall_rules_shrink):
            query['FirewallRules'] = request.firewall_rules_shrink
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateFirewallPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_firewall_policy_with_options_async(
        self,
        tmp_req: main_models.CreateFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateFirewallPolicyResponse:
        tmp_req.validate()
        request = main_models.CreateFirewallPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.firewall_rules):
            request.firewall_rules_shrink = Utils.array_to_string_with_specified_style(tmp_req.firewall_rules, 'FirewallRules', 'json')
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.firewall_rules_shrink):
            query['FirewallRules'] = request.firewall_rules_shrink
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateFirewallPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_firewall_policy(
        self,
        request: main_models.CreateFirewallPolicyRequest,
    ) -> main_models.CreateFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return self.create_firewall_policy_with_options(request, runtime)

    async def create_firewall_policy_async(
        self,
        request: main_models.CreateFirewallPolicyRequest,
    ) -> main_models.CreateFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return await self.create_firewall_policy_with_options_async(request, runtime)

    def create_job_with_options(
        self,
        tmp_req: main_models.CreateJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateJobResponse:
        tmp_req.validate()
        request = main_models.CreateJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.dependency_policy):
            request.dependency_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.dependency_policy, 'DependencyPolicy', 'json')
        if not DaraCore.is_null(tmp_req.deployment_policy):
            request.deployment_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.deployment_policy, 'DeploymentPolicy', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.tasks):
            request.tasks_shrink = Utils.array_to_string_with_specified_style(tmp_req.tasks, 'Tasks', 'json')
        query = {}
        if not DaraCore.is_null(request.dependency_policy_shrink):
            query['DependencyPolicy'] = request.dependency_policy_shrink
        if not DaraCore.is_null(request.deployment_policy_shrink):
            query['DeploymentPolicy'] = request.deployment_policy_shrink
        if not DaraCore.is_null(request.job_description):
            query['JobDescription'] = request.job_description
        if not DaraCore.is_null(request.job_name):
            query['JobName'] = request.job_name
        if not DaraCore.is_null(request.job_scheduler):
            query['JobScheduler'] = request.job_scheduler
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        if not DaraCore.is_null(request.security_policy_shrink):
            query['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.tasks_shrink):
            query['Tasks'] = request.tasks_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateJob',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_job_with_options_async(
        self,
        tmp_req: main_models.CreateJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateJobResponse:
        tmp_req.validate()
        request = main_models.CreateJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.dependency_policy):
            request.dependency_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.dependency_policy, 'DependencyPolicy', 'json')
        if not DaraCore.is_null(tmp_req.deployment_policy):
            request.deployment_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.deployment_policy, 'DeploymentPolicy', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.tasks):
            request.tasks_shrink = Utils.array_to_string_with_specified_style(tmp_req.tasks, 'Tasks', 'json')
        query = {}
        if not DaraCore.is_null(request.dependency_policy_shrink):
            query['DependencyPolicy'] = request.dependency_policy_shrink
        if not DaraCore.is_null(request.deployment_policy_shrink):
            query['DeploymentPolicy'] = request.deployment_policy_shrink
        if not DaraCore.is_null(request.job_description):
            query['JobDescription'] = request.job_description
        if not DaraCore.is_null(request.job_name):
            query['JobName'] = request.job_name
        if not DaraCore.is_null(request.job_scheduler):
            query['JobScheduler'] = request.job_scheduler
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        if not DaraCore.is_null(request.security_policy_shrink):
            query['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.tasks_shrink):
            query['Tasks'] = request.tasks_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateJob',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_job(
        self,
        request: main_models.CreateJobRequest,
    ) -> main_models.CreateJobResponse:
        runtime = RuntimeOptions()
        return self.create_job_with_options(request, runtime)

    async def create_job_async(
        self,
        request: main_models.CreateJobRequest,
    ) -> main_models.CreateJobResponse:
        runtime = RuntimeOptions()
        return await self.create_job_with_options_async(request, runtime)

    def create_job_template_with_options(
        self,
        tmp_req: main_models.CreateJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateJobTemplateResponse:
        tmp_req.validate()
        request = main_models.CreateJobTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_template_config):
            request.job_template_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_template_config, 'JobTemplateConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.job_template_config_shrink):
            query['JobTemplateConfig'] = request.job_template_config_shrink
        if not DaraCore.is_null(request.job_template_description):
            query['JobTemplateDescription'] = request.job_template_description
        if not DaraCore.is_null(request.job_template_name):
            query['JobTemplateName'] = request.job_template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateJobTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_job_template_with_options_async(
        self,
        tmp_req: main_models.CreateJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateJobTemplateResponse:
        tmp_req.validate()
        request = main_models.CreateJobTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_template_config):
            request.job_template_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_template_config, 'JobTemplateConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.job_template_config_shrink):
            query['JobTemplateConfig'] = request.job_template_config_shrink
        if not DaraCore.is_null(request.job_template_description):
            query['JobTemplateDescription'] = request.job_template_description
        if not DaraCore.is_null(request.job_template_name):
            query['JobTemplateName'] = request.job_template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateJobTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_job_template(
        self,
        request: main_models.CreateJobTemplateRequest,
    ) -> main_models.CreateJobTemplateResponse:
        runtime = RuntimeOptions()
        return self.create_job_template_with_options(request, runtime)

    async def create_job_template_async(
        self,
        request: main_models.CreateJobTemplateRequest,
    ) -> main_models.CreateJobTemplateResponse:
        runtime = RuntimeOptions()
        return await self.create_job_template_with_options_async(request, runtime)

    def create_pool_with_options(
        self,
        tmp_req: main_models.CreatePoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreatePoolResponse:
        tmp_req.validate()
        request = main_models.CreatePoolShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_limits):
            request.resource_limits_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_limits, 'ResourceLimits', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        if not DaraCore.is_null(request.priority):
            query['Priority'] = request.priority
        if not DaraCore.is_null(request.resource_limits_shrink):
            query['ResourceLimits'] = request.resource_limits_shrink
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        if not DaraCore.is_null(request.tags_shrink):
            query['Tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreatePool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_pool_with_options_async(
        self,
        tmp_req: main_models.CreatePoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreatePoolResponse:
        tmp_req.validate()
        request = main_models.CreatePoolShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_limits):
            request.resource_limits_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_limits, 'ResourceLimits', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        if not DaraCore.is_null(request.priority):
            query['Priority'] = request.priority
        if not DaraCore.is_null(request.resource_limits_shrink):
            query['ResourceLimits'] = request.resource_limits_shrink
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        if not DaraCore.is_null(request.tags_shrink):
            query['Tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreatePool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_pool(
        self,
        request: main_models.CreatePoolRequest,
    ) -> main_models.CreatePoolResponse:
        runtime = RuntimeOptions()
        return self.create_pool_with_options(request, runtime)

    async def create_pool_async(
        self,
        request: main_models.CreatePoolRequest,
    ) -> main_models.CreatePoolResponse:
        runtime = RuntimeOptions()
        return await self.create_pool_with_options_async(request, runtime)

    def create_scheduling_policy_with_options(
        self,
        request: main_models.CreateSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allocation_policy):
            query['AllocationPolicy'] = request.allocation_policy
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.time_out):
            query['TimeOut'] = request.time_out
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSchedulingPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_scheduling_policy_with_options_async(
        self,
        request: main_models.CreateSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allocation_policy):
            query['AllocationPolicy'] = request.allocation_policy
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.time_out):
            query['TimeOut'] = request.time_out
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSchedulingPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_scheduling_policy(
        self,
        request: main_models.CreateSchedulingPolicyRequest,
    ) -> main_models.CreateSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return self.create_scheduling_policy_with_options(request, runtime)

    async def create_scheduling_policy_async(
        self,
        request: main_models.CreateSchedulingPolicyRequest,
    ) -> main_models.CreateSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return await self.create_scheduling_policy_with_options_async(request, runtime)

    def create_vpc_connection_with_options(
        self,
        request: main_models.CreateVpcConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateVpcConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateVpcConnection',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVpcConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_vpc_connection_with_options_async(
        self,
        request: main_models.CreateVpcConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateVpcConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateVpcConnection',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVpcConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_vpc_connection(
        self,
        request: main_models.CreateVpcConnectionRequest,
    ) -> main_models.CreateVpcConnectionResponse:
        runtime = RuntimeOptions()
        return self.create_vpc_connection_with_options(request, runtime)

    async def create_vpc_connection_async(
        self,
        request: main_models.CreateVpcConnectionRequest,
    ) -> main_models.CreateVpcConnectionResponse:
        runtime = RuntimeOptions()
        return await self.create_vpc_connection_with_options_async(request, runtime)

    def delete_action_plan_with_options(
        self,
        request: main_models.DeleteActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteActionPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteActionPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_action_plan_with_options_async(
        self,
        request: main_models.DeleteActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteActionPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteActionPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_action_plan(
        self,
        request: main_models.DeleteActionPlanRequest,
    ) -> main_models.DeleteActionPlanResponse:
        runtime = RuntimeOptions()
        return self.delete_action_plan_with_options(request, runtime)

    async def delete_action_plan_async(
        self,
        request: main_models.DeleteActionPlanRequest,
    ) -> main_models.DeleteActionPlanResponse:
        runtime = RuntimeOptions()
        return await self.delete_action_plan_with_options_async(request, runtime)

    def delete_firewall_policy_with_options(
        self,
        request: main_models.DeleteFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteFirewallPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.firewall_policy_id):
            query['FirewallPolicyId'] = request.firewall_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteFirewallPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_firewall_policy_with_options_async(
        self,
        request: main_models.DeleteFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteFirewallPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.firewall_policy_id):
            query['FirewallPolicyId'] = request.firewall_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteFirewallPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_firewall_policy(
        self,
        request: main_models.DeleteFirewallPolicyRequest,
    ) -> main_models.DeleteFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return self.delete_firewall_policy_with_options(request, runtime)

    async def delete_firewall_policy_async(
        self,
        request: main_models.DeleteFirewallPolicyRequest,
    ) -> main_models.DeleteFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return await self.delete_firewall_policy_with_options_async(request, runtime)

    def delete_job_records_with_options(
        self,
        tmp_req: main_models.DeleteJobRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteJobRecordsResponse:
        tmp_req.validate()
        request = main_models.DeleteJobRecordsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_ids):
            request.job_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_ids, 'JobIds', 'json')
        query = {}
        if not DaraCore.is_null(request.job_ids_shrink):
            query['JobIds'] = request.job_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteJobRecords',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteJobRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_job_records_with_options_async(
        self,
        tmp_req: main_models.DeleteJobRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteJobRecordsResponse:
        tmp_req.validate()
        request = main_models.DeleteJobRecordsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_ids):
            request.job_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_ids, 'JobIds', 'json')
        query = {}
        if not DaraCore.is_null(request.job_ids_shrink):
            query['JobIds'] = request.job_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteJobRecords',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteJobRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_job_records(
        self,
        request: main_models.DeleteJobRecordsRequest,
    ) -> main_models.DeleteJobRecordsResponse:
        runtime = RuntimeOptions()
        return self.delete_job_records_with_options(request, runtime)

    async def delete_job_records_async(
        self,
        request: main_models.DeleteJobRecordsRequest,
    ) -> main_models.DeleteJobRecordsResponse:
        runtime = RuntimeOptions()
        return await self.delete_job_records_with_options_async(request, runtime)

    def delete_job_template_with_options(
        self,
        request: main_models.DeleteJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteJobTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteJobTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_job_template_with_options_async(
        self,
        request: main_models.DeleteJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteJobTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteJobTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_job_template(
        self,
        request: main_models.DeleteJobTemplateRequest,
    ) -> main_models.DeleteJobTemplateResponse:
        runtime = RuntimeOptions()
        return self.delete_job_template_with_options(request, runtime)

    async def delete_job_template_async(
        self,
        request: main_models.DeleteJobTemplateRequest,
    ) -> main_models.DeleteJobTemplateResponse:
        runtime = RuntimeOptions()
        return await self.delete_job_template_with_options_async(request, runtime)

    def delete_jobs_with_options(
        self,
        tmp_req: main_models.DeleteJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteJobsResponse:
        tmp_req.validate()
        request = main_models.DeleteJobsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.executor_ids):
            request.executor_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.executor_ids, 'ExecutorIds', 'json')
        if not DaraCore.is_null(tmp_req.job_spec):
            request.job_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_spec, 'JobSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.executor_ids_shrink):
            query['ExecutorIds'] = request.executor_ids_shrink
        if not DaraCore.is_null(request.job_scheduler):
            query['JobScheduler'] = request.job_scheduler
        if not DaraCore.is_null(request.job_spec_shrink):
            query['JobSpec'] = request.job_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteJobs',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_jobs_with_options_async(
        self,
        tmp_req: main_models.DeleteJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteJobsResponse:
        tmp_req.validate()
        request = main_models.DeleteJobsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.executor_ids):
            request.executor_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.executor_ids, 'ExecutorIds', 'json')
        if not DaraCore.is_null(tmp_req.job_spec):
            request.job_spec_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_spec, 'JobSpec', 'json')
        query = {}
        if not DaraCore.is_null(request.executor_ids_shrink):
            query['ExecutorIds'] = request.executor_ids_shrink
        if not DaraCore.is_null(request.job_scheduler):
            query['JobScheduler'] = request.job_scheduler
        if not DaraCore.is_null(request.job_spec_shrink):
            query['JobSpec'] = request.job_spec_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteJobs',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_jobs(
        self,
        request: main_models.DeleteJobsRequest,
    ) -> main_models.DeleteJobsResponse:
        runtime = RuntimeOptions()
        return self.delete_jobs_with_options(request, runtime)

    async def delete_jobs_async(
        self,
        request: main_models.DeleteJobsRequest,
    ) -> main_models.DeleteJobsResponse:
        runtime = RuntimeOptions()
        return await self.delete_jobs_with_options_async(request, runtime)

    def delete_pool_with_options(
        self,
        request: main_models.DeletePoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeletePoolResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeletePool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_pool_with_options_async(
        self,
        request: main_models.DeletePoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeletePoolResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeletePool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_pool(
        self,
        request: main_models.DeletePoolRequest,
    ) -> main_models.DeletePoolResponse:
        runtime = RuntimeOptions()
        return self.delete_pool_with_options(request, runtime)

    async def delete_pool_async(
        self,
        request: main_models.DeletePoolRequest,
    ) -> main_models.DeletePoolResponse:
        runtime = RuntimeOptions()
        return await self.delete_pool_with_options_async(request, runtime)

    def delete_scheduling_policy_with_options(
        self,
        request: main_models.DeleteSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSchedulingPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_scheduling_policy_with_options_async(
        self,
        request: main_models.DeleteSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSchedulingPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_scheduling_policy(
        self,
        request: main_models.DeleteSchedulingPolicyRequest,
    ) -> main_models.DeleteSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return self.delete_scheduling_policy_with_options(request, runtime)

    async def delete_scheduling_policy_async(
        self,
        request: main_models.DeleteSchedulingPolicyRequest,
    ) -> main_models.DeleteSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return await self.delete_scheduling_policy_with_options_async(request, runtime)

    def delete_vpc_connection_with_options(
        self,
        request: main_models.DeleteVpcConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVpcConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.vpc_connection_id):
            query['VpcConnectionId'] = request.vpc_connection_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVpcConnection',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVpcConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_vpc_connection_with_options_async(
        self,
        request: main_models.DeleteVpcConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVpcConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.vpc_connection_id):
            query['VpcConnectionId'] = request.vpc_connection_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVpcConnection',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVpcConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_vpc_connection(
        self,
        request: main_models.DeleteVpcConnectionRequest,
    ) -> main_models.DeleteVpcConnectionResponse:
        runtime = RuntimeOptions()
        return self.delete_vpc_connection_with_options(request, runtime)

    async def delete_vpc_connection_async(
        self,
        request: main_models.DeleteVpcConnectionRequest,
    ) -> main_models.DeleteVpcConnectionResponse:
        runtime = RuntimeOptions()
        return await self.delete_vpc_connection_with_options_async(request, runtime)

    def describe_firewall_policy_with_options(
        self,
        request: main_models.DescribeFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeFirewallPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.firewall_policy_id):
            query['FirewallPolicyId'] = request.firewall_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeFirewallPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_firewall_policy_with_options_async(
        self,
        request: main_models.DescribeFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeFirewallPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.firewall_policy_id):
            query['FirewallPolicyId'] = request.firewall_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeFirewallPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_firewall_policy(
        self,
        request: main_models.DescribeFirewallPolicyRequest,
    ) -> main_models.DescribeFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return self.describe_firewall_policy_with_options(request, runtime)

    async def describe_firewall_policy_async(
        self,
        request: main_models.DescribeFirewallPolicyRequest,
    ) -> main_models.DescribeFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return await self.describe_firewall_policy_with_options_async(request, runtime)

    def describe_job_metric_data_with_options(
        self,
        tmp_req: main_models.DescribeJobMetricDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeJobMetricDataResponse:
        tmp_req.validate()
        request = main_models.DescribeJobMetricDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.array_index):
            request.array_index_shrink = Utils.array_to_string_with_specified_style(tmp_req.array_index, 'ArrayIndex', 'json')
        query = {}
        if not DaraCore.is_null(request.array_index_shrink):
            query['ArrayIndex'] = request.array_index_shrink
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.metric_name):
            query['MetricName'] = request.metric_name
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeJobMetricData',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeJobMetricDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_job_metric_data_with_options_async(
        self,
        tmp_req: main_models.DescribeJobMetricDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeJobMetricDataResponse:
        tmp_req.validate()
        request = main_models.DescribeJobMetricDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.array_index):
            request.array_index_shrink = Utils.array_to_string_with_specified_style(tmp_req.array_index, 'ArrayIndex', 'json')
        query = {}
        if not DaraCore.is_null(request.array_index_shrink):
            query['ArrayIndex'] = request.array_index_shrink
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.metric_name):
            query['MetricName'] = request.metric_name
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeJobMetricData',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeJobMetricDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_job_metric_data(
        self,
        request: main_models.DescribeJobMetricDataRequest,
    ) -> main_models.DescribeJobMetricDataResponse:
        runtime = RuntimeOptions()
        return self.describe_job_metric_data_with_options(request, runtime)

    async def describe_job_metric_data_async(
        self,
        request: main_models.DescribeJobMetricDataRequest,
    ) -> main_models.DescribeJobMetricDataResponse:
        runtime = RuntimeOptions()
        return await self.describe_job_metric_data_with_options_async(request, runtime)

    def describe_job_metric_last_with_options(
        self,
        tmp_req: main_models.DescribeJobMetricLastRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeJobMetricLastResponse:
        tmp_req.validate()
        request = main_models.DescribeJobMetricLastShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.array_index):
            request.array_index_shrink = Utils.array_to_string_with_specified_style(tmp_req.array_index, 'ArrayIndex', 'json')
        query = {}
        if not DaraCore.is_null(request.array_index_shrink):
            query['ArrayIndex'] = request.array_index_shrink
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeJobMetricLast',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeJobMetricLastResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_job_metric_last_with_options_async(
        self,
        tmp_req: main_models.DescribeJobMetricLastRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeJobMetricLastResponse:
        tmp_req.validate()
        request = main_models.DescribeJobMetricLastShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.array_index):
            request.array_index_shrink = Utils.array_to_string_with_specified_style(tmp_req.array_index, 'ArrayIndex', 'json')
        query = {}
        if not DaraCore.is_null(request.array_index_shrink):
            query['ArrayIndex'] = request.array_index_shrink
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeJobMetricLast',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeJobMetricLastResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_job_metric_last(
        self,
        request: main_models.DescribeJobMetricLastRequest,
    ) -> main_models.DescribeJobMetricLastResponse:
        runtime = RuntimeOptions()
        return self.describe_job_metric_last_with_options(request, runtime)

    async def describe_job_metric_last_async(
        self,
        request: main_models.DescribeJobMetricLastRequest,
    ) -> main_models.DescribeJobMetricLastResponse:
        runtime = RuntimeOptions()
        return await self.describe_job_metric_last_with_options_async(request, runtime)

    def describe_job_results_with_options(
        self,
        request: main_models.DescribeJobResultsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeJobResultsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.array_index):
            query['ArrayIndex'] = request.array_index
        if not DaraCore.is_null(request.content_encoding):
            query['ContentEncoding'] = request.content_encoding
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.limit_bytes):
            query['LimitBytes'] = request.limit_bytes
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeJobResults',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeJobResultsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_job_results_with_options_async(
        self,
        request: main_models.DescribeJobResultsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeJobResultsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.array_index):
            query['ArrayIndex'] = request.array_index
        if not DaraCore.is_null(request.content_encoding):
            query['ContentEncoding'] = request.content_encoding
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.limit_bytes):
            query['LimitBytes'] = request.limit_bytes
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeJobResults',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeJobResultsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_job_results(
        self,
        request: main_models.DescribeJobResultsRequest,
    ) -> main_models.DescribeJobResultsResponse:
        runtime = RuntimeOptions()
        return self.describe_job_results_with_options(request, runtime)

    async def describe_job_results_async(
        self,
        request: main_models.DescribeJobResultsRequest,
    ) -> main_models.DescribeJobResultsResponse:
        runtime = RuntimeOptions()
        return await self.describe_job_results_with_options_async(request, runtime)

    def describe_scheduling_policy_with_options(
        self,
        request: main_models.DescribeSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSchedulingPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_scheduling_policy_with_options_async(
        self,
        request: main_models.DescribeSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSchedulingPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_scheduling_policy(
        self,
        request: main_models.DescribeSchedulingPolicyRequest,
    ) -> main_models.DescribeSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return self.describe_scheduling_policy_with_options(request, runtime)

    async def describe_scheduling_policy_async(
        self,
        request: main_models.DescribeSchedulingPolicyRequest,
    ) -> main_models.DescribeSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return await self.describe_scheduling_policy_with_options_async(request, runtime)

    def get_action_plan_with_options(
        self,
        request: main_models.GetActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetActionPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetActionPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_action_plan_with_options_async(
        self,
        request: main_models.GetActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetActionPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetActionPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_action_plan(
        self,
        request: main_models.GetActionPlanRequest,
    ) -> main_models.GetActionPlanResponse:
        runtime = RuntimeOptions()
        return self.get_action_plan_with_options(request, runtime)

    async def get_action_plan_async(
        self,
        request: main_models.GetActionPlanRequest,
    ) -> main_models.GetActionPlanResponse:
        runtime = RuntimeOptions()
        return await self.get_action_plan_with_options_async(request, runtime)

    def get_app_versions_with_options(
        self,
        request: main_models.GetAppVersionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAppVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.image_category):
            query['ImageCategory'] = request.image_category
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAppVersions',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAppVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_app_versions_with_options_async(
        self,
        request: main_models.GetAppVersionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAppVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.image_category):
            query['ImageCategory'] = request.image_category
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAppVersions',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAppVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_app_versions(
        self,
        request: main_models.GetAppVersionsRequest,
    ) -> main_models.GetAppVersionsResponse:
        runtime = RuntimeOptions()
        return self.get_app_versions_with_options(request, runtime)

    async def get_app_versions_async(
        self,
        request: main_models.GetAppVersionsRequest,
    ) -> main_models.GetAppVersionsResponse:
        runtime = RuntimeOptions()
        return await self.get_app_versions_with_options_async(request, runtime)

    def get_image_with_options(
        self,
        tmp_req: main_models.GetImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageResponse:
        tmp_req.validate()
        request = main_models.GetImageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.additional_region_ids):
            request.additional_region_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.additional_region_ids, 'AdditionalRegionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.additional_region_ids_shrink):
            query['AdditionalRegionIds'] = request.additional_region_ids_shrink
        if not DaraCore.is_null(request.image_category):
            query['ImageCategory'] = request.image_category
        if not DaraCore.is_null(request.image_id):
            query['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImage',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_with_options_async(
        self,
        tmp_req: main_models.GetImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageResponse:
        tmp_req.validate()
        request = main_models.GetImageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.additional_region_ids):
            request.additional_region_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.additional_region_ids, 'AdditionalRegionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.additional_region_ids_shrink):
            query['AdditionalRegionIds'] = request.additional_region_ids_shrink
        if not DaraCore.is_null(request.image_category):
            query['ImageCategory'] = request.image_category
        if not DaraCore.is_null(request.image_id):
            query['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImage',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image(
        self,
        request: main_models.GetImageRequest,
    ) -> main_models.GetImageResponse:
        runtime = RuntimeOptions()
        return self.get_image_with_options(request, runtime)

    async def get_image_async(
        self,
        request: main_models.GetImageRequest,
    ) -> main_models.GetImageResponse:
        runtime = RuntimeOptions()
        return await self.get_image_with_options_async(request, runtime)

    def get_job_with_options(
        self,
        request: main_models.GetJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJob',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_with_options_async(
        self,
        request: main_models.GetJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJob',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job(
        self,
        request: main_models.GetJobRequest,
    ) -> main_models.GetJobResponse:
        runtime = RuntimeOptions()
        return self.get_job_with_options(request, runtime)

    async def get_job_async(
        self,
        request: main_models.GetJobRequest,
    ) -> main_models.GetJobResponse:
        runtime = RuntimeOptions()
        return await self.get_job_with_options_async(request, runtime)

    def get_job_record_duration_with_options(
        self,
        request: main_models.GetJobRecordDurationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobRecordDurationResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetJobRecordDuration',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobRecordDurationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_record_duration_with_options_async(
        self,
        request: main_models.GetJobRecordDurationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobRecordDurationResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetJobRecordDuration',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobRecordDurationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_record_duration(
        self,
        request: main_models.GetJobRecordDurationRequest,
    ) -> main_models.GetJobRecordDurationResponse:
        runtime = RuntimeOptions()
        return self.get_job_record_duration_with_options(request, runtime)

    async def get_job_record_duration_async(
        self,
        request: main_models.GetJobRecordDurationRequest,
    ) -> main_models.GetJobRecordDurationResponse:
        runtime = RuntimeOptions()
        return await self.get_job_record_duration_with_options_async(request, runtime)

    def get_job_template_with_options(
        self,
        request: main_models.GetJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_template_with_options_async(
        self,
        request: main_models.GetJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_template(
        self,
        request: main_models.GetJobTemplateRequest,
    ) -> main_models.GetJobTemplateResponse:
        runtime = RuntimeOptions()
        return self.get_job_template_with_options(request, runtime)

    async def get_job_template_async(
        self,
        request: main_models.GetJobTemplateRequest,
    ) -> main_models.GetJobTemplateResponse:
        runtime = RuntimeOptions()
        return await self.get_job_template_with_options_async(request, runtime)

    def get_pool_with_options(
        self,
        request: main_models.GetPoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPoolResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_pool_with_options_async(
        self,
        request: main_models.GetPoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPoolResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_pool(
        self,
        request: main_models.GetPoolRequest,
    ) -> main_models.GetPoolResponse:
        runtime = RuntimeOptions()
        return self.get_pool_with_options(request, runtime)

    async def get_pool_async(
        self,
        request: main_models.GetPoolRequest,
    ) -> main_models.GetPoolResponse:
        runtime = RuntimeOptions()
        return await self.get_pool_with_options_async(request, runtime)

    def list_action_plan_activities_with_options(
        self,
        request: main_models.ListActionPlanActivitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListActionPlanActivitiesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListActionPlanActivities',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListActionPlanActivitiesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_action_plan_activities_with_options_async(
        self,
        request: main_models.ListActionPlanActivitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListActionPlanActivitiesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListActionPlanActivities',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListActionPlanActivitiesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_action_plan_activities(
        self,
        request: main_models.ListActionPlanActivitiesRequest,
    ) -> main_models.ListActionPlanActivitiesResponse:
        runtime = RuntimeOptions()
        return self.list_action_plan_activities_with_options(request, runtime)

    async def list_action_plan_activities_async(
        self,
        request: main_models.ListActionPlanActivitiesRequest,
    ) -> main_models.ListActionPlanActivitiesResponse:
        runtime = RuntimeOptions()
        return await self.list_action_plan_activities_with_options_async(request, runtime)

    def list_action_plans_with_options(
        self,
        tmp_req: main_models.ListActionPlansRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListActionPlansResponse:
        tmp_req.validate()
        request = main_models.ListActionPlansShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.action_plan_ids):
            request.action_plan_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.action_plan_ids, 'ActionPlanIds', 'json')
        query = {}
        if not DaraCore.is_null(request.action_plan_ids_shrink):
            query['ActionPlanIds'] = request.action_plan_ids_shrink
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListActionPlans',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListActionPlansResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_action_plans_with_options_async(
        self,
        tmp_req: main_models.ListActionPlansRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListActionPlansResponse:
        tmp_req.validate()
        request = main_models.ListActionPlansShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.action_plan_ids):
            request.action_plan_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.action_plan_ids, 'ActionPlanIds', 'json')
        query = {}
        if not DaraCore.is_null(request.action_plan_ids_shrink):
            query['ActionPlanIds'] = request.action_plan_ids_shrink
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListActionPlans',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListActionPlansResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_action_plans(
        self,
        request: main_models.ListActionPlansRequest,
    ) -> main_models.ListActionPlansResponse:
        runtime = RuntimeOptions()
        return self.list_action_plans_with_options(request, runtime)

    async def list_action_plans_async(
        self,
        request: main_models.ListActionPlansRequest,
    ) -> main_models.ListActionPlansResponse:
        runtime = RuntimeOptions()
        return await self.list_action_plans_with_options_async(request, runtime)

    def list_executor_events_with_options(
        self,
        tmp_req: main_models.ListExecutorEventsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListExecutorEventsResponse:
        tmp_req.validate()
        request = main_models.ListExecutorEventsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExecutorEvents',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExecutorEventsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_executor_events_with_options_async(
        self,
        tmp_req: main_models.ListExecutorEventsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListExecutorEventsResponse:
        tmp_req.validate()
        request = main_models.ListExecutorEventsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExecutorEvents',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExecutorEventsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_executor_events(
        self,
        request: main_models.ListExecutorEventsRequest,
    ) -> main_models.ListExecutorEventsResponse:
        runtime = RuntimeOptions()
        return self.list_executor_events_with_options(request, runtime)

    async def list_executor_events_async(
        self,
        request: main_models.ListExecutorEventsRequest,
    ) -> main_models.ListExecutorEventsResponse:
        runtime = RuntimeOptions()
        return await self.list_executor_events_with_options_async(request, runtime)

    def list_executors_with_options(
        self,
        tmp_req: main_models.ListExecutorsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListExecutorsResponse:
        tmp_req.validate()
        request = main_models.ListExecutorsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExecutors',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExecutorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_executors_with_options_async(
        self,
        tmp_req: main_models.ListExecutorsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListExecutorsResponse:
        tmp_req.validate()
        request = main_models.ListExecutorsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExecutors',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExecutorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_executors(
        self,
        request: main_models.ListExecutorsRequest,
    ) -> main_models.ListExecutorsResponse:
        runtime = RuntimeOptions()
        return self.list_executors_with_options(request, runtime)

    async def list_executors_async(
        self,
        request: main_models.ListExecutorsRequest,
    ) -> main_models.ListExecutorsResponse:
        runtime = RuntimeOptions()
        return await self.list_executors_with_options_async(request, runtime)

    def list_firewall_policies_with_options(
        self,
        tmp_req: main_models.ListFirewallPoliciesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFirewallPoliciesResponse:
        tmp_req.validate()
        request = main_models.ListFirewallPoliciesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFirewallPolicies',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFirewallPoliciesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_firewall_policies_with_options_async(
        self,
        tmp_req: main_models.ListFirewallPoliciesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFirewallPoliciesResponse:
        tmp_req.validate()
        request = main_models.ListFirewallPoliciesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFirewallPolicies',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFirewallPoliciesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_firewall_policies(
        self,
        request: main_models.ListFirewallPoliciesRequest,
    ) -> main_models.ListFirewallPoliciesResponse:
        runtime = RuntimeOptions()
        return self.list_firewall_policies_with_options(request, runtime)

    async def list_firewall_policies_async(
        self,
        request: main_models.ListFirewallPoliciesRequest,
    ) -> main_models.ListFirewallPoliciesResponse:
        runtime = RuntimeOptions()
        return await self.list_firewall_policies_with_options_async(request, runtime)

    def list_images_with_options(
        self,
        tmp_req: main_models.ListImagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImagesResponse:
        tmp_req.validate()
        request = main_models.ListImagesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_ids):
            request.image_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_ids, 'ImageIds', 'json')
        if not DaraCore.is_null(tmp_req.image_names):
            request.image_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_names, 'ImageNames', 'json')
        query = {}
        if not DaraCore.is_null(request.image_category):
            query['ImageCategory'] = request.image_category
        if not DaraCore.is_null(request.image_ids_shrink):
            query['ImageIds'] = request.image_ids_shrink
        if not DaraCore.is_null(request.image_names_shrink):
            query['ImageNames'] = request.image_names_shrink
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListImages',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_images_with_options_async(
        self,
        tmp_req: main_models.ListImagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImagesResponse:
        tmp_req.validate()
        request = main_models.ListImagesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_ids):
            request.image_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_ids, 'ImageIds', 'json')
        if not DaraCore.is_null(tmp_req.image_names):
            request.image_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_names, 'ImageNames', 'json')
        query = {}
        if not DaraCore.is_null(request.image_category):
            query['ImageCategory'] = request.image_category
        if not DaraCore.is_null(request.image_ids_shrink):
            query['ImageIds'] = request.image_ids_shrink
        if not DaraCore.is_null(request.image_names_shrink):
            query['ImageNames'] = request.image_names_shrink
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListImages',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_images(
        self,
        request: main_models.ListImagesRequest,
    ) -> main_models.ListImagesResponse:
        runtime = RuntimeOptions()
        return self.list_images_with_options(request, runtime)

    async def list_images_async(
        self,
        request: main_models.ListImagesRequest,
    ) -> main_models.ListImagesResponse:
        runtime = RuntimeOptions()
        return await self.list_images_with_options_async(request, runtime)

    def list_job_executors_with_options(
        self,
        request: main_models.ListJobExecutorsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListJobExecutorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobExecutors',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobExecutorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_executors_with_options_async(
        self,
        request: main_models.ListJobExecutorsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListJobExecutorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobExecutors',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobExecutorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_executors(
        self,
        request: main_models.ListJobExecutorsRequest,
    ) -> main_models.ListJobExecutorsResponse:
        runtime = RuntimeOptions()
        return self.list_job_executors_with_options(request, runtime)

    async def list_job_executors_async(
        self,
        request: main_models.ListJobExecutorsRequest,
    ) -> main_models.ListJobExecutorsResponse:
        runtime = RuntimeOptions()
        return await self.list_job_executors_with_options_async(request, runtime)

    def list_job_templates_with_options(
        self,
        request: main_models.ListJobTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListJobTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobTemplates',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_templates_with_options_async(
        self,
        request: main_models.ListJobTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListJobTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobTemplates',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_templates(
        self,
        request: main_models.ListJobTemplatesRequest,
    ) -> main_models.ListJobTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_job_templates_with_options(request, runtime)

    async def list_job_templates_async(
        self,
        request: main_models.ListJobTemplatesRequest,
    ) -> main_models.ListJobTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_job_templates_with_options_async(request, runtime)

    def list_jobs_with_options(
        self,
        tmp_req: main_models.ListJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListJobsResponse:
        tmp_req.validate()
        request = main_models.ListJobsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        if not DaraCore.is_null(tmp_req.sort_by):
            request.sort_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort_by, 'SortBy', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_by_shrink):
            query['SortBy'] = request.sort_by_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobs',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_jobs_with_options_async(
        self,
        tmp_req: main_models.ListJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListJobsResponse:
        tmp_req.validate()
        request = main_models.ListJobsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        if not DaraCore.is_null(tmp_req.sort_by):
            request.sort_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort_by, 'SortBy', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_by_shrink):
            query['SortBy'] = request.sort_by_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobs',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_jobs(
        self,
        request: main_models.ListJobsRequest,
    ) -> main_models.ListJobsResponse:
        runtime = RuntimeOptions()
        return self.list_jobs_with_options(request, runtime)

    async def list_jobs_async(
        self,
        request: main_models.ListJobsRequest,
    ) -> main_models.ListJobsResponse:
        runtime = RuntimeOptions()
        return await self.list_jobs_with_options_async(request, runtime)

    def list_pools_with_options(
        self,
        tmp_req: main_models.ListPoolsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPoolsResponse:
        tmp_req.validate()
        request = main_models.ListPoolsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPools',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPoolsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_pools_with_options_async(
        self,
        tmp_req: main_models.ListPoolsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPoolsResponse:
        tmp_req.validate()
        request = main_models.ListPoolsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPools',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPoolsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_pools(
        self,
        request: main_models.ListPoolsRequest,
    ) -> main_models.ListPoolsResponse:
        runtime = RuntimeOptions()
        return self.list_pools_with_options(request, runtime)

    async def list_pools_async(
        self,
        request: main_models.ListPoolsRequest,
    ) -> main_models.ListPoolsResponse:
        runtime = RuntimeOptions()
        return await self.list_pools_with_options_async(request, runtime)

    def list_scheduling_policies_with_options(
        self,
        request: main_models.ListSchedulingPoliciesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSchedulingPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSchedulingPolicies',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSchedulingPoliciesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_scheduling_policies_with_options_async(
        self,
        request: main_models.ListSchedulingPoliciesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSchedulingPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSchedulingPolicies',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSchedulingPoliciesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_scheduling_policies(
        self,
        request: main_models.ListSchedulingPoliciesRequest,
    ) -> main_models.ListSchedulingPoliciesResponse:
        runtime = RuntimeOptions()
        return self.list_scheduling_policies_with_options(request, runtime)

    async def list_scheduling_policies_async(
        self,
        request: main_models.ListSchedulingPoliciesRequest,
    ) -> main_models.ListSchedulingPoliciesResponse:
        runtime = RuntimeOptions()
        return await self.list_scheduling_policies_with_options_async(request, runtime)

    def list_tag_resources_with_options(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_result):
            query['MaxResult'] = request.max_result
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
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
            version = '2023-07-01',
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
        if not DaraCore.is_null(request.max_result):
            query['MaxResult'] = request.max_result
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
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
            version = '2023-07-01',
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

    def list_vpc_connections_with_options(
        self,
        tmp_req: main_models.ListVpcConnectionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVpcConnectionsResponse:
        tmp_req.validate()
        request = main_models.ListVpcConnectionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVpcConnections',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVpcConnectionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_vpc_connections_with_options_async(
        self,
        tmp_req: main_models.ListVpcConnectionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVpcConnectionsResponse:
        tmp_req.validate()
        request = main_models.ListVpcConnectionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'Filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['Filter'] = request.filter_shrink
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVpcConnections',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVpcConnectionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_vpc_connections(
        self,
        request: main_models.ListVpcConnectionsRequest,
    ) -> main_models.ListVpcConnectionsResponse:
        runtime = RuntimeOptions()
        return self.list_vpc_connections_with_options(request, runtime)

    async def list_vpc_connections_async(
        self,
        request: main_models.ListVpcConnectionsRequest,
    ) -> main_models.ListVpcConnectionsResponse:
        runtime = RuntimeOptions()
        return await self.list_vpc_connections_with_options_async(request, runtime)

    def remove_image_with_options(
        self,
        request: main_models.RemoveImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_id):
            query['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveImage',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_image_with_options_async(
        self,
        request: main_models.RemoveImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_id):
            query['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_type):
            query['ImageType'] = request.image_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveImage',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_image(
        self,
        request: main_models.RemoveImageRequest,
    ) -> main_models.RemoveImageResponse:
        runtime = RuntimeOptions()
        return self.remove_image_with_options(request, runtime)

    async def remove_image_async(
        self,
        request: main_models.RemoveImageRequest,
    ) -> main_models.RemoveImageResponse:
        runtime = RuntimeOptions()
        return await self.remove_image_with_options_async(request, runtime)

    def synchronize_app_with_options(
        self,
        tmp_req: main_models.SynchronizeAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SynchronizeAppResponse:
        tmp_req.validate()
        request = main_models.SynchronizeAppShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.target_region_ids):
            request.target_region_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.target_region_ids, 'TargetRegionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.target_region_ids_shrink):
            query['TargetRegionIds'] = request.target_region_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SynchronizeApp',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SynchronizeAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def synchronize_app_with_options_async(
        self,
        tmp_req: main_models.SynchronizeAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SynchronizeAppResponse:
        tmp_req.validate()
        request = main_models.SynchronizeAppShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.target_region_ids):
            request.target_region_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.target_region_ids, 'TargetRegionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.target_region_ids_shrink):
            query['TargetRegionIds'] = request.target_region_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SynchronizeApp',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SynchronizeAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def synchronize_app(
        self,
        request: main_models.SynchronizeAppRequest,
    ) -> main_models.SynchronizeAppResponse:
        runtime = RuntimeOptions()
        return self.synchronize_app_with_options(request, runtime)

    async def synchronize_app_async(
        self,
        request: main_models.SynchronizeAppRequest,
    ) -> main_models.SynchronizeAppResponse:
        runtime = RuntimeOptions()
        return await self.synchronize_app_with_options_async(request, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        query = {}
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
            version = '2023-07-01',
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
            version = '2023-07-01',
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

    def un_tag_resources_with_options(
        self,
        request: main_models.UnTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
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
            action = 'UnTagResources',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnTagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def un_tag_resources_with_options_async(
        self,
        request: main_models.UnTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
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
            action = 'UnTagResources',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnTagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def un_tag_resources(
        self,
        request: main_models.UnTagResourcesRequest,
    ) -> main_models.UnTagResourcesResponse:
        runtime = RuntimeOptions()
        return self.un_tag_resources_with_options(request, runtime)

    async def un_tag_resources_async(
        self,
        request: main_models.UnTagResourcesRequest,
    ) -> main_models.UnTagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.un_tag_resources_with_options_async(request, runtime)

    def update_action_plan_with_options(
        self,
        request: main_models.UpdateActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateActionPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        if not DaraCore.is_null(request.desired_capacity):
            query['DesiredCapacity'] = request.desired_capacity
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.interval_minutes):
            query['IntervalMinutes'] = request.interval_minutes
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateActionPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_action_plan_with_options_async(
        self,
        request: main_models.UpdateActionPlanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateActionPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_plan_id):
            query['ActionPlanId'] = request.action_plan_id
        if not DaraCore.is_null(request.desired_capacity):
            query['DesiredCapacity'] = request.desired_capacity
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.interval_minutes):
            query['IntervalMinutes'] = request.interval_minutes
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateActionPlan',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateActionPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_action_plan(
        self,
        request: main_models.UpdateActionPlanRequest,
    ) -> main_models.UpdateActionPlanResponse:
        runtime = RuntimeOptions()
        return self.update_action_plan_with_options(request, runtime)

    async def update_action_plan_async(
        self,
        request: main_models.UpdateActionPlanRequest,
    ) -> main_models.UpdateActionPlanResponse:
        runtime = RuntimeOptions()
        return await self.update_action_plan_with_options_async(request, runtime)

    def update_firewall_policy_with_options(
        self,
        tmp_req: main_models.UpdateFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateFirewallPolicyResponse:
        tmp_req.validate()
        request = main_models.UpdateFirewallPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.firewall_rules):
            request.firewall_rules_shrink = Utils.array_to_string_with_specified_style(tmp_req.firewall_rules, 'FirewallRules', 'json')
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.firewall_policy_id):
            query['FirewallPolicyId'] = request.firewall_policy_id
        if not DaraCore.is_null(request.firewall_rules_shrink):
            query['FirewallRules'] = request.firewall_rules_shrink
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateFirewallPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_firewall_policy_with_options_async(
        self,
        tmp_req: main_models.UpdateFirewallPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateFirewallPolicyResponse:
        tmp_req.validate()
        request = main_models.UpdateFirewallPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.firewall_rules):
            request.firewall_rules_shrink = Utils.array_to_string_with_specified_style(tmp_req.firewall_rules, 'FirewallRules', 'json')
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.firewall_policy_id):
            query['FirewallPolicyId'] = request.firewall_policy_id
        if not DaraCore.is_null(request.firewall_rules_shrink):
            query['FirewallRules'] = request.firewall_rules_shrink
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateFirewallPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateFirewallPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_firewall_policy(
        self,
        request: main_models.UpdateFirewallPolicyRequest,
    ) -> main_models.UpdateFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return self.update_firewall_policy_with_options(request, runtime)

    async def update_firewall_policy_async(
        self,
        request: main_models.UpdateFirewallPolicyRequest,
    ) -> main_models.UpdateFirewallPolicyResponse:
        runtime = RuntimeOptions()
        return await self.update_firewall_policy_with_options_async(request, runtime)

    def update_job_record_duration_with_options(
        self,
        request: main_models.UpdateJobRecordDurationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateJobRecordDurationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_record_duration):
            query['JobRecordDuration'] = request.job_record_duration
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateJobRecordDuration',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateJobRecordDurationResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_job_record_duration_with_options_async(
        self,
        request: main_models.UpdateJobRecordDurationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateJobRecordDurationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_record_duration):
            query['JobRecordDuration'] = request.job_record_duration
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateJobRecordDuration',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateJobRecordDurationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_job_record_duration(
        self,
        request: main_models.UpdateJobRecordDurationRequest,
    ) -> main_models.UpdateJobRecordDurationResponse:
        runtime = RuntimeOptions()
        return self.update_job_record_duration_with_options(request, runtime)

    async def update_job_record_duration_async(
        self,
        request: main_models.UpdateJobRecordDurationRequest,
    ) -> main_models.UpdateJobRecordDurationResponse:
        runtime = RuntimeOptions()
        return await self.update_job_record_duration_with_options_async(request, runtime)

    def update_job_template_with_options(
        self,
        tmp_req: main_models.UpdateJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateJobTemplateResponse:
        tmp_req.validate()
        request = main_models.UpdateJobTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_template_config):
            request.job_template_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_template_config, 'JobTemplateConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.job_template_config_shrink):
            query['JobTemplateConfig'] = request.job_template_config_shrink
        if not DaraCore.is_null(request.job_template_description):
            query['JobTemplateDescription'] = request.job_template_description
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        if not DaraCore.is_null(request.job_template_name):
            query['JobTemplateName'] = request.job_template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateJobTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_job_template_with_options_async(
        self,
        tmp_req: main_models.UpdateJobTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateJobTemplateResponse:
        tmp_req.validate()
        request = main_models.UpdateJobTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_template_config):
            request.job_template_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_template_config, 'JobTemplateConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.job_template_config_shrink):
            query['JobTemplateConfig'] = request.job_template_config_shrink
        if not DaraCore.is_null(request.job_template_description):
            query['JobTemplateDescription'] = request.job_template_description
        if not DaraCore.is_null(request.job_template_id):
            query['JobTemplateId'] = request.job_template_id
        if not DaraCore.is_null(request.job_template_name):
            query['JobTemplateName'] = request.job_template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateJobTemplate',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateJobTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_job_template(
        self,
        request: main_models.UpdateJobTemplateRequest,
    ) -> main_models.UpdateJobTemplateResponse:
        runtime = RuntimeOptions()
        return self.update_job_template_with_options(request, runtime)

    async def update_job_template_async(
        self,
        request: main_models.UpdateJobTemplateRequest,
    ) -> main_models.UpdateJobTemplateResponse:
        runtime = RuntimeOptions()
        return await self.update_job_template_with_options_async(request, runtime)

    def update_pool_with_options(
        self,
        tmp_req: main_models.UpdatePoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePoolResponse:
        tmp_req.validate()
        request = main_models.UpdatePoolShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_limits):
            request.resource_limits_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_limits, 'ResourceLimits', 'json')
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        if not DaraCore.is_null(request.priority):
            query['Priority'] = request.priority
        if not DaraCore.is_null(request.resource_limits_shrink):
            query['ResourceLimits'] = request.resource_limits_shrink
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_pool_with_options_async(
        self,
        tmp_req: main_models.UpdatePoolRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePoolResponse:
        tmp_req.validate()
        request = main_models.UpdatePoolShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_limits):
            request.resource_limits_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_limits, 'ResourceLimits', 'json')
        query = {}
        if not DaraCore.is_null(request.pool_name):
            query['PoolName'] = request.pool_name
        if not DaraCore.is_null(request.priority):
            query['Priority'] = request.priority
        if not DaraCore.is_null(request.resource_limits_shrink):
            query['ResourceLimits'] = request.resource_limits_shrink
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePool',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_pool(
        self,
        request: main_models.UpdatePoolRequest,
    ) -> main_models.UpdatePoolResponse:
        runtime = RuntimeOptions()
        return self.update_pool_with_options(request, runtime)

    async def update_pool_async(
        self,
        request: main_models.UpdatePoolRequest,
    ) -> main_models.UpdatePoolResponse:
        runtime = RuntimeOptions()
        return await self.update_pool_with_options_async(request, runtime)

    def update_scheduling_policy_with_options(
        self,
        request: main_models.UpdateSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allocation_policy):
            query['AllocationPolicy'] = request.allocation_policy
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        if not DaraCore.is_null(request.time_out):
            query['TimeOut'] = request.time_out
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSchedulingPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_scheduling_policy_with_options_async(
        self,
        request: main_models.UpdateSchedulingPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSchedulingPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allocation_policy):
            query['AllocationPolicy'] = request.allocation_policy
        if not DaraCore.is_null(request.scheduling_policy_id):
            query['SchedulingPolicyId'] = request.scheduling_policy_id
        if not DaraCore.is_null(request.time_out):
            query['TimeOut'] = request.time_out
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSchedulingPolicy',
            version = '2023-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSchedulingPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_scheduling_policy(
        self,
        request: main_models.UpdateSchedulingPolicyRequest,
    ) -> main_models.UpdateSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return self.update_scheduling_policy_with_options(request, runtime)

    async def update_scheduling_policy_async(
        self,
        request: main_models.UpdateSchedulingPolicyRequest,
    ) -> main_models.UpdateSchedulingPolicyResponse:
        runtime = RuntimeOptions()
        return await self.update_scheduling_policy_with_options_async(request, runtime)
