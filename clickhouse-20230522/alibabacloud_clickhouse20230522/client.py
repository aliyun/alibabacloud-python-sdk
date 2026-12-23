# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_clickhouse20230522 import models as main_models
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
        self._product_id = 'clickhouse'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'ap-northeast-2-pop': 'clickhouse.aliyuncs.com',
            'ap-southeast-1': 'clickhouse.aliyuncs.com',
            'cn-beijing': 'clickhouse.aliyuncs.com',
            'cn-beijing-finance-1': 'clickhouse.aliyuncs.com',
            'cn-beijing-finance-pop': 'clickhouse.aliyuncs.com',
            'cn-beijing-gov-1': 'clickhouse.aliyuncs.com',
            'cn-beijing-nu16-b01': 'clickhouse.aliyuncs.com',
            'cn-edge-1': 'clickhouse.aliyuncs.com',
            'cn-fujian': 'clickhouse.aliyuncs.com',
            'cn-haidian-cm12-c01': 'clickhouse.aliyuncs.com',
            'cn-hangzhou': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-bj-b01': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-finance': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-internal-prod-1': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-internal-test-1': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-internal-test-2': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-internal-test-3': 'clickhouse.aliyuncs.com',
            'cn-hangzhou-test-306': 'clickhouse.aliyuncs.com',
            'cn-hongkong': 'clickhouse.aliyuncs.com',
            'cn-hongkong-finance-pop': 'clickhouse.aliyuncs.com',
            'cn-north-2-gov-1': 'clickhouse.aliyuncs.com',
            'cn-qingdao': 'clickhouse.aliyuncs.com',
            'cn-qingdao-nebula': 'clickhouse.aliyuncs.com',
            'cn-shanghai': 'clickhouse.aliyuncs.com',
            'cn-shanghai-et15-b01': 'clickhouse.aliyuncs.com',
            'cn-shanghai-et2-b01': 'clickhouse.aliyuncs.com',
            'cn-shanghai-finance-1': 'clickhouse.aliyuncs.com',
            'cn-shanghai-inner': 'clickhouse.aliyuncs.com',
            'cn-shanghai-internal-test-1': 'clickhouse.aliyuncs.com',
            'cn-shenzhen': 'clickhouse.aliyuncs.com',
            'cn-shenzhen-finance-1': 'clickhouse.aliyuncs.com',
            'cn-shenzhen-inner': 'clickhouse.aliyuncs.com',
            'cn-shenzhen-st4-d01': 'clickhouse.aliyuncs.com',
            'cn-shenzhen-su18-b01': 'clickhouse.aliyuncs.com',
            'cn-wuhan': 'clickhouse.aliyuncs.com',
            'cn-yushanfang': 'clickhouse.aliyuncs.com',
            'cn-zhangbei-na61-b01': 'clickhouse.aliyuncs.com',
            'cn-zhangjiakou-na62-a01': 'clickhouse.aliyuncs.com',
            'cn-zhengzhou-nebula-1': 'clickhouse.aliyuncs.com',
            'eu-west-1-oxs': 'clickhouse.aliyuncs.com',
            'me-east-1': 'clickhouse.aliyuncs.com',
            'rus-west-1-pop': 'clickhouse.aliyuncs.com',
            'us-east-1': 'clickhouse.aliyuncs.com',
            'us-west-1': 'clickhouse.aliyuncs.com',
            'ap-southeast-3': 'clickhouse.aliyuncs.com',
            'ap-southeast-7': 'clickhouse.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('clickhouse', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def attach_whitelist_template_to_instance_with_options(
        self,
        request: main_models.AttachWhitelistTemplateToInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AttachWhitelistTemplateToInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AttachWhitelistTemplateToInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AttachWhitelistTemplateToInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def attach_whitelist_template_to_instance_with_options_async(
        self,
        request: main_models.AttachWhitelistTemplateToInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AttachWhitelistTemplateToInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AttachWhitelistTemplateToInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AttachWhitelistTemplateToInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def attach_whitelist_template_to_instance(
        self,
        request: main_models.AttachWhitelistTemplateToInstanceRequest,
    ) -> main_models.AttachWhitelistTemplateToInstanceResponse:
        runtime = RuntimeOptions()
        return self.attach_whitelist_template_to_instance_with_options(request, runtime)

    async def attach_whitelist_template_to_instance_async(
        self,
        request: main_models.AttachWhitelistTemplateToInstanceRequest,
    ) -> main_models.AttachWhitelistTemplateToInstanceResponse:
        runtime = RuntimeOptions()
        return await self.attach_whitelist_template_to_instance_with_options_async(request, runtime)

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
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2023-05-22',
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
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2023-05-22',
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

    def create_account_with_options(
        self,
        tmp_req: main_models.CreateAccountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAccountResponse:
        tmp_req.validate()
        request = main_models.CreateAccountShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.dml_auth_setting):
            request.dml_auth_setting_shrink = Utils.array_to_string_with_specified_style(tmp_req.dml_auth_setting, 'DmlAuthSetting', 'json')
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.account_type):
            query['AccountType'] = request.account_type
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.dml_auth_setting_shrink):
            query['DmlAuthSetting'] = request.dml_auth_setting_shrink
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAccount',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAccountResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_account_with_options_async(
        self,
        tmp_req: main_models.CreateAccountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAccountResponse:
        tmp_req.validate()
        request = main_models.CreateAccountShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.dml_auth_setting):
            request.dml_auth_setting_shrink = Utils.array_to_string_with_specified_style(tmp_req.dml_auth_setting, 'DmlAuthSetting', 'json')
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.account_type):
            query['AccountType'] = request.account_type
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.dml_auth_setting_shrink):
            query['DmlAuthSetting'] = request.dml_auth_setting_shrink
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAccount',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAccountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_account(
        self,
        request: main_models.CreateAccountRequest,
    ) -> main_models.CreateAccountResponse:
        runtime = RuntimeOptions()
        return self.create_account_with_options(request, runtime)

    async def create_account_async(
        self,
        request: main_models.CreateAccountRequest,
    ) -> main_models.CreateAccountResponse:
        runtime = RuntimeOptions()
        return await self.create_account_with_options_async(request, runtime)

    def create_backup_policy_with_options(
        self,
        request: main_models.CreateBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_retention_period):
            query['BackupRetentionPeriod'] = request.backup_retention_period
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.preferred_backup_period):
            query['PreferredBackupPeriod'] = request.preferred_backup_period
        if not DaraCore.is_null(request.preferred_backup_time):
            query['PreferredBackupTime'] = request.preferred_backup_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateBackupPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_backup_policy_with_options_async(
        self,
        request: main_models.CreateBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_retention_period):
            query['BackupRetentionPeriod'] = request.backup_retention_period
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.preferred_backup_period):
            query['PreferredBackupPeriod'] = request.preferred_backup_period
        if not DaraCore.is_null(request.preferred_backup_time):
            query['PreferredBackupTime'] = request.preferred_backup_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateBackupPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_backup_policy(
        self,
        request: main_models.CreateBackupPolicyRequest,
    ) -> main_models.CreateBackupPolicyResponse:
        runtime = RuntimeOptions()
        return self.create_backup_policy_with_options(request, runtime)

    async def create_backup_policy_async(
        self,
        request: main_models.CreateBackupPolicyRequest,
    ) -> main_models.CreateBackupPolicyResponse:
        runtime = RuntimeOptions()
        return await self.create_backup_policy_with_options_async(request, runtime)

    def create_dbwith_options(
        self,
        request: main_models.CreateDBRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDBResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.comment):
            query['Comment'] = request.comment
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbname):
            query['DBName'] = request.dbname
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDB',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDBResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dbwith_options_async(
        self,
        request: main_models.CreateDBRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDBResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.comment):
            query['Comment'] = request.comment
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbname):
            query['DBName'] = request.dbname
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDB',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDBResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_db(
        self,
        request: main_models.CreateDBRequest,
    ) -> main_models.CreateDBResponse:
        runtime = RuntimeOptions()
        return self.create_dbwith_options(request, runtime)

    async def create_db_async(
        self,
        request: main_models.CreateDBRequest,
    ) -> main_models.CreateDBResponse:
        runtime = RuntimeOptions()
        return await self.create_dbwith_options_async(request, runtime)

    def create_dbinstance_with_options(
        self,
        tmp_req: main_models.CreateDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDBInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateDBInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.multi_zone):
            request.multi_zone_shrink = Utils.array_to_string_with_specified_style(tmp_req.multi_zone, 'MultiZone', 'json')
        query = {}
        if not DaraCore.is_null(request.backup_set_id):
            query['BackupSetId'] = request.backup_set_id
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.dbinstance_description):
            query['DBInstanceDescription'] = request.dbinstance_description
        if not DaraCore.is_null(request.dbtime_zone):
            query['DBTimeZone'] = request.dbtime_zone
        if not DaraCore.is_null(request.deploy_schema):
            query['DeploySchema'] = request.deploy_schema
        if not DaraCore.is_null(request.engine):
            query['Engine'] = request.engine
        if not DaraCore.is_null(request.engine_version):
            query['EngineVersion'] = request.engine_version
        if not DaraCore.is_null(request.multi_zone_shrink):
            query['MultiZone'] = request.multi_zone_shrink
        if not DaraCore.is_null(request.node_count):
            query['NodeCount'] = request.node_count
        if not DaraCore.is_null(request.node_scale_max):
            query['NodeScaleMax'] = request.node_scale_max
        if not DaraCore.is_null(request.node_scale_min):
            query['NodeScaleMin'] = request.node_scale_min
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.scale_max):
            query['ScaleMax'] = request.scale_max
        if not DaraCore.is_null(request.scale_min):
            query['ScaleMin'] = request.scale_min
        if not DaraCore.is_null(request.source_dbinstance_id):
            query['SourceDBInstanceId'] = request.source_dbinstance_id
        if not DaraCore.is_null(request.storage_quota):
            query['StorageQuota'] = request.storage_quota
        if not DaraCore.is_null(request.storage_type):
            query['StorageType'] = request.storage_type
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        if not DaraCore.is_null(request.vswitch_id):
            query['VswitchId'] = request.vswitch_id
        if not DaraCore.is_null(request.zone_id):
            query['ZoneId'] = request.zone_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDBInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dbinstance_with_options_async(
        self,
        tmp_req: main_models.CreateDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDBInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateDBInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.multi_zone):
            request.multi_zone_shrink = Utils.array_to_string_with_specified_style(tmp_req.multi_zone, 'MultiZone', 'json')
        query = {}
        if not DaraCore.is_null(request.backup_set_id):
            query['BackupSetId'] = request.backup_set_id
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.dbinstance_description):
            query['DBInstanceDescription'] = request.dbinstance_description
        if not DaraCore.is_null(request.dbtime_zone):
            query['DBTimeZone'] = request.dbtime_zone
        if not DaraCore.is_null(request.deploy_schema):
            query['DeploySchema'] = request.deploy_schema
        if not DaraCore.is_null(request.engine):
            query['Engine'] = request.engine
        if not DaraCore.is_null(request.engine_version):
            query['EngineVersion'] = request.engine_version
        if not DaraCore.is_null(request.multi_zone_shrink):
            query['MultiZone'] = request.multi_zone_shrink
        if not DaraCore.is_null(request.node_count):
            query['NodeCount'] = request.node_count
        if not DaraCore.is_null(request.node_scale_max):
            query['NodeScaleMax'] = request.node_scale_max
        if not DaraCore.is_null(request.node_scale_min):
            query['NodeScaleMin'] = request.node_scale_min
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.scale_max):
            query['ScaleMax'] = request.scale_max
        if not DaraCore.is_null(request.scale_min):
            query['ScaleMin'] = request.scale_min
        if not DaraCore.is_null(request.source_dbinstance_id):
            query['SourceDBInstanceId'] = request.source_dbinstance_id
        if not DaraCore.is_null(request.storage_quota):
            query['StorageQuota'] = request.storage_quota
        if not DaraCore.is_null(request.storage_type):
            query['StorageType'] = request.storage_type
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.vpc_id):
            query['VpcId'] = request.vpc_id
        if not DaraCore.is_null(request.vswitch_id):
            query['VswitchId'] = request.vswitch_id
        if not DaraCore.is_null(request.zone_id):
            query['ZoneId'] = request.zone_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDBInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_dbinstance(
        self,
        request: main_models.CreateDBInstanceRequest,
    ) -> main_models.CreateDBInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_dbinstance_with_options(request, runtime)

    async def create_dbinstance_async(
        self,
        request: main_models.CreateDBInstanceRequest,
    ) -> main_models.CreateDBInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_dbinstance_with_options_async(request, runtime)

    def create_endpoint_with_options(
        self,
        request: main_models.CreateEndpointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateEndpointResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.connection_prefix):
            query['ConnectionPrefix'] = request.connection_prefix
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbinstance_net_type):
            query['DBInstanceNetType'] = request.dbinstance_net_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateEndpoint',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEndpointResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_endpoint_with_options_async(
        self,
        request: main_models.CreateEndpointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateEndpointResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.connection_prefix):
            query['ConnectionPrefix'] = request.connection_prefix
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbinstance_net_type):
            query['DBInstanceNetType'] = request.dbinstance_net_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateEndpoint',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEndpointResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_endpoint(
        self,
        request: main_models.CreateEndpointRequest,
    ) -> main_models.CreateEndpointResponse:
        runtime = RuntimeOptions()
        return self.create_endpoint_with_options(request, runtime)

    async def create_endpoint_async(
        self,
        request: main_models.CreateEndpointRequest,
    ) -> main_models.CreateEndpointResponse:
        runtime = RuntimeOptions()
        return await self.create_endpoint_with_options_async(request, runtime)

    def create_langfuse_instance_with_options(
        self,
        tmp_req: main_models.CreateLangfuseInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateLangfuseInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.multi_zone):
            request.multi_zone_shrink = Utils.array_to_string_with_specified_style(tmp_req.multi_zone, 'MultiZone', 'json')
        query = {}
        if not DaraCore.is_null(request.click_house_instance_id):
            query['ClickHouseInstanceId'] = request.click_house_instance_id
        if not DaraCore.is_null(request.click_house_instance_type):
            query['ClickHouseInstanceType'] = request.click_house_instance_type
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.multi_zone_shrink):
            query['MultiZone'] = request.multi_zone_shrink
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_langfuse_instance_with_options_async(
        self,
        tmp_req: main_models.CreateLangfuseInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateLangfuseInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.multi_zone):
            request.multi_zone_shrink = Utils.array_to_string_with_specified_style(tmp_req.multi_zone, 'MultiZone', 'json')
        query = {}
        if not DaraCore.is_null(request.click_house_instance_id):
            query['ClickHouseInstanceId'] = request.click_house_instance_id
        if not DaraCore.is_null(request.click_house_instance_type):
            query['ClickHouseInstanceType'] = request.click_house_instance_type
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.multi_zone_shrink):
            query['MultiZone'] = request.multi_zone_shrink
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_langfuse_instance(
        self,
        request: main_models.CreateLangfuseInstanceRequest,
    ) -> main_models.CreateLangfuseInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_langfuse_instance_with_options(request, runtime)

    async def create_langfuse_instance_async(
        self,
        request: main_models.CreateLangfuseInstanceRequest,
    ) -> main_models.CreateLangfuseInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_langfuse_instance_with_options_async(request, runtime)

    def create_langfuse_org_with_options(
        self,
        request: main_models.CreateLangfuseOrgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseOrgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_email):
            query['OwnerEmail'] = request.owner_email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseOrg',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseOrgResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_langfuse_org_with_options_async(
        self,
        request: main_models.CreateLangfuseOrgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseOrgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.owner_email):
            query['OwnerEmail'] = request.owner_email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseOrg',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseOrgResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_langfuse_org(
        self,
        request: main_models.CreateLangfuseOrgRequest,
    ) -> main_models.CreateLangfuseOrgResponse:
        runtime = RuntimeOptions()
        return self.create_langfuse_org_with_options(request, runtime)

    async def create_langfuse_org_async(
        self,
        request: main_models.CreateLangfuseOrgRequest,
    ) -> main_models.CreateLangfuseOrgResponse:
        runtime = RuntimeOptions()
        return await self.create_langfuse_org_with_options_async(request, runtime)

    def create_langfuse_org_member_with_options(
        self,
        request: main_models.CreateLangfuseOrgMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseOrgMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseOrgMember',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseOrgMemberResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_langfuse_org_member_with_options_async(
        self,
        request: main_models.CreateLangfuseOrgMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseOrgMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseOrgMember',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseOrgMemberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_langfuse_org_member(
        self,
        request: main_models.CreateLangfuseOrgMemberRequest,
    ) -> main_models.CreateLangfuseOrgMemberResponse:
        runtime = RuntimeOptions()
        return self.create_langfuse_org_member_with_options(request, runtime)

    async def create_langfuse_org_member_async(
        self,
        request: main_models.CreateLangfuseOrgMemberRequest,
    ) -> main_models.CreateLangfuseOrgMemberResponse:
        runtime = RuntimeOptions()
        return await self.create_langfuse_org_member_with_options_async(request, runtime)

    def create_langfuse_project_with_options(
        self,
        request: main_models.CreateLangfuseProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseProject',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_langfuse_project_with_options_async(
        self,
        request: main_models.CreateLangfuseProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseProject',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_langfuse_project(
        self,
        request: main_models.CreateLangfuseProjectRequest,
    ) -> main_models.CreateLangfuseProjectResponse:
        runtime = RuntimeOptions()
        return self.create_langfuse_project_with_options(request, runtime)

    async def create_langfuse_project_async(
        self,
        request: main_models.CreateLangfuseProjectRequest,
    ) -> main_models.CreateLangfuseProjectResponse:
        runtime = RuntimeOptions()
        return await self.create_langfuse_project_with_options_async(request, runtime)

    def create_langfuse_user_with_options(
        self,
        request: main_models.CreateLangfuseUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allow_org_creation):
            query['AllowOrgCreation'] = request.allow_org_creation
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.org_role):
            query['OrgRole'] = request.org_role
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseUser',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_langfuse_user_with_options_async(
        self,
        request: main_models.CreateLangfuseUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLangfuseUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allow_org_creation):
            query['AllowOrgCreation'] = request.allow_org_creation
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.org_role):
            query['OrgRole'] = request.org_role
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateLangfuseUser',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLangfuseUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_langfuse_user(
        self,
        request: main_models.CreateLangfuseUserRequest,
    ) -> main_models.CreateLangfuseUserResponse:
        runtime = RuntimeOptions()
        return self.create_langfuse_user_with_options(request, runtime)

    async def create_langfuse_user_async(
        self,
        request: main_models.CreateLangfuseUserRequest,
    ) -> main_models.CreateLangfuseUserResponse:
        runtime = RuntimeOptions()
        return await self.create_langfuse_user_with_options_async(request, runtime)

    def create_whitelist_template_with_options(
        self,
        request: main_models.CreateWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        body = {}
        if not DaraCore.is_null(request.security_iplist):
            body['SecurityIPList'] = request.security_iplist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWhitelistTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_whitelist_template_with_options_async(
        self,
        request: main_models.CreateWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        body = {}
        if not DaraCore.is_null(request.security_iplist):
            body['SecurityIPList'] = request.security_iplist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWhitelistTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_whitelist_template(
        self,
        request: main_models.CreateWhitelistTemplateRequest,
    ) -> main_models.CreateWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return self.create_whitelist_template_with_options(request, runtime)

    async def create_whitelist_template_async(
        self,
        request: main_models.CreateWhitelistTemplateRequest,
    ) -> main_models.CreateWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return await self.create_whitelist_template_with_options_async(request, runtime)

    def delete_account_with_options(
        self,
        request: main_models.DeleteAccountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAccountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAccount',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAccountResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_account_with_options_async(
        self,
        request: main_models.DeleteAccountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAccountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAccount',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAccountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_account(
        self,
        request: main_models.DeleteAccountRequest,
    ) -> main_models.DeleteAccountResponse:
        runtime = RuntimeOptions()
        return self.delete_account_with_options(request, runtime)

    async def delete_account_async(
        self,
        request: main_models.DeleteAccountRequest,
    ) -> main_models.DeleteAccountResponse:
        runtime = RuntimeOptions()
        return await self.delete_account_with_options_async(request, runtime)

    def delete_backup_policy_with_options(
        self,
        request: main_models.DeleteBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteBackupPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_backup_policy_with_options_async(
        self,
        request: main_models.DeleteBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteBackupPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_backup_policy(
        self,
        request: main_models.DeleteBackupPolicyRequest,
    ) -> main_models.DeleteBackupPolicyResponse:
        runtime = RuntimeOptions()
        return self.delete_backup_policy_with_options(request, runtime)

    async def delete_backup_policy_async(
        self,
        request: main_models.DeleteBackupPolicyRequest,
    ) -> main_models.DeleteBackupPolicyResponse:
        runtime = RuntimeOptions()
        return await self.delete_backup_policy_with_options_async(request, runtime)

    def delete_dbwith_options(
        self,
        request: main_models.DeleteDBRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDBResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbname):
            query['DBName'] = request.dbname
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDB',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDBResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_dbwith_options_async(
        self,
        request: main_models.DeleteDBRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDBResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbname):
            query['DBName'] = request.dbname
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDB',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDBResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_db(
        self,
        request: main_models.DeleteDBRequest,
    ) -> main_models.DeleteDBResponse:
        runtime = RuntimeOptions()
        return self.delete_dbwith_options(request, runtime)

    async def delete_db_async(
        self,
        request: main_models.DeleteDBRequest,
    ) -> main_models.DeleteDBResponse:
        runtime = RuntimeOptions()
        return await self.delete_dbwith_options_async(request, runtime)

    def delete_dbinstance_with_options(
        self,
        request: main_models.DeleteDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDBInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_dbinstance_with_options_async(
        self,
        request: main_models.DeleteDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDBInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_dbinstance(
        self,
        request: main_models.DeleteDBInstanceRequest,
    ) -> main_models.DeleteDBInstanceResponse:
        runtime = RuntimeOptions()
        return self.delete_dbinstance_with_options(request, runtime)

    async def delete_dbinstance_async(
        self,
        request: main_models.DeleteDBInstanceRequest,
    ) -> main_models.DeleteDBInstanceResponse:
        runtime = RuntimeOptions()
        return await self.delete_dbinstance_with_options_async(request, runtime)

    def delete_endpoint_with_options(
        self,
        request: main_models.DeleteEndpointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEndpointResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.connection_string):
            query['ConnectionString'] = request.connection_string
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbinstance_net_type):
            query['DBInstanceNetType'] = request.dbinstance_net_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteEndpoint',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEndpointResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_endpoint_with_options_async(
        self,
        request: main_models.DeleteEndpointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEndpointResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.connection_string):
            query['ConnectionString'] = request.connection_string
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbinstance_net_type):
            query['DBInstanceNetType'] = request.dbinstance_net_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteEndpoint',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEndpointResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_endpoint(
        self,
        request: main_models.DeleteEndpointRequest,
    ) -> main_models.DeleteEndpointResponse:
        runtime = RuntimeOptions()
        return self.delete_endpoint_with_options(request, runtime)

    async def delete_endpoint_async(
        self,
        request: main_models.DeleteEndpointRequest,
    ) -> main_models.DeleteEndpointResponse:
        runtime = RuntimeOptions()
        return await self.delete_endpoint_with_options_async(request, runtime)

    def delete_langfuse_instance_with_options(
        self,
        request: main_models.DeleteLangfuseInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.confirm_delete_ai_gateway):
            query['ConfirmDeleteAiGateway'] = request.confirm_delete_ai_gateway
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_langfuse_instance_with_options_async(
        self,
        request: main_models.DeleteLangfuseInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.confirm_delete_ai_gateway):
            query['ConfirmDeleteAiGateway'] = request.confirm_delete_ai_gateway
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_langfuse_instance(
        self,
        request: main_models.DeleteLangfuseInstanceRequest,
    ) -> main_models.DeleteLangfuseInstanceResponse:
        runtime = RuntimeOptions()
        return self.delete_langfuse_instance_with_options(request, runtime)

    async def delete_langfuse_instance_async(
        self,
        request: main_models.DeleteLangfuseInstanceRequest,
    ) -> main_models.DeleteLangfuseInstanceResponse:
        runtime = RuntimeOptions()
        return await self.delete_langfuse_instance_with_options_async(request, runtime)

    def delete_langfuse_org_with_options(
        self,
        request: main_models.DeleteLangfuseOrgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseOrgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseOrg',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseOrgResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_langfuse_org_with_options_async(
        self,
        request: main_models.DeleteLangfuseOrgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseOrgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseOrg',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseOrgResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_langfuse_org(
        self,
        request: main_models.DeleteLangfuseOrgRequest,
    ) -> main_models.DeleteLangfuseOrgResponse:
        runtime = RuntimeOptions()
        return self.delete_langfuse_org_with_options(request, runtime)

    async def delete_langfuse_org_async(
        self,
        request: main_models.DeleteLangfuseOrgRequest,
    ) -> main_models.DeleteLangfuseOrgResponse:
        runtime = RuntimeOptions()
        return await self.delete_langfuse_org_with_options_async(request, runtime)

    def delete_langfuse_org_membership_with_options(
        self,
        request: main_models.DeleteLangfuseOrgMembershipRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseOrgMembershipResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseOrgMembership',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseOrgMembershipResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_langfuse_org_membership_with_options_async(
        self,
        request: main_models.DeleteLangfuseOrgMembershipRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseOrgMembershipResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseOrgMembership',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseOrgMembershipResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_langfuse_org_membership(
        self,
        request: main_models.DeleteLangfuseOrgMembershipRequest,
    ) -> main_models.DeleteLangfuseOrgMembershipResponse:
        runtime = RuntimeOptions()
        return self.delete_langfuse_org_membership_with_options(request, runtime)

    async def delete_langfuse_org_membership_async(
        self,
        request: main_models.DeleteLangfuseOrgMembershipRequest,
    ) -> main_models.DeleteLangfuseOrgMembershipResponse:
        runtime = RuntimeOptions()
        return await self.delete_langfuse_org_membership_with_options_async(request, runtime)

    def delete_langfuse_project_with_options(
        self,
        request: main_models.DeleteLangfuseProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseProject',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_langfuse_project_with_options_async(
        self,
        request: main_models.DeleteLangfuseProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseProject',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_langfuse_project(
        self,
        request: main_models.DeleteLangfuseProjectRequest,
    ) -> main_models.DeleteLangfuseProjectResponse:
        runtime = RuntimeOptions()
        return self.delete_langfuse_project_with_options(request, runtime)

    async def delete_langfuse_project_async(
        self,
        request: main_models.DeleteLangfuseProjectRequest,
    ) -> main_models.DeleteLangfuseProjectResponse:
        runtime = RuntimeOptions()
        return await self.delete_langfuse_project_with_options_async(request, runtime)

    def delete_langfuse_user_with_options(
        self,
        request: main_models.DeleteLangfuseUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseUser',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_langfuse_user_with_options_async(
        self,
        request: main_models.DeleteLangfuseUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLangfuseUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLangfuseUser',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLangfuseUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_langfuse_user(
        self,
        request: main_models.DeleteLangfuseUserRequest,
    ) -> main_models.DeleteLangfuseUserResponse:
        runtime = RuntimeOptions()
        return self.delete_langfuse_user_with_options(request, runtime)

    async def delete_langfuse_user_async(
        self,
        request: main_models.DeleteLangfuseUserRequest,
    ) -> main_models.DeleteLangfuseUserResponse:
        runtime = RuntimeOptions()
        return await self.delete_langfuse_user_with_options_async(request, runtime)

    def delete_whitelist_template_with_options(
        self,
        request: main_models.DeleteWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWhitelistTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_whitelist_template_with_options_async(
        self,
        request: main_models.DeleteWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWhitelistTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_whitelist_template(
        self,
        request: main_models.DeleteWhitelistTemplateRequest,
    ) -> main_models.DeleteWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return self.delete_whitelist_template_with_options(request, runtime)

    async def delete_whitelist_template_async(
        self,
        request: main_models.DeleteWhitelistTemplateRequest,
    ) -> main_models.DeleteWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return await self.delete_whitelist_template_with_options_async(request, runtime)

    def describe_account_authority_with_options(
        self,
        request: main_models.DescribeAccountAuthorityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAccountAuthorityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAccountAuthority',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAccountAuthorityResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_account_authority_with_options_async(
        self,
        request: main_models.DescribeAccountAuthorityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAccountAuthorityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAccountAuthority',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAccountAuthorityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_account_authority(
        self,
        request: main_models.DescribeAccountAuthorityRequest,
    ) -> main_models.DescribeAccountAuthorityResponse:
        runtime = RuntimeOptions()
        return self.describe_account_authority_with_options(request, runtime)

    async def describe_account_authority_async(
        self,
        request: main_models.DescribeAccountAuthorityRequest,
    ) -> main_models.DescribeAccountAuthorityResponse:
        runtime = RuntimeOptions()
        return await self.describe_account_authority_with_options_async(request, runtime)

    def describe_accounts_with_options(
        self,
        request: main_models.DescribeAccountsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAccountsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAccounts',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAccountsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_accounts_with_options_async(
        self,
        request: main_models.DescribeAccountsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAccountsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAccounts',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAccountsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_accounts(
        self,
        request: main_models.DescribeAccountsRequest,
    ) -> main_models.DescribeAccountsResponse:
        runtime = RuntimeOptions()
        return self.describe_accounts_with_options(request, runtime)

    async def describe_accounts_async(
        self,
        request: main_models.DescribeAccountsRequest,
    ) -> main_models.DescribeAccountsResponse:
        runtime = RuntimeOptions()
        return await self.describe_accounts_with_options_async(request, runtime)

    def describe_backup_policy_with_options(
        self,
        request: main_models.DescribeBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeBackupPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_backup_policy_with_options_async(
        self,
        request: main_models.DescribeBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeBackupPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_backup_policy(
        self,
        request: main_models.DescribeBackupPolicyRequest,
    ) -> main_models.DescribeBackupPolicyResponse:
        runtime = RuntimeOptions()
        return self.describe_backup_policy_with_options(request, runtime)

    async def describe_backup_policy_async(
        self,
        request: main_models.DescribeBackupPolicyRequest,
    ) -> main_models.DescribeBackupPolicyResponse:
        runtime = RuntimeOptions()
        return await self.describe_backup_policy_with_options_async(request, runtime)

    def describe_backups_with_options(
        self,
        request: main_models.DescribeBackupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeBackupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_id):
            query['BackupId'] = request.backup_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeBackups',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeBackupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_backups_with_options_async(
        self,
        request: main_models.DescribeBackupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeBackupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_id):
            query['BackupId'] = request.backup_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeBackups',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeBackupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_backups(
        self,
        request: main_models.DescribeBackupsRequest,
    ) -> main_models.DescribeBackupsResponse:
        runtime = RuntimeOptions()
        return self.describe_backups_with_options(request, runtime)

    async def describe_backups_async(
        self,
        request: main_models.DescribeBackupsRequest,
    ) -> main_models.DescribeBackupsResponse:
        runtime = RuntimeOptions()
        return await self.describe_backups_with_options_async(request, runtime)

    def describe_dbinstance_attribute_with_options(
        self,
        request: main_models.DescribeDBInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceAttribute',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dbinstance_attribute_with_options_async(
        self,
        request: main_models.DescribeDBInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceAttribute',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dbinstance_attribute(
        self,
        request: main_models.DescribeDBInstanceAttributeRequest,
    ) -> main_models.DescribeDBInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return self.describe_dbinstance_attribute_with_options(request, runtime)

    async def describe_dbinstance_attribute_async(
        self,
        request: main_models.DescribeDBInstanceAttributeRequest,
    ) -> main_models.DescribeDBInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return await self.describe_dbinstance_attribute_with_options_async(request, runtime)

    def describe_dbinstance_config_with_options(
        self,
        request: main_models.DescribeDBInstanceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceConfigResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceConfig',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dbinstance_config_with_options_async(
        self,
        request: main_models.DescribeDBInstanceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceConfigResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceConfig',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dbinstance_config(
        self,
        request: main_models.DescribeDBInstanceConfigRequest,
    ) -> main_models.DescribeDBInstanceConfigResponse:
        runtime = RuntimeOptions()
        return self.describe_dbinstance_config_with_options(request, runtime)

    async def describe_dbinstance_config_async(
        self,
        request: main_models.DescribeDBInstanceConfigRequest,
    ) -> main_models.DescribeDBInstanceConfigResponse:
        runtime = RuntimeOptions()
        return await self.describe_dbinstance_config_with_options_async(request, runtime)

    def describe_dbinstance_config_change_log_with_options(
        self,
        request: main_models.DescribeDBInstanceConfigChangeLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceConfigChangeLogResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceConfigChangeLog',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceConfigChangeLogResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dbinstance_config_change_log_with_options_async(
        self,
        request: main_models.DescribeDBInstanceConfigChangeLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceConfigChangeLogResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceConfigChangeLog',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceConfigChangeLogResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dbinstance_config_change_log(
        self,
        request: main_models.DescribeDBInstanceConfigChangeLogRequest,
    ) -> main_models.DescribeDBInstanceConfigChangeLogResponse:
        runtime = RuntimeOptions()
        return self.describe_dbinstance_config_change_log_with_options(request, runtime)

    async def describe_dbinstance_config_change_log_async(
        self,
        request: main_models.DescribeDBInstanceConfigChangeLogRequest,
    ) -> main_models.DescribeDBInstanceConfigChangeLogResponse:
        runtime = RuntimeOptions()
        return await self.describe_dbinstance_config_change_log_with_options_async(request, runtime)

    def describe_dbinstance_data_sources_with_options(
        self,
        request: main_models.DescribeDBInstanceDataSourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceDataSourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbname):
            query['DBName'] = request.dbname
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.table_name):
            query['TableName'] = request.table_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceDataSources',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceDataSourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dbinstance_data_sources_with_options_async(
        self,
        request: main_models.DescribeDBInstanceDataSourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstanceDataSourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbname):
            query['DBName'] = request.dbname
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.table_name):
            query['TableName'] = request.table_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstanceDataSources',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstanceDataSourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dbinstance_data_sources(
        self,
        request: main_models.DescribeDBInstanceDataSourcesRequest,
    ) -> main_models.DescribeDBInstanceDataSourcesResponse:
        runtime = RuntimeOptions()
        return self.describe_dbinstance_data_sources_with_options(request, runtime)

    async def describe_dbinstance_data_sources_async(
        self,
        request: main_models.DescribeDBInstanceDataSourcesRequest,
    ) -> main_models.DescribeDBInstanceDataSourcesResponse:
        runtime = RuntimeOptions()
        return await self.describe_dbinstance_data_sources_with_options_async(request, runtime)

    def describe_dbinstances_with_options(
        self,
        request: main_models.DescribeDBInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_ids):
            query['DBInstanceIds'] = request.dbinstance_ids
        if not DaraCore.is_null(request.dbinstance_status):
            query['DBInstanceStatus'] = request.dbinstance_status
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.vpc_ids):
            query['VpcIds'] = request.vpc_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstances',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dbinstances_with_options_async(
        self,
        request: main_models.DescribeDBInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDBInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_ids):
            query['DBInstanceIds'] = request.dbinstance_ids
        if not DaraCore.is_null(request.dbinstance_status):
            query['DBInstanceStatus'] = request.dbinstance_status
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.vpc_ids):
            query['VpcIds'] = request.vpc_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDBInstances',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDBInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dbinstances(
        self,
        request: main_models.DescribeDBInstancesRequest,
    ) -> main_models.DescribeDBInstancesResponse:
        runtime = RuntimeOptions()
        return self.describe_dbinstances_with_options(request, runtime)

    async def describe_dbinstances_async(
        self,
        request: main_models.DescribeDBInstancesRequest,
    ) -> main_models.DescribeDBInstancesResponse:
        runtime = RuntimeOptions()
        return await self.describe_dbinstances_with_options_async(request, runtime)

    def describe_endpoints_with_options(
        self,
        request: main_models.DescribeEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeEndpoints',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeEndpointsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_endpoints_with_options_async(
        self,
        request: main_models.DescribeEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeEndpoints',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeEndpointsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_endpoints(
        self,
        request: main_models.DescribeEndpointsRequest,
    ) -> main_models.DescribeEndpointsResponse:
        runtime = RuntimeOptions()
        return self.describe_endpoints_with_options(request, runtime)

    async def describe_endpoints_async(
        self,
        request: main_models.DescribeEndpointsRequest,
    ) -> main_models.DescribeEndpointsResponse:
        runtime = RuntimeOptions()
        return await self.describe_endpoints_with_options_async(request, runtime)

    def describe_langfuse_endpoints_with_options(
        self,
        request: main_models.DescribeLangfuseEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseEndpoints',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseEndpointsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_endpoints_with_options_async(
        self,
        request: main_models.DescribeLangfuseEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseEndpoints',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseEndpointsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_endpoints(
        self,
        request: main_models.DescribeLangfuseEndpointsRequest,
    ) -> main_models.DescribeLangfuseEndpointsResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_endpoints_with_options(request, runtime)

    async def describe_langfuse_endpoints_async(
        self,
        request: main_models.DescribeLangfuseEndpointsRequest,
    ) -> main_models.DescribeLangfuseEndpointsResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_endpoints_with_options_async(request, runtime)

    def describe_langfuse_instance_attribute_with_options(
        self,
        request: main_models.DescribeLangfuseInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseInstanceAttribute',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseInstanceAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_instance_attribute_with_options_async(
        self,
        request: main_models.DescribeLangfuseInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseInstanceAttribute',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseInstanceAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_instance_attribute(
        self,
        request: main_models.DescribeLangfuseInstanceAttributeRequest,
    ) -> main_models.DescribeLangfuseInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_instance_attribute_with_options(request, runtime)

    async def describe_langfuse_instance_attribute_async(
        self,
        request: main_models.DescribeLangfuseInstanceAttributeRequest,
    ) -> main_models.DescribeLangfuseInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_instance_attribute_with_options_async(request, runtime)

    def describe_langfuse_org_memberships_with_options(
        self,
        request: main_models.DescribeLangfuseOrgMembershipsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseOrgMembershipsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseOrgMemberships',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseOrgMembershipsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_org_memberships_with_options_async(
        self,
        request: main_models.DescribeLangfuseOrgMembershipsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseOrgMembershipsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseOrgMemberships',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseOrgMembershipsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_org_memberships(
        self,
        request: main_models.DescribeLangfuseOrgMembershipsRequest,
    ) -> main_models.DescribeLangfuseOrgMembershipsResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_org_memberships_with_options(request, runtime)

    async def describe_langfuse_org_memberships_async(
        self,
        request: main_models.DescribeLangfuseOrgMembershipsRequest,
    ) -> main_models.DescribeLangfuseOrgMembershipsResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_org_memberships_with_options_async(request, runtime)

    def describe_langfuse_orgs_with_options(
        self,
        request: main_models.DescribeLangfuseOrgsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseOrgsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseOrgs',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseOrgsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_orgs_with_options_async(
        self,
        request: main_models.DescribeLangfuseOrgsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseOrgsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseOrgs',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseOrgsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_orgs(
        self,
        request: main_models.DescribeLangfuseOrgsRequest,
    ) -> main_models.DescribeLangfuseOrgsResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_orgs_with_options(request, runtime)

    async def describe_langfuse_orgs_async(
        self,
        request: main_models.DescribeLangfuseOrgsRequest,
    ) -> main_models.DescribeLangfuseOrgsResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_orgs_with_options_async(request, runtime)

    def describe_langfuse_project_memberships_with_options(
        self,
        request: main_models.DescribeLangfuseProjectMembershipsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseProjectMembershipsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseProjectMemberships',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseProjectMembershipsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_project_memberships_with_options_async(
        self,
        request: main_models.DescribeLangfuseProjectMembershipsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseProjectMembershipsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseProjectMemberships',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseProjectMembershipsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_project_memberships(
        self,
        request: main_models.DescribeLangfuseProjectMembershipsRequest,
    ) -> main_models.DescribeLangfuseProjectMembershipsResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_project_memberships_with_options(request, runtime)

    async def describe_langfuse_project_memberships_async(
        self,
        request: main_models.DescribeLangfuseProjectMembershipsRequest,
    ) -> main_models.DescribeLangfuseProjectMembershipsResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_project_memberships_with_options_async(request, runtime)

    def describe_langfuse_projects_with_options(
        self,
        request: main_models.DescribeLangfuseProjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseProjects',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_projects_with_options_async(
        self,
        request: main_models.DescribeLangfuseProjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseProjects',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseProjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_projects(
        self,
        request: main_models.DescribeLangfuseProjectsRequest,
    ) -> main_models.DescribeLangfuseProjectsResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_projects_with_options(request, runtime)

    async def describe_langfuse_projects_async(
        self,
        request: main_models.DescribeLangfuseProjectsRequest,
    ) -> main_models.DescribeLangfuseProjectsResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_projects_with_options_async(request, runtime)

    def describe_langfuse_ssosettings_with_options(
        self,
        request: main_models.DescribeLangfuseSSOSettingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseSSOSettingsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseSSOSettings',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseSSOSettingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_ssosettings_with_options_async(
        self,
        request: main_models.DescribeLangfuseSSOSettingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseSSOSettingsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseSSOSettings',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseSSOSettingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_ssosettings(
        self,
        request: main_models.DescribeLangfuseSSOSettingsRequest,
    ) -> main_models.DescribeLangfuseSSOSettingsResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_ssosettings_with_options(request, runtime)

    async def describe_langfuse_ssosettings_async(
        self,
        request: main_models.DescribeLangfuseSSOSettingsRequest,
    ) -> main_models.DescribeLangfuseSSOSettingsResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_ssosettings_with_options_async(request, runtime)

    def describe_langfuse_security_iplist_with_options(
        self,
        request: main_models.DescribeLangfuseSecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseSecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseSecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseSecurityIPListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_security_iplist_with_options_async(
        self,
        request: main_models.DescribeLangfuseSecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseSecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseSecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseSecurityIPListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_security_iplist(
        self,
        request: main_models.DescribeLangfuseSecurityIPListRequest,
    ) -> main_models.DescribeLangfuseSecurityIPListResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_security_iplist_with_options(request, runtime)

    async def describe_langfuse_security_iplist_async(
        self,
        request: main_models.DescribeLangfuseSecurityIPListRequest,
    ) -> main_models.DescribeLangfuseSecurityIPListResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_security_iplist_with_options_async(request, runtime)

    def describe_langfuse_user_with_options(
        self,
        request: main_models.DescribeLangfuseUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseUser',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_user_with_options_async(
        self,
        request: main_models.DescribeLangfuseUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseUser',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_user(
        self,
        request: main_models.DescribeLangfuseUserRequest,
    ) -> main_models.DescribeLangfuseUserResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_user_with_options(request, runtime)

    async def describe_langfuse_user_async(
        self,
        request: main_models.DescribeLangfuseUserRequest,
    ) -> main_models.DescribeLangfuseUserResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_user_with_options_async(request, runtime)

    def describe_langfuse_users_with_options(
        self,
        request: main_models.DescribeLangfuseUsersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseUsers',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_langfuse_users_with_options_async(
        self,
        request: main_models.DescribeLangfuseUsersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeLangfuseUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeLangfuseUsers',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeLangfuseUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_langfuse_users(
        self,
        request: main_models.DescribeLangfuseUsersRequest,
    ) -> main_models.DescribeLangfuseUsersResponse:
        runtime = RuntimeOptions()
        return self.describe_langfuse_users_with_options(request, runtime)

    async def describe_langfuse_users_async(
        self,
        request: main_models.DescribeLangfuseUsersRequest,
    ) -> main_models.DescribeLangfuseUsersResponse:
        runtime = RuntimeOptions()
        return await self.describe_langfuse_users_with_options_async(request, runtime)

    def describe_process_list_with_options(
        self,
        request: main_models.DescribeProcessListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProcessListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.initial_query_id):
            query['InitialQueryId'] = request.initial_query_id
        if not DaraCore.is_null(request.initial_user):
            query['InitialUser'] = request.initial_user
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_duration_ms):
            query['QueryDurationMs'] = request.query_duration_ms
        if not DaraCore.is_null(request.query_order):
            query['QueryOrder'] = request.query_order
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProcessList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProcessListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_process_list_with_options_async(
        self,
        request: main_models.DescribeProcessListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProcessListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.initial_query_id):
            query['InitialQueryId'] = request.initial_query_id
        if not DaraCore.is_null(request.initial_user):
            query['InitialUser'] = request.initial_user
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_duration_ms):
            query['QueryDurationMs'] = request.query_duration_ms
        if not DaraCore.is_null(request.query_order):
            query['QueryOrder'] = request.query_order
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProcessList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProcessListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_process_list(
        self,
        request: main_models.DescribeProcessListRequest,
    ) -> main_models.DescribeProcessListResponse:
        runtime = RuntimeOptions()
        return self.describe_process_list_with_options(request, runtime)

    async def describe_process_list_async(
        self,
        request: main_models.DescribeProcessListRequest,
    ) -> main_models.DescribeProcessListResponse:
        runtime = RuntimeOptions()
        return await self.describe_process_list_with_options_async(request, runtime)

    def describe_regions_with_options(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_regions_with_options_async(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_regions(self) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        return self.describe_regions_with_options(runtime)

    async def describe_regions_async(self) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        return await self.describe_regions_with_options_async(runtime)

    def describe_security_iplist_with_options(
        self,
        request: main_models.DescribeSecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSecurityIPListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_security_iplist_with_options_async(
        self,
        request: main_models.DescribeSecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSecurityIPListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_security_iplist(
        self,
        request: main_models.DescribeSecurityIPListRequest,
    ) -> main_models.DescribeSecurityIPListResponse:
        runtime = RuntimeOptions()
        return self.describe_security_iplist_with_options(request, runtime)

    async def describe_security_iplist_async(
        self,
        request: main_models.DescribeSecurityIPListRequest,
    ) -> main_models.DescribeSecurityIPListResponse:
        runtime = RuntimeOptions()
        return await self.describe_security_iplist_with_options_async(request, runtime)

    def describe_slow_log_records_with_options(
        self,
        request: main_models.DescribeSlowLogRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSlowLogRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_duration_ms):
            query['QueryDurationMs'] = request.query_duration_ms
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSlowLogRecords',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSlowLogRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_slow_log_records_with_options_async(
        self,
        request: main_models.DescribeSlowLogRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSlowLogRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_duration_ms):
            query['QueryDurationMs'] = request.query_duration_ms
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSlowLogRecords',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSlowLogRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_slow_log_records(
        self,
        request: main_models.DescribeSlowLogRecordsRequest,
    ) -> main_models.DescribeSlowLogRecordsResponse:
        runtime = RuntimeOptions()
        return self.describe_slow_log_records_with_options(request, runtime)

    async def describe_slow_log_records_async(
        self,
        request: main_models.DescribeSlowLogRecordsRequest,
    ) -> main_models.DescribeSlowLogRecordsResponse:
        runtime = RuntimeOptions()
        return await self.describe_slow_log_records_with_options_async(request, runtime)

    def describe_slow_log_trend_with_options(
        self,
        request: main_models.DescribeSlowLogTrendRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSlowLogTrendResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.query_duration_ms):
            query['QueryDurationMs'] = request.query_duration_ms
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSlowLogTrend',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSlowLogTrendResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_slow_log_trend_with_options_async(
        self,
        request: main_models.DescribeSlowLogTrendRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSlowLogTrendResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.query_duration_ms):
            query['QueryDurationMs'] = request.query_duration_ms
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSlowLogTrend',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSlowLogTrendResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_slow_log_trend(
        self,
        request: main_models.DescribeSlowLogTrendRequest,
    ) -> main_models.DescribeSlowLogTrendResponse:
        runtime = RuntimeOptions()
        return self.describe_slow_log_trend_with_options(request, runtime)

    async def describe_slow_log_trend_async(
        self,
        request: main_models.DescribeSlowLogTrendRequest,
    ) -> main_models.DescribeSlowLogTrendResponse:
        runtime = RuntimeOptions()
        return await self.describe_slow_log_trend_with_options_async(request, runtime)

    def detach_whitelist_template_to_instance_with_options(
        self,
        request: main_models.DetachWhitelistTemplateToInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DetachWhitelistTemplateToInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DetachWhitelistTemplateToInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DetachWhitelistTemplateToInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def detach_whitelist_template_to_instance_with_options_async(
        self,
        request: main_models.DetachWhitelistTemplateToInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DetachWhitelistTemplateToInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DetachWhitelistTemplateToInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DetachWhitelistTemplateToInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def detach_whitelist_template_to_instance(
        self,
        request: main_models.DetachWhitelistTemplateToInstanceRequest,
    ) -> main_models.DetachWhitelistTemplateToInstanceResponse:
        runtime = RuntimeOptions()
        return self.detach_whitelist_template_to_instance_with_options(request, runtime)

    async def detach_whitelist_template_to_instance_async(
        self,
        request: main_models.DetachWhitelistTemplateToInstanceRequest,
    ) -> main_models.DetachWhitelistTemplateToInstanceResponse:
        runtime = RuntimeOptions()
        return await self.detach_whitelist_template_to_instance_with_options_async(request, runtime)

    def get_whitelist_template_with_options(
        self,
        request: main_models.GetWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWhitelistTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_whitelist_template_with_options_async(
        self,
        request: main_models.GetWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWhitelistTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_whitelist_template(
        self,
        request: main_models.GetWhitelistTemplateRequest,
    ) -> main_models.GetWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return self.get_whitelist_template_with_options(request, runtime)

    async def get_whitelist_template_async(
        self,
        request: main_models.GetWhitelistTemplateRequest,
    ) -> main_models.GetWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return await self.get_whitelist_template_with_options_async(request, runtime)

    def kill_process_with_options(
        self,
        request: main_models.KillProcessRequest,
        runtime: RuntimeOptions,
    ) -> main_models.KillProcessResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.initial_query_id):
            query['InitialQueryId'] = request.initial_query_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'KillProcess',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.KillProcessResponse(),
            self.call_api(params, req, runtime)
        )

    async def kill_process_with_options_async(
        self,
        request: main_models.KillProcessRequest,
        runtime: RuntimeOptions,
    ) -> main_models.KillProcessResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.initial_query_id):
            query['InitialQueryId'] = request.initial_query_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'KillProcess',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.KillProcessResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def kill_process(
        self,
        request: main_models.KillProcessRequest,
    ) -> main_models.KillProcessResponse:
        runtime = RuntimeOptions()
        return self.kill_process_with_options(request, runtime)

    async def kill_process_async(
        self,
        request: main_models.KillProcessRequest,
    ) -> main_models.KillProcessResponse:
        runtime = RuntimeOptions()
        return await self.kill_process_with_options_async(request, runtime)

    def list_click_house_dbtimezones_with_options(
        self,
        request: main_models.ListClickHouseDBTimezonesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListClickHouseDBTimezonesResponse:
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
            action = 'ListClickHouseDBTimezones',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListClickHouseDBTimezonesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_click_house_dbtimezones_with_options_async(
        self,
        request: main_models.ListClickHouseDBTimezonesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListClickHouseDBTimezonesResponse:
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
            action = 'ListClickHouseDBTimezones',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListClickHouseDBTimezonesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_click_house_dbtimezones(
        self,
        request: main_models.ListClickHouseDBTimezonesRequest,
    ) -> main_models.ListClickHouseDBTimezonesResponse:
        runtime = RuntimeOptions()
        return self.list_click_house_dbtimezones_with_options(request, runtime)

    async def list_click_house_dbtimezones_async(
        self,
        request: main_models.ListClickHouseDBTimezonesRequest,
    ) -> main_models.ListClickHouseDBTimezonesResponse:
        runtime = RuntimeOptions()
        return await self.list_click_house_dbtimezones_with_options_async(request, runtime)

    def list_instance_linked_whitelist_templates_with_options(
        self,
        request: main_models.ListInstanceLinkedWhitelistTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInstanceLinkedWhitelistTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListInstanceLinkedWhitelistTemplates',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstanceLinkedWhitelistTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_instance_linked_whitelist_templates_with_options_async(
        self,
        request: main_models.ListInstanceLinkedWhitelistTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInstanceLinkedWhitelistTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListInstanceLinkedWhitelistTemplates',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstanceLinkedWhitelistTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_instance_linked_whitelist_templates(
        self,
        request: main_models.ListInstanceLinkedWhitelistTemplatesRequest,
    ) -> main_models.ListInstanceLinkedWhitelistTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_instance_linked_whitelist_templates_with_options(request, runtime)

    async def list_instance_linked_whitelist_templates_async(
        self,
        request: main_models.ListInstanceLinkedWhitelistTemplatesRequest,
    ) -> main_models.ListInstanceLinkedWhitelistTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_instance_linked_whitelist_templates_with_options_async(request, runtime)

    def list_whitelist_templates_with_options(
        self,
        request: main_models.ListWhitelistTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWhitelistTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWhitelistTemplates',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWhitelistTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_whitelist_templates_with_options_async(
        self,
        request: main_models.ListWhitelistTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWhitelistTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWhitelistTemplates',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWhitelistTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_whitelist_templates(
        self,
        request: main_models.ListWhitelistTemplatesRequest,
    ) -> main_models.ListWhitelistTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_whitelist_templates_with_options(request, runtime)

    async def list_whitelist_templates_async(
        self,
        request: main_models.ListWhitelistTemplatesRequest,
    ) -> main_models.ListWhitelistTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_whitelist_templates_with_options_async(request, runtime)

    def modify_account_authority_with_options(
        self,
        tmp_req: main_models.ModifyAccountAuthorityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAccountAuthorityResponse:
        tmp_req.validate()
        request = main_models.ModifyAccountAuthorityShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.dml_auth_setting):
            request.dml_auth_setting_shrink = Utils.array_to_string_with_specified_style(tmp_req.dml_auth_setting, 'DmlAuthSetting', 'json')
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dml_auth_setting_shrink):
            query['DmlAuthSetting'] = request.dml_auth_setting_shrink
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAccountAuthority',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAccountAuthorityResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_account_authority_with_options_async(
        self,
        tmp_req: main_models.ModifyAccountAuthorityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAccountAuthorityResponse:
        tmp_req.validate()
        request = main_models.ModifyAccountAuthorityShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.dml_auth_setting):
            request.dml_auth_setting_shrink = Utils.array_to_string_with_specified_style(tmp_req.dml_auth_setting, 'DmlAuthSetting', 'json')
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dml_auth_setting_shrink):
            query['DmlAuthSetting'] = request.dml_auth_setting_shrink
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAccountAuthority',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAccountAuthorityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_account_authority(
        self,
        request: main_models.ModifyAccountAuthorityRequest,
    ) -> main_models.ModifyAccountAuthorityResponse:
        runtime = RuntimeOptions()
        return self.modify_account_authority_with_options(request, runtime)

    async def modify_account_authority_async(
        self,
        request: main_models.ModifyAccountAuthorityRequest,
    ) -> main_models.ModifyAccountAuthorityResponse:
        runtime = RuntimeOptions()
        return await self.modify_account_authority_with_options_async(request, runtime)

    def modify_account_description_with_options(
        self,
        request: main_models.ModifyAccountDescriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAccountDescriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAccountDescription',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAccountDescriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_account_description_with_options_async(
        self,
        request: main_models.ModifyAccountDescriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAccountDescriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAccountDescription',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAccountDescriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_account_description(
        self,
        request: main_models.ModifyAccountDescriptionRequest,
    ) -> main_models.ModifyAccountDescriptionResponse:
        runtime = RuntimeOptions()
        return self.modify_account_description_with_options(request, runtime)

    async def modify_account_description_async(
        self,
        request: main_models.ModifyAccountDescriptionRequest,
    ) -> main_models.ModifyAccountDescriptionResponse:
        runtime = RuntimeOptions()
        return await self.modify_account_description_with_options_async(request, runtime)

    def modify_backup_policy_with_options(
        self,
        request: main_models.ModifyBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_retention_period):
            query['BackupRetentionPeriod'] = request.backup_retention_period
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.preferred_backup_period):
            query['PreferredBackupPeriod'] = request.preferred_backup_period
        if not DaraCore.is_null(request.preferred_backup_time):
            query['PreferredBackupTime'] = request.preferred_backup_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyBackupPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_backup_policy_with_options_async(
        self,
        request: main_models.ModifyBackupPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyBackupPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_retention_period):
            query['BackupRetentionPeriod'] = request.backup_retention_period
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.preferred_backup_period):
            query['PreferredBackupPeriod'] = request.preferred_backup_period
        if not DaraCore.is_null(request.preferred_backup_time):
            query['PreferredBackupTime'] = request.preferred_backup_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyBackupPolicy',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyBackupPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_backup_policy(
        self,
        request: main_models.ModifyBackupPolicyRequest,
    ) -> main_models.ModifyBackupPolicyResponse:
        runtime = RuntimeOptions()
        return self.modify_backup_policy_with_options(request, runtime)

    async def modify_backup_policy_async(
        self,
        request: main_models.ModifyBackupPolicyRequest,
    ) -> main_models.ModifyBackupPolicyResponse:
        runtime = RuntimeOptions()
        return await self.modify_backup_policy_with_options_async(request, runtime)

    def modify_dbinstance_attribute_with_options(
        self,
        request: main_models.ModifyDBInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.attribute_type):
            query['AttributeType'] = request.attribute_type
        if not DaraCore.is_null(request.attribute_value):
            query['AttributeValue'] = request.attribute_value
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceAttribute',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_dbinstance_attribute_with_options_async(
        self,
        request: main_models.ModifyDBInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.attribute_type):
            query['AttributeType'] = request.attribute_type
        if not DaraCore.is_null(request.attribute_value):
            query['AttributeValue'] = request.attribute_value
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceAttribute',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_dbinstance_attribute(
        self,
        request: main_models.ModifyDBInstanceAttributeRequest,
    ) -> main_models.ModifyDBInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_dbinstance_attribute_with_options(request, runtime)

    async def modify_dbinstance_attribute_async(
        self,
        request: main_models.ModifyDBInstanceAttributeRequest,
    ) -> main_models.ModifyDBInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_dbinstance_attribute_with_options_async(request, runtime)

    def modify_dbinstance_class_with_options(
        self,
        tmp_req: main_models.ModifyDBInstanceClassRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceClassResponse:
        tmp_req.validate()
        request = main_models.ModifyDBInstanceClassShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.auto_scale_config):
            request.auto_scale_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.auto_scale_config, 'AutoScaleConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.auto_scale_config_shrink):
            query['AutoScaleConfig'] = request.auto_scale_config_shrink
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.node_count):
            query['NodeCount'] = request.node_count
        if not DaraCore.is_null(request.node_scale_max):
            query['NodeScaleMax'] = request.node_scale_max
        if not DaraCore.is_null(request.node_scale_min):
            query['NodeScaleMin'] = request.node_scale_min
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.scale_max):
            query['ScaleMax'] = request.scale_max
        if not DaraCore.is_null(request.scale_min):
            query['ScaleMin'] = request.scale_min
        if not DaraCore.is_null(request.storage_quota):
            query['StorageQuota'] = request.storage_quota
        if not DaraCore.is_null(request.storage_type):
            query['StorageType'] = request.storage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceClass',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceClassResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_dbinstance_class_with_options_async(
        self,
        tmp_req: main_models.ModifyDBInstanceClassRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceClassResponse:
        tmp_req.validate()
        request = main_models.ModifyDBInstanceClassShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.auto_scale_config):
            request.auto_scale_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.auto_scale_config, 'AutoScaleConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.auto_scale_config_shrink):
            query['AutoScaleConfig'] = request.auto_scale_config_shrink
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.node_count):
            query['NodeCount'] = request.node_count
        if not DaraCore.is_null(request.node_scale_max):
            query['NodeScaleMax'] = request.node_scale_max
        if not DaraCore.is_null(request.node_scale_min):
            query['NodeScaleMin'] = request.node_scale_min
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.scale_max):
            query['ScaleMax'] = request.scale_max
        if not DaraCore.is_null(request.scale_min):
            query['ScaleMin'] = request.scale_min
        if not DaraCore.is_null(request.storage_quota):
            query['StorageQuota'] = request.storage_quota
        if not DaraCore.is_null(request.storage_type):
            query['StorageType'] = request.storage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceClass',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceClassResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_dbinstance_class(
        self,
        request: main_models.ModifyDBInstanceClassRequest,
    ) -> main_models.ModifyDBInstanceClassResponse:
        runtime = RuntimeOptions()
        return self.modify_dbinstance_class_with_options(request, runtime)

    async def modify_dbinstance_class_async(
        self,
        request: main_models.ModifyDBInstanceClassRequest,
    ) -> main_models.ModifyDBInstanceClassResponse:
        runtime = RuntimeOptions()
        return await self.modify_dbinstance_class_with_options_async(request, runtime)

    def modify_dbinstance_config_with_options(
        self,
        request: main_models.ModifyDBInstanceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.parameters):
            query['Parameters'] = request.parameters
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceConfig',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_dbinstance_config_with_options_async(
        self,
        request: main_models.ModifyDBInstanceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.parameters):
            query['Parameters'] = request.parameters
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceConfig',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_dbinstance_config(
        self,
        request: main_models.ModifyDBInstanceConfigRequest,
    ) -> main_models.ModifyDBInstanceConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_dbinstance_config_with_options(request, runtime)

    async def modify_dbinstance_config_async(
        self,
        request: main_models.ModifyDBInstanceConfigRequest,
    ) -> main_models.ModifyDBInstanceConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_dbinstance_config_with_options_async(request, runtime)

    def modify_dbinstance_connection_string_with_options(
        self,
        request: main_models.ModifyDBInstanceConnectionStringRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceConnectionStringResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.connection_string):
            query['ConnectionString'] = request.connection_string
        if not DaraCore.is_null(request.connection_string_prefix):
            query['ConnectionStringPrefix'] = request.connection_string_prefix
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbinstance_net_type):
            query['DBInstanceNetType'] = request.dbinstance_net_type
        if not DaraCore.is_null(request.disable_ports):
            query['DisablePorts'] = request.disable_ports
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceConnectionString',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceConnectionStringResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_dbinstance_connection_string_with_options_async(
        self,
        request: main_models.ModifyDBInstanceConnectionStringRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDBInstanceConnectionStringResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.connection_string):
            query['ConnectionString'] = request.connection_string
        if not DaraCore.is_null(request.connection_string_prefix):
            query['ConnectionStringPrefix'] = request.connection_string_prefix
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.dbinstance_net_type):
            query['DBInstanceNetType'] = request.dbinstance_net_type
        if not DaraCore.is_null(request.disable_ports):
            query['DisablePorts'] = request.disable_ports
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDBInstanceConnectionString',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDBInstanceConnectionStringResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_dbinstance_connection_string(
        self,
        request: main_models.ModifyDBInstanceConnectionStringRequest,
    ) -> main_models.ModifyDBInstanceConnectionStringResponse:
        runtime = RuntimeOptions()
        return self.modify_dbinstance_connection_string_with_options(request, runtime)

    async def modify_dbinstance_connection_string_async(
        self,
        request: main_models.ModifyDBInstanceConnectionStringRequest,
    ) -> main_models.ModifyDBInstanceConnectionStringResponse:
        runtime = RuntimeOptions()
        return await self.modify_dbinstance_connection_string_with_options_async(request, runtime)

    def modify_langfuse_login_settings_with_options(
        self,
        request: main_models.ModifyLangfuseLoginSettingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseLoginSettingsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.disable_signup):
            query['DisableSignup'] = request.disable_signup
        if not DaraCore.is_null(request.disable_username_password):
            query['DisableUsernamePassword'] = request.disable_username_password
        if not DaraCore.is_null(request.login_endpoint_type):
            query['LoginEndpointType'] = request.login_endpoint_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseLoginSettings',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseLoginSettingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_langfuse_login_settings_with_options_async(
        self,
        request: main_models.ModifyLangfuseLoginSettingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseLoginSettingsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.disable_signup):
            query['DisableSignup'] = request.disable_signup
        if not DaraCore.is_null(request.disable_username_password):
            query['DisableUsernamePassword'] = request.disable_username_password
        if not DaraCore.is_null(request.login_endpoint_type):
            query['LoginEndpointType'] = request.login_endpoint_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseLoginSettings',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseLoginSettingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_langfuse_login_settings(
        self,
        request: main_models.ModifyLangfuseLoginSettingsRequest,
    ) -> main_models.ModifyLangfuseLoginSettingsResponse:
        runtime = RuntimeOptions()
        return self.modify_langfuse_login_settings_with_options(request, runtime)

    async def modify_langfuse_login_settings_async(
        self,
        request: main_models.ModifyLangfuseLoginSettingsRequest,
    ) -> main_models.ModifyLangfuseLoginSettingsResponse:
        runtime = RuntimeOptions()
        return await self.modify_langfuse_login_settings_with_options_async(request, runtime)

    def modify_langfuse_org_membership_with_options(
        self,
        request: main_models.ModifyLangfuseOrgMembershipRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseOrgMembershipResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseOrgMembership',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseOrgMembershipResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_langfuse_org_membership_with_options_async(
        self,
        request: main_models.ModifyLangfuseOrgMembershipRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseOrgMembershipResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseOrgMembership',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseOrgMembershipResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_langfuse_org_membership(
        self,
        request: main_models.ModifyLangfuseOrgMembershipRequest,
    ) -> main_models.ModifyLangfuseOrgMembershipResponse:
        runtime = RuntimeOptions()
        return self.modify_langfuse_org_membership_with_options(request, runtime)

    async def modify_langfuse_org_membership_async(
        self,
        request: main_models.ModifyLangfuseOrgMembershipRequest,
    ) -> main_models.ModifyLangfuseOrgMembershipResponse:
        runtime = RuntimeOptions()
        return await self.modify_langfuse_org_membership_with_options_async(request, runtime)

    def modify_langfuse_project_membership_with_options(
        self,
        request: main_models.ModifyLangfuseProjectMembershipRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseProjectMembershipResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseProjectMembership',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseProjectMembershipResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_langfuse_project_membership_with_options_async(
        self,
        request: main_models.ModifyLangfuseProjectMembershipRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseProjectMembershipResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.organization_id):
            query['OrganizationId'] = request.organization_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseProjectMembership',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseProjectMembershipResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_langfuse_project_membership(
        self,
        request: main_models.ModifyLangfuseProjectMembershipRequest,
    ) -> main_models.ModifyLangfuseProjectMembershipResponse:
        runtime = RuntimeOptions()
        return self.modify_langfuse_project_membership_with_options(request, runtime)

    async def modify_langfuse_project_membership_async(
        self,
        request: main_models.ModifyLangfuseProjectMembershipRequest,
    ) -> main_models.ModifyLangfuseProjectMembershipResponse:
        runtime = RuntimeOptions()
        return await self.modify_langfuse_project_membership_with_options_async(request, runtime)

    def modify_langfuse_security_iplist_with_options(
        self,
        request: main_models.ModifyLangfuseSecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseSecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.modify_mode):
            query['ModifyMode'] = request.modify_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_iplist):
            query['SecurityIPList'] = request.security_iplist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseSecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseSecurityIPListResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_langfuse_security_iplist_with_options_async(
        self,
        request: main_models.ModifyLangfuseSecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseSecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.modify_mode):
            query['ModifyMode'] = request.modify_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_iplist):
            query['SecurityIPList'] = request.security_iplist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseSecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseSecurityIPListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_langfuse_security_iplist(
        self,
        request: main_models.ModifyLangfuseSecurityIPListRequest,
    ) -> main_models.ModifyLangfuseSecurityIPListResponse:
        runtime = RuntimeOptions()
        return self.modify_langfuse_security_iplist_with_options(request, runtime)

    async def modify_langfuse_security_iplist_async(
        self,
        request: main_models.ModifyLangfuseSecurityIPListRequest,
    ) -> main_models.ModifyLangfuseSecurityIPListResponse:
        runtime = RuntimeOptions()
        return await self.modify_langfuse_security_iplist_with_options_async(request, runtime)

    def modify_langfuse_user_allow_org_creation_with_options(
        self,
        request: main_models.ModifyLangfuseUserAllowOrgCreationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseUserAllowOrgCreationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allow_org_creation):
            query['AllowOrgCreation'] = request.allow_org_creation
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseUserAllowOrgCreation',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseUserAllowOrgCreationResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_langfuse_user_allow_org_creation_with_options_async(
        self,
        request: main_models.ModifyLangfuseUserAllowOrgCreationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyLangfuseUserAllowOrgCreationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.allow_org_creation):
            query['AllowOrgCreation'] = request.allow_org_creation
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyLangfuseUserAllowOrgCreation',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyLangfuseUserAllowOrgCreationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_langfuse_user_allow_org_creation(
        self,
        request: main_models.ModifyLangfuseUserAllowOrgCreationRequest,
    ) -> main_models.ModifyLangfuseUserAllowOrgCreationResponse:
        runtime = RuntimeOptions()
        return self.modify_langfuse_user_allow_org_creation_with_options(request, runtime)

    async def modify_langfuse_user_allow_org_creation_async(
        self,
        request: main_models.ModifyLangfuseUserAllowOrgCreationRequest,
    ) -> main_models.ModifyLangfuseUserAllowOrgCreationResponse:
        runtime = RuntimeOptions()
        return await self.modify_langfuse_user_allow_org_creation_with_options_async(request, runtime)

    def modify_security_iplist_with_options(
        self,
        request: main_models.ModifySecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifySecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.modify_mode):
            query['ModifyMode'] = request.modify_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_iplist):
            query['SecurityIPList'] = request.security_iplist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifySecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifySecurityIPListResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_security_iplist_with_options_async(
        self,
        request: main_models.ModifySecurityIPListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifySecurityIPListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.modify_mode):
            query['ModifyMode'] = request.modify_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_iplist):
            query['SecurityIPList'] = request.security_iplist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifySecurityIPList',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifySecurityIPListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_security_iplist(
        self,
        request: main_models.ModifySecurityIPListRequest,
    ) -> main_models.ModifySecurityIPListResponse:
        runtime = RuntimeOptions()
        return self.modify_security_iplist_with_options(request, runtime)

    async def modify_security_iplist_async(
        self,
        request: main_models.ModifySecurityIPListRequest,
    ) -> main_models.ModifySecurityIPListResponse:
        runtime = RuntimeOptions()
        return await self.modify_security_iplist_with_options_async(request, runtime)

    def reset_account_password_with_options(
        self,
        request: main_models.ResetAccountPasswordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetAccountPasswordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetAccountPassword',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetAccountPasswordResponse(),
            self.call_api(params, req, runtime)
        )

    async def reset_account_password_with_options_async(
        self,
        request: main_models.ResetAccountPasswordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetAccountPasswordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.product):
            query['Product'] = request.product
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetAccountPassword',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetAccountPasswordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reset_account_password(
        self,
        request: main_models.ResetAccountPasswordRequest,
    ) -> main_models.ResetAccountPasswordResponse:
        runtime = RuntimeOptions()
        return self.reset_account_password_with_options(request, runtime)

    async def reset_account_password_async(
        self,
        request: main_models.ResetAccountPasswordRequest,
    ) -> main_models.ResetAccountPasswordResponse:
        runtime = RuntimeOptions()
        return await self.reset_account_password_with_options_async(request, runtime)

    def reset_langfuse_user_password_with_options(
        self,
        request: main_models.ResetLangfuseUserPasswordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetLangfuseUserPasswordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.new_password):
            query['NewPassword'] = request.new_password
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetLangfuseUserPassword',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetLangfuseUserPasswordResponse(),
            self.call_api(params, req, runtime)
        )

    async def reset_langfuse_user_password_with_options_async(
        self,
        request: main_models.ResetLangfuseUserPasswordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetLangfuseUserPasswordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.new_password):
            query['NewPassword'] = request.new_password
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetLangfuseUserPassword',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetLangfuseUserPasswordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reset_langfuse_user_password(
        self,
        request: main_models.ResetLangfuseUserPasswordRequest,
    ) -> main_models.ResetLangfuseUserPasswordResponse:
        runtime = RuntimeOptions()
        return self.reset_langfuse_user_password_with_options(request, runtime)

    async def reset_langfuse_user_password_async(
        self,
        request: main_models.ResetLangfuseUserPasswordRequest,
    ) -> main_models.ResetLangfuseUserPasswordResponse:
        runtime = RuntimeOptions()
        return await self.reset_langfuse_user_password_with_options_async(request, runtime)

    def restart_dbinstance_with_options(
        self,
        request: main_models.RestartDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.node_list):
            query['NodeList'] = request.node_list
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RestartDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartDBInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def restart_dbinstance_with_options_async(
        self,
        request: main_models.RestartDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.computing_group_id):
            query['ComputingGroupId'] = request.computing_group_id
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.node_list):
            query['NodeList'] = request.node_list
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RestartDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartDBInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def restart_dbinstance(
        self,
        request: main_models.RestartDBInstanceRequest,
    ) -> main_models.RestartDBInstanceResponse:
        runtime = RuntimeOptions()
        return self.restart_dbinstance_with_options(request, runtime)

    async def restart_dbinstance_async(
        self,
        request: main_models.RestartDBInstanceRequest,
    ) -> main_models.RestartDBInstanceResponse:
        runtime = RuntimeOptions()
        return await self.restart_dbinstance_with_options_async(request, runtime)

    def start_dbinstance_with_options(
        self,
        request: main_models.StartDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartDBInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_dbinstance_with_options_async(
        self,
        request: main_models.StartDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartDBInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_dbinstance(
        self,
        request: main_models.StartDBInstanceRequest,
    ) -> main_models.StartDBInstanceResponse:
        runtime = RuntimeOptions()
        return self.start_dbinstance_with_options(request, runtime)

    async def start_dbinstance_async(
        self,
        request: main_models.StartDBInstanceRequest,
    ) -> main_models.StartDBInstanceResponse:
        runtime = RuntimeOptions()
        return await self.start_dbinstance_with_options_async(request, runtime)

    def stop_dbinstance_with_options(
        self,
        request: main_models.StopDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopDBInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_dbinstance_with_options_async(
        self,
        request: main_models.StopDBInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopDBInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopDBInstance',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopDBInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_dbinstance(
        self,
        request: main_models.StopDBInstanceRequest,
    ) -> main_models.StopDBInstanceResponse:
        runtime = RuntimeOptions()
        return self.stop_dbinstance_with_options(request, runtime)

    async def stop_dbinstance_async(
        self,
        request: main_models.StopDBInstanceRequest,
    ) -> main_models.StopDBInstanceResponse:
        runtime = RuntimeOptions()
        return await self.stop_dbinstance_with_options_async(request, runtime)

    def update_whitelist_template_with_options(
        self,
        request: main_models.UpdateWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_iplist):
            query['SecurityIPList'] = request.security_iplist
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWhitelistTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_whitelist_template_with_options_async(
        self,
        request: main_models.UpdateWhitelistTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWhitelistTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_iplist):
            query['SecurityIPList'] = request.security_iplist
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWhitelistTemplate',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWhitelistTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_whitelist_template(
        self,
        request: main_models.UpdateWhitelistTemplateRequest,
    ) -> main_models.UpdateWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return self.update_whitelist_template_with_options(request, runtime)

    async def update_whitelist_template_async(
        self,
        request: main_models.UpdateWhitelistTemplateRequest,
    ) -> main_models.UpdateWhitelistTemplateResponse:
        runtime = RuntimeOptions()
        return await self.update_whitelist_template_with_options_async(request, runtime)

    def upgrade_minor_version_with_options(
        self,
        request: main_models.UpgradeMinorVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpgradeMinorVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.switch_time):
            query['SwitchTime'] = request.switch_time
        if not DaraCore.is_null(request.switch_time_mode):
            query['SwitchTimeMode'] = request.switch_time_mode
        if not DaraCore.is_null(request.target_minor_version):
            query['TargetMinorVersion'] = request.target_minor_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpgradeMinorVersion',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpgradeMinorVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def upgrade_minor_version_with_options_async(
        self,
        request: main_models.UpgradeMinorVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpgradeMinorVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dbinstance_id):
            query['DBInstanceId'] = request.dbinstance_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.switch_time):
            query['SwitchTime'] = request.switch_time
        if not DaraCore.is_null(request.switch_time_mode):
            query['SwitchTimeMode'] = request.switch_time_mode
        if not DaraCore.is_null(request.target_minor_version):
            query['TargetMinorVersion'] = request.target_minor_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpgradeMinorVersion',
            version = '2023-05-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpgradeMinorVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upgrade_minor_version(
        self,
        request: main_models.UpgradeMinorVersionRequest,
    ) -> main_models.UpgradeMinorVersionResponse:
        runtime = RuntimeOptions()
        return self.upgrade_minor_version_with_options(request, runtime)

    async def upgrade_minor_version_async(
        self,
        request: main_models.UpgradeMinorVersionRequest,
    ) -> main_models.UpgradeMinorVersionResponse:
        runtime = RuntimeOptions()
        return await self.upgrade_minor_version_with_options_async(request, runtime)
