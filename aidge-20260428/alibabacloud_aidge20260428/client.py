# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_aidge20260428 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from alibabacloud_tea_openapi.websocket_utils import Client as WebSocketUtilsClient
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
        self._product_id = 'Aidge'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('aidge', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_display_knowledge_with_options(
        self,
        tmp_req: main_models.AddDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.AddDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.records):
            request.records_shrink = Utils.array_to_string_with_specified_style(tmp_req.records, 'Records', 'json')
        query = {}
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.records_shrink):
            query['Records'] = request.records_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDisplayKnowledgeResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_display_knowledge_with_options_async(
        self,
        tmp_req: main_models.AddDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.AddDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.records):
            request.records_shrink = Utils.array_to_string_with_specified_style(tmp_req.records, 'Records', 'json')
        query = {}
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.records_shrink):
            query['Records'] = request.records_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDisplayKnowledgeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_display_knowledge(
        self,
        request: main_models.AddDisplayKnowledgeRequest,
    ) -> main_models.AddDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return self.add_display_knowledge_with_options(request, runtime)

    async def add_display_knowledge_async(
        self,
        request: main_models.AddDisplayKnowledgeRequest,
    ) -> main_models.AddDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return await self.add_display_knowledge_with_options_async(request, runtime)

    def ai_try_on_with_options(
        self,
        request: main_models.AiTryOnRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AiTryOnResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cloth_image_url):
            query['ClothImageUrl'] = request.cloth_image_url
        if not DaraCore.is_null(request.cloth_type):
            query['ClothType'] = request.cloth_type
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.model_image_url):
            query['ModelImageUrl'] = request.model_image_url
        if not DaraCore.is_null(request.model_template_url):
            query['ModelTemplateUrl'] = request.model_template_url
        if not DaraCore.is_null(request.pose_template_url):
            query['PoseTemplateUrl'] = request.pose_template_url
        if not DaraCore.is_null(request.quality):
            query['Quality'] = request.quality
        if not DaraCore.is_null(request.ratio):
            query['Ratio'] = request.ratio
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.tryon_type):
            query['TryonType'] = request.tryon_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AiTryOn',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AiTryOnResponse(),
            self.call_api(params, req, runtime)
        )

    async def ai_try_on_with_options_async(
        self,
        request: main_models.AiTryOnRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AiTryOnResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cloth_image_url):
            query['ClothImageUrl'] = request.cloth_image_url
        if not DaraCore.is_null(request.cloth_type):
            query['ClothType'] = request.cloth_type
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.model_image_url):
            query['ModelImageUrl'] = request.model_image_url
        if not DaraCore.is_null(request.model_template_url):
            query['ModelTemplateUrl'] = request.model_template_url
        if not DaraCore.is_null(request.pose_template_url):
            query['PoseTemplateUrl'] = request.pose_template_url
        if not DaraCore.is_null(request.quality):
            query['Quality'] = request.quality
        if not DaraCore.is_null(request.ratio):
            query['Ratio'] = request.ratio
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.tryon_type):
            query['TryonType'] = request.tryon_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AiTryOn',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AiTryOnResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def ai_try_on(
        self,
        request: main_models.AiTryOnRequest,
    ) -> main_models.AiTryOnResponse:
        runtime = RuntimeOptions()
        return self.ai_try_on_with_options(request, runtime)

    async def ai_try_on_async(
        self,
        request: main_models.AiTryOnRequest,
    ) -> main_models.AiTryOnResponse:
        runtime = RuntimeOptions()
        return await self.ai_try_on_with_options_async(request, runtime)

    def asset_optimize_lite_with_options(
        self,
        request: main_models.AssetOptimizeLiteRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssetOptimizeLiteResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.need_trans):
            query['NeedTrans'] = request.need_trans
        if not DaraCore.is_null(request.product_url):
            query['ProductUrl'] = request.product_url
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_platform):
            query['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.target_platform):
            query['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AssetOptimizeLite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssetOptimizeLiteResponse(),
            self.call_api(params, req, runtime)
        )

    async def asset_optimize_lite_with_options_async(
        self,
        request: main_models.AssetOptimizeLiteRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssetOptimizeLiteResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.need_trans):
            query['NeedTrans'] = request.need_trans
        if not DaraCore.is_null(request.product_url):
            query['ProductUrl'] = request.product_url
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_platform):
            query['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.target_platform):
            query['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AssetOptimizeLite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssetOptimizeLiteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def asset_optimize_lite(
        self,
        request: main_models.AssetOptimizeLiteRequest,
    ) -> main_models.AssetOptimizeLiteResponse:
        runtime = RuntimeOptions()
        return self.asset_optimize_lite_with_options(request, runtime)

    async def asset_optimize_lite_async(
        self,
        request: main_models.AssetOptimizeLiteRequest,
    ) -> main_models.AssetOptimizeLiteResponse:
        runtime = RuntimeOptions()
        return await self.asset_optimize_lite_with_options_async(request, runtime)

    def asset_optimize_pro_with_options(
        self,
        tmp_req: main_models.AssetOptimizeProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssetOptimizeProResponse:
        tmp_req.validate()
        request = main_models.AssetOptimizeProShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.column_name_list):
            request.column_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.column_name_list, 'ColumnNameList', 'json')
        query = {}
        if not DaraCore.is_null(request.column_name_list_shrink):
            query['ColumnNameList'] = request.column_name_list_shrink
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.language_model):
            query['LanguageModel'] = request.language_model
        if not DaraCore.is_null(request.need_trans):
            query['NeedTrans'] = request.need_trans
        if not DaraCore.is_null(request.product_url):
            query['ProductUrl'] = request.product_url
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_platform):
            query['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.target_platform):
            query['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.threshold):
            query['Threshold'] = request.threshold
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AssetOptimizePro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssetOptimizeProResponse(),
            self.call_api(params, req, runtime)
        )

    async def asset_optimize_pro_with_options_async(
        self,
        tmp_req: main_models.AssetOptimizeProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssetOptimizeProResponse:
        tmp_req.validate()
        request = main_models.AssetOptimizeProShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.column_name_list):
            request.column_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.column_name_list, 'ColumnNameList', 'json')
        query = {}
        if not DaraCore.is_null(request.column_name_list_shrink):
            query['ColumnNameList'] = request.column_name_list_shrink
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.language_model):
            query['LanguageModel'] = request.language_model
        if not DaraCore.is_null(request.need_trans):
            query['NeedTrans'] = request.need_trans
        if not DaraCore.is_null(request.product_url):
            query['ProductUrl'] = request.product_url
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_platform):
            query['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.target_platform):
            query['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.threshold):
            query['Threshold'] = request.threshold
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AssetOptimizePro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssetOptimizeProResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def asset_optimize_pro(
        self,
        request: main_models.AssetOptimizeProRequest,
    ) -> main_models.AssetOptimizeProResponse:
        runtime = RuntimeOptions()
        return self.asset_optimize_pro_with_options(request, runtime)

    async def asset_optimize_pro_async(
        self,
        request: main_models.AssetOptimizeProRequest,
    ) -> main_models.AssetOptimizeProResponse:
        runtime = RuntimeOptions()
        return await self.asset_optimize_pro_with_options_async(request, runtime)

    def category_attribute_match_with_options(
        self,
        tmp_req: main_models.CategoryAttributeMatchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CategoryAttributeMatchResponse:
        tmp_req.validate()
        request = main_models.CategoryAttributeMatchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_url):
            request.image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_url, 'ImageUrl', 'json')
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.image_url_shrink):
            body['ImageUrl'] = request.image_url_shrink
        if not DaraCore.is_null(request.item_spec):
            body['ItemSpec'] = request.item_spec
        if not DaraCore.is_null(request.sku):
            body['Sku'] = request.sku
        if not DaraCore.is_null(request.source_category):
            body['SourceCategory'] = request.source_category
        if not DaraCore.is_null(request.source_platform):
            body['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_platform):
            body['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CategoryAttributeMatch',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CategoryAttributeMatchResponse(),
            self.call_api(params, req, runtime)
        )

    async def category_attribute_match_with_options_async(
        self,
        tmp_req: main_models.CategoryAttributeMatchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CategoryAttributeMatchResponse:
        tmp_req.validate()
        request = main_models.CategoryAttributeMatchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_url):
            request.image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_url, 'ImageUrl', 'json')
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.image_url_shrink):
            body['ImageUrl'] = request.image_url_shrink
        if not DaraCore.is_null(request.item_spec):
            body['ItemSpec'] = request.item_spec
        if not DaraCore.is_null(request.sku):
            body['Sku'] = request.sku
        if not DaraCore.is_null(request.source_category):
            body['SourceCategory'] = request.source_category
        if not DaraCore.is_null(request.source_platform):
            body['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_platform):
            body['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CategoryAttributeMatch',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CategoryAttributeMatchResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def category_attribute_match(
        self,
        request: main_models.CategoryAttributeMatchRequest,
    ) -> main_models.CategoryAttributeMatchResponse:
        runtime = RuntimeOptions()
        return self.category_attribute_match_with_options(request, runtime)

    async def category_attribute_match_async(
        self,
        request: main_models.CategoryAttributeMatchRequest,
    ) -> main_models.CategoryAttributeMatchResponse:
        runtime = RuntimeOptions()
        return await self.category_attribute_match_with_options_async(request, runtime)

    def category_match_with_options(
        self,
        request: main_models.CategoryMatchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CategoryMatchResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.item_spec):
            query['ItemSpec'] = request.item_spec
        if not DaraCore.is_null(request.sku):
            query['Sku'] = request.sku
        if not DaraCore.is_null(request.source_category):
            query['SourceCategory'] = request.source_category
        if not DaraCore.is_null(request.source_platform):
            query['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_platform):
            query['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CategoryMatch',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CategoryMatchResponse(),
            self.call_api(params, req, runtime)
        )

    async def category_match_with_options_async(
        self,
        request: main_models.CategoryMatchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CategoryMatchResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.item_spec):
            query['ItemSpec'] = request.item_spec
        if not DaraCore.is_null(request.sku):
            query['Sku'] = request.sku
        if not DaraCore.is_null(request.source_category):
            query['SourceCategory'] = request.source_category
        if not DaraCore.is_null(request.source_platform):
            query['SourcePlatform'] = request.source_platform
        if not DaraCore.is_null(request.target_platform):
            query['TargetPlatform'] = request.target_platform
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CategoryMatch',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CategoryMatchResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def category_match(
        self,
        request: main_models.CategoryMatchRequest,
    ) -> main_models.CategoryMatchResponse:
        runtime = RuntimeOptions()
        return self.category_match_with_options(request, runtime)

    async def category_match_async(
        self,
        request: main_models.CategoryMatchRequest,
    ) -> main_models.CategoryMatchResponse:
        runtime = RuntimeOptions()
        return await self.category_match_with_options_async(request, runtime)

    def delete_display_knowledge_with_options(
        self,
        tmp_req: main_models.DeleteDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.DeleteDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.record_ids):
            request.record_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.record_ids, 'RecordIds', 'json')
        query = {}
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.record_ids_shrink):
            query['RecordIds'] = request.record_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDisplayKnowledgeResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_display_knowledge_with_options_async(
        self,
        tmp_req: main_models.DeleteDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.DeleteDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.record_ids):
            request.record_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.record_ids, 'RecordIds', 'json')
        query = {}
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.record_ids_shrink):
            query['RecordIds'] = request.record_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDisplayKnowledgeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_display_knowledge(
        self,
        request: main_models.DeleteDisplayKnowledgeRequest,
    ) -> main_models.DeleteDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return self.delete_display_knowledge_with_options(request, runtime)

    async def delete_display_knowledge_async(
        self,
        request: main_models.DeleteDisplayKnowledgeRequest,
    ) -> main_models.DeleteDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return await self.delete_display_knowledge_with_options_async(request, runtime)

    def didui_area_deduction_with_options(
        self,
        tmp_req: main_models.DiduiAreaDeductionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DiduiAreaDeductionResponse:
        tmp_req.validate()
        request = main_models.DiduiAreaDeductionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.products):
            request.products_shrink = Utils.array_to_string_with_specified_style(tmp_req.products, 'Products', 'json')
        query = {}
        if not DaraCore.is_null(request.products_shrink):
            query['Products'] = request.products_shrink
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.req_id):
            query['ReqId'] = request.req_id
        if not DaraCore.is_null(request.target_image_url):
            query['TargetImageUrl'] = request.target_image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DiduiAreaDeduction',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DiduiAreaDeductionResponse(),
            self.call_api(params, req, runtime)
        )

    async def didui_area_deduction_with_options_async(
        self,
        tmp_req: main_models.DiduiAreaDeductionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DiduiAreaDeductionResponse:
        tmp_req.validate()
        request = main_models.DiduiAreaDeductionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.products):
            request.products_shrink = Utils.array_to_string_with_specified_style(tmp_req.products, 'Products', 'json')
        query = {}
        if not DaraCore.is_null(request.products_shrink):
            query['Products'] = request.products_shrink
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.req_id):
            query['ReqId'] = request.req_id
        if not DaraCore.is_null(request.target_image_url):
            query['TargetImageUrl'] = request.target_image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DiduiAreaDeduction',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DiduiAreaDeductionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def didui_area_deduction(
        self,
        request: main_models.DiduiAreaDeductionRequest,
    ) -> main_models.DiduiAreaDeductionResponse:
        runtime = RuntimeOptions()
        return self.didui_area_deduction_with_options(request, runtime)

    async def didui_area_deduction_async(
        self,
        request: main_models.DiduiAreaDeductionRequest,
    ) -> main_models.DiduiAreaDeductionResponse:
        runtime = RuntimeOptions()
        return await self.didui_area_deduction_with_options_async(request, runtime)

    def didui_area_deduction_pro_with_options(
        self,
        request: main_models.DiduiAreaDeductionProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DiduiAreaDeductionProResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DiduiAreaDeductionPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DiduiAreaDeductionProResponse(),
            self.call_api(params, req, runtime)
        )

    async def didui_area_deduction_pro_with_options_async(
        self,
        request: main_models.DiduiAreaDeductionProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DiduiAreaDeductionProResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DiduiAreaDeductionPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DiduiAreaDeductionProResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def didui_area_deduction_pro(
        self,
        request: main_models.DiduiAreaDeductionProRequest,
    ) -> main_models.DiduiAreaDeductionProResponse:
        runtime = RuntimeOptions()
        return self.didui_area_deduction_pro_with_options(request, runtime)

    async def didui_area_deduction_pro_async(
        self,
        request: main_models.DiduiAreaDeductionProRequest,
    ) -> main_models.DiduiAreaDeductionProResponse:
        runtime = RuntimeOptions()
        return await self.didui_area_deduction_pro_with_options_async(request, runtime)

    def document_translate_with_options(
        self,
        request: main_models.DocumentTranslateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DocumentTranslateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DocumentTranslate',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DocumentTranslateResponse(),
            self.call_api(params, req, runtime)
        )

    async def document_translate_with_options_async(
        self,
        request: main_models.DocumentTranslateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DocumentTranslateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DocumentTranslate',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DocumentTranslateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def document_translate(
        self,
        request: main_models.DocumentTranslateRequest,
    ) -> main_models.DocumentTranslateResponse:
        runtime = RuntimeOptions()
        return self.document_translate_with_options(request, runtime)

    async def document_translate_async(
        self,
        request: main_models.DocumentTranslateRequest,
    ) -> main_models.DocumentTranslateResponse:
        runtime = RuntimeOptions()
        return await self.document_translate_with_options_async(request, runtime)

    def ecom_video_recreation_with_options(
        self,
        tmp_req: main_models.EcomVideoRecreationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EcomVideoRecreationResponse:
        tmp_req.validate()
        request = main_models.EcomVideoRecreationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input):
            request.input_shrink = Utils.array_to_string_with_specified_style(tmp_req.input, 'Input', 'json')
        if not DaraCore.is_null(tmp_req.output):
            request.output_shrink = Utils.array_to_string_with_specified_style(tmp_req.output, 'Output', 'json')
        query = {}
        if not DaraCore.is_null(request.input_shrink):
            query['Input'] = request.input_shrink
        if not DaraCore.is_null(request.output_shrink):
            query['Output'] = request.output_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EcomVideoRecreation',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EcomVideoRecreationResponse(),
            self.call_api(params, req, runtime)
        )

    async def ecom_video_recreation_with_options_async(
        self,
        tmp_req: main_models.EcomVideoRecreationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EcomVideoRecreationResponse:
        tmp_req.validate()
        request = main_models.EcomVideoRecreationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input):
            request.input_shrink = Utils.array_to_string_with_specified_style(tmp_req.input, 'Input', 'json')
        if not DaraCore.is_null(tmp_req.output):
            request.output_shrink = Utils.array_to_string_with_specified_style(tmp_req.output, 'Output', 'json')
        query = {}
        if not DaraCore.is_null(request.input_shrink):
            query['Input'] = request.input_shrink
        if not DaraCore.is_null(request.output_shrink):
            query['Output'] = request.output_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EcomVideoRecreation',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EcomVideoRecreationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def ecom_video_recreation(
        self,
        request: main_models.EcomVideoRecreationRequest,
    ) -> main_models.EcomVideoRecreationResponse:
        runtime = RuntimeOptions()
        return self.ecom_video_recreation_with_options(request, runtime)

    async def ecom_video_recreation_async(
        self,
        request: main_models.EcomVideoRecreationRequest,
    ) -> main_models.EcomVideoRecreationResponse:
        runtime = RuntimeOptions()
        return await self.ecom_video_recreation_with_options_async(request, runtime)

    def general_image_generation_with_options(
        self,
        tmp_req: main_models.GeneralImageGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GeneralImageGenerationResponse:
        tmp_req.validate()
        request = main_models.GeneralImageGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reference_url):
            request.reference_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.reference_url, 'ReferenceUrl', 'json')
        query = {}
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.n):
            query['N'] = request.n
        if not DaraCore.is_null(request.operation):
            query['Operation'] = request.operation
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.prompt_extend):
            query['PromptExtend'] = request.prompt_extend
        if not DaraCore.is_null(request.ratio):
            query['Ratio'] = request.ratio
        if not DaraCore.is_null(request.reference_url_shrink):
            query['ReferenceUrl'] = request.reference_url_shrink
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.watermark):
            query['Watermark'] = request.watermark
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GeneralImageGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GeneralImageGenerationResponse(),
            self.call_api(params, req, runtime)
        )

    async def general_image_generation_with_options_async(
        self,
        tmp_req: main_models.GeneralImageGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GeneralImageGenerationResponse:
        tmp_req.validate()
        request = main_models.GeneralImageGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reference_url):
            request.reference_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.reference_url, 'ReferenceUrl', 'json')
        query = {}
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.n):
            query['N'] = request.n
        if not DaraCore.is_null(request.operation):
            query['Operation'] = request.operation
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.prompt_extend):
            query['PromptExtend'] = request.prompt_extend
        if not DaraCore.is_null(request.ratio):
            query['Ratio'] = request.ratio
        if not DaraCore.is_null(request.reference_url_shrink):
            query['ReferenceUrl'] = request.reference_url_shrink
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.watermark):
            query['Watermark'] = request.watermark
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GeneralImageGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GeneralImageGenerationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def general_image_generation(
        self,
        request: main_models.GeneralImageGenerationRequest,
    ) -> main_models.GeneralImageGenerationResponse:
        runtime = RuntimeOptions()
        return self.general_image_generation_with_options(request, runtime)

    async def general_image_generation_async(
        self,
        request: main_models.GeneralImageGenerationRequest,
    ) -> main_models.GeneralImageGenerationResponse:
        runtime = RuntimeOptions()
        return await self.general_image_generation_with_options_async(request, runtime)

    def general_rephotography_detection_with_options(
        self,
        request: main_models.GeneralRephotographyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GeneralRephotographyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GeneralRephotographyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GeneralRephotographyDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def general_rephotography_detection_with_options_async(
        self,
        request: main_models.GeneralRephotographyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GeneralRephotographyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GeneralRephotographyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GeneralRephotographyDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def general_rephotography_detection(
        self,
        request: main_models.GeneralRephotographyDetectionRequest,
    ) -> main_models.GeneralRephotographyDetectionResponse:
        runtime = RuntimeOptions()
        return self.general_rephotography_detection_with_options(request, runtime)

    async def general_rephotography_detection_async(
        self,
        request: main_models.GeneralRephotographyDetectionRequest,
    ) -> main_models.GeneralRephotographyDetectionResponse:
        runtime = RuntimeOptions()
        return await self.general_rephotography_detection_with_options_async(request, runtime)

    def generate_product_content_with_options(
        self,
        request: main_models.GenerateProductContentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateProductContentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bullet_point_count):
            query['BulletPointCount'] = request.bullet_point_count
        if not DaraCore.is_null(request.content_type):
            query['ContentType'] = request.content_type
        if not DaraCore.is_null(request.enable_translation):
            query['EnableTranslation'] = request.enable_translation
        if not DaraCore.is_null(request.max_length):
            query['MaxLength'] = request.max_length
        if not DaraCore.is_null(request.min_length):
            query['MinLength'] = request.min_length
        if not DaraCore.is_null(request.operation):
            query['Operation'] = request.operation
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.product_attributes):
            query['ProductAttributes'] = request.product_attributes
        if not DaraCore.is_null(request.product_category):
            query['ProductCategory'] = request.product_category
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text):
            query['SourceText'] = request.source_text
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateProductContent',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateProductContentResponse(),
            self.call_api(params, req, runtime)
        )

    async def generate_product_content_with_options_async(
        self,
        request: main_models.GenerateProductContentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateProductContentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bullet_point_count):
            query['BulletPointCount'] = request.bullet_point_count
        if not DaraCore.is_null(request.content_type):
            query['ContentType'] = request.content_type
        if not DaraCore.is_null(request.enable_translation):
            query['EnableTranslation'] = request.enable_translation
        if not DaraCore.is_null(request.max_length):
            query['MaxLength'] = request.max_length
        if not DaraCore.is_null(request.min_length):
            query['MinLength'] = request.min_length
        if not DaraCore.is_null(request.operation):
            query['Operation'] = request.operation
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.product_attributes):
            query['ProductAttributes'] = request.product_attributes
        if not DaraCore.is_null(request.product_category):
            query['ProductCategory'] = request.product_category
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text):
            query['SourceText'] = request.source_text
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateProductContent',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateProductContentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def generate_product_content(
        self,
        request: main_models.GenerateProductContentRequest,
    ) -> main_models.GenerateProductContentResponse:
        runtime = RuntimeOptions()
        return self.generate_product_content_with_options(request, runtime)

    async def generate_product_content_async(
        self,
        request: main_models.GenerateProductContentRequest,
    ) -> main_models.GenerateProductContentResponse:
        runtime = RuntimeOptions()
        return await self.generate_product_content_with_options_async(request, runtime)

    def image_cropping_with_options(
        self,
        request: main_models.ImageCroppingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageCroppingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageCropping',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageCroppingResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_cropping_with_options_async(
        self,
        request: main_models.ImageCroppingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageCroppingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageCropping',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageCroppingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_cropping(
        self,
        request: main_models.ImageCroppingRequest,
    ) -> main_models.ImageCroppingResponse:
        runtime = RuntimeOptions()
        return self.image_cropping_with_options(request, runtime)

    async def image_cropping_async(
        self,
        request: main_models.ImageCroppingRequest,
    ) -> main_models.ImageCroppingResponse:
        runtime = RuntimeOptions()
        return await self.image_cropping_with_options_async(request, runtime)

    def image_matting_with_options(
        self,
        request: main_models.ImageMattingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageMattingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.back_ground_type):
            query['BackGroundType'] = request.back_ground_type
        if not DaraCore.is_null(request.bg_color):
            query['BgColor'] = request.bg_color
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageMatting',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageMattingResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_matting_with_options_async(
        self,
        request: main_models.ImageMattingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageMattingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.back_ground_type):
            query['BackGroundType'] = request.back_ground_type
        if not DaraCore.is_null(request.bg_color):
            query['BgColor'] = request.bg_color
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageMatting',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageMattingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_matting(
        self,
        request: main_models.ImageMattingRequest,
    ) -> main_models.ImageMattingResponse:
        runtime = RuntimeOptions()
        return self.image_matting_with_options(request, runtime)

    async def image_matting_async(
        self,
        request: main_models.ImageMattingRequest,
    ) -> main_models.ImageMattingResponse:
        runtime = RuntimeOptions()
        return await self.image_matting_with_options_async(request, runtime)

    def image_matting_async_with_options(
        self,
        request: main_models.ImageMattingAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageMattingAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.back_ground_type):
            query['BackGroundType'] = request.back_ground_type
        if not DaraCore.is_null(request.bg_color):
            query['BgColor'] = request.bg_color
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageMattingAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageMattingAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_matting_async_with_options_async(
        self,
        request: main_models.ImageMattingAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageMattingAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.back_ground_type):
            query['BackGroundType'] = request.back_ground_type
        if not DaraCore.is_null(request.bg_color):
            query['BgColor'] = request.bg_color
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageMattingAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageMattingAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_matting_async(
        self,
        request: main_models.ImageMattingAsyncRequest,
    ) -> main_models.ImageMattingAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_matting_async_with_options(request, runtime)

    async def image_matting_async_async(
        self,
        request: main_models.ImageMattingAsyncRequest,
    ) -> main_models.ImageMattingAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_matting_async_with_options_async(request, runtime)

    def image_recognition_with_options(
        self,
        tmp_req: main_models.ImageRecognitionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRecognitionResponse:
        tmp_req.validate()
        request = main_models.ImageRecognitionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_detect_elements):
            request.non_object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_detect_elements, 'NonObjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.object_detect_elements):
            request.object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_detect_elements, 'ObjectDetectElements', 'json')
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.non_object_detect_elements_shrink):
            query['NonObjectDetectElements'] = request.non_object_detect_elements_shrink
        if not DaraCore.is_null(request.object_detect_elements_shrink):
            query['ObjectDetectElements'] = request.object_detect_elements_shrink
        if not DaraCore.is_null(request.return_border_pixel):
            query['ReturnBorderPixel'] = request.return_border_pixel
        if not DaraCore.is_null(request.return_character):
            query['ReturnCharacter'] = request.return_character
        if not DaraCore.is_null(request.return_character_prop):
            query['ReturnCharacterProp'] = request.return_character_prop
        if not DaraCore.is_null(request.return_product_num):
            query['ReturnProductNum'] = request.return_product_num
        if not DaraCore.is_null(request.return_product_prop):
            query['ReturnProductProp'] = request.return_product_prop
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRecognition',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRecognitionResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_recognition_with_options_async(
        self,
        tmp_req: main_models.ImageRecognitionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRecognitionResponse:
        tmp_req.validate()
        request = main_models.ImageRecognitionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_detect_elements):
            request.non_object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_detect_elements, 'NonObjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.object_detect_elements):
            request.object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_detect_elements, 'ObjectDetectElements', 'json')
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.non_object_detect_elements_shrink):
            query['NonObjectDetectElements'] = request.non_object_detect_elements_shrink
        if not DaraCore.is_null(request.object_detect_elements_shrink):
            query['ObjectDetectElements'] = request.object_detect_elements_shrink
        if not DaraCore.is_null(request.return_border_pixel):
            query['ReturnBorderPixel'] = request.return_border_pixel
        if not DaraCore.is_null(request.return_character):
            query['ReturnCharacter'] = request.return_character
        if not DaraCore.is_null(request.return_character_prop):
            query['ReturnCharacterProp'] = request.return_character_prop
        if not DaraCore.is_null(request.return_product_num):
            query['ReturnProductNum'] = request.return_product_num
        if not DaraCore.is_null(request.return_product_prop):
            query['ReturnProductProp'] = request.return_product_prop
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRecognition',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRecognitionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_recognition(
        self,
        request: main_models.ImageRecognitionRequest,
    ) -> main_models.ImageRecognitionResponse:
        runtime = RuntimeOptions()
        return self.image_recognition_with_options(request, runtime)

    async def image_recognition_async(
        self,
        request: main_models.ImageRecognitionRequest,
    ) -> main_models.ImageRecognitionResponse:
        runtime = RuntimeOptions()
        return await self.image_recognition_with_options_async(request, runtime)

    def image_recognition_async_with_options(
        self,
        tmp_req: main_models.ImageRecognitionAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRecognitionAsyncResponse:
        tmp_req.validate()
        request = main_models.ImageRecognitionAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_detect_elements):
            request.non_object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_detect_elements, 'NonObjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.object_detect_elements):
            request.object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_detect_elements, 'ObjectDetectElements', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.non_object_detect_elements_shrink):
            query['NonObjectDetectElements'] = request.non_object_detect_elements_shrink
        if not DaraCore.is_null(request.object_detect_elements_shrink):
            query['ObjectDetectElements'] = request.object_detect_elements_shrink
        if not DaraCore.is_null(request.return_border_pixel):
            query['ReturnBorderPixel'] = request.return_border_pixel
        if not DaraCore.is_null(request.return_character):
            query['ReturnCharacter'] = request.return_character
        if not DaraCore.is_null(request.return_character_prop):
            query['ReturnCharacterProp'] = request.return_character_prop
        if not DaraCore.is_null(request.return_product_num):
            query['ReturnProductNum'] = request.return_product_num
        if not DaraCore.is_null(request.return_product_prop):
            query['ReturnProductProp'] = request.return_product_prop
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRecognitionAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRecognitionAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_recognition_async_with_options_async(
        self,
        tmp_req: main_models.ImageRecognitionAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRecognitionAsyncResponse:
        tmp_req.validate()
        request = main_models.ImageRecognitionAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_detect_elements):
            request.non_object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_detect_elements, 'NonObjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.object_detect_elements):
            request.object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_detect_elements, 'ObjectDetectElements', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.non_object_detect_elements_shrink):
            query['NonObjectDetectElements'] = request.non_object_detect_elements_shrink
        if not DaraCore.is_null(request.object_detect_elements_shrink):
            query['ObjectDetectElements'] = request.object_detect_elements_shrink
        if not DaraCore.is_null(request.return_border_pixel):
            query['ReturnBorderPixel'] = request.return_border_pixel
        if not DaraCore.is_null(request.return_character):
            query['ReturnCharacter'] = request.return_character
        if not DaraCore.is_null(request.return_character_prop):
            query['ReturnCharacterProp'] = request.return_character_prop
        if not DaraCore.is_null(request.return_product_num):
            query['ReturnProductNum'] = request.return_product_num
        if not DaraCore.is_null(request.return_product_prop):
            query['ReturnProductProp'] = request.return_product_prop
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRecognitionAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRecognitionAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_recognition_async(
        self,
        request: main_models.ImageRecognitionAsyncRequest,
    ) -> main_models.ImageRecognitionAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_recognition_async_with_options(request, runtime)

    async def image_recognition_async_async(
        self,
        request: main_models.ImageRecognitionAsyncRequest,
    ) -> main_models.ImageRecognitionAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_recognition_async_with_options_async(request, runtime)

    def image_removal_pro_with_options(
        self,
        request: main_models.ImageRemovalProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemovalProResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_):
            query['Async'] = request.async_
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemovalPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemovalProResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_removal_pro_with_options_async(
        self,
        request: main_models.ImageRemovalProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemovalProResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_):
            query['Async'] = request.async_
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemovalPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemovalProResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_removal_pro(
        self,
        request: main_models.ImageRemovalProRequest,
    ) -> main_models.ImageRemovalProResponse:
        runtime = RuntimeOptions()
        return self.image_removal_pro_with_options(request, runtime)

    async def image_removal_pro_async(
        self,
        request: main_models.ImageRemovalProRequest,
    ) -> main_models.ImageRemovalProResponse:
        runtime = RuntimeOptions()
        return await self.image_removal_pro_with_options_async(request, runtime)

    def image_removal_pro_async_with_options(
        self,
        request: main_models.ImageRemovalProAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemovalProAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemovalProAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemovalProAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_removal_pro_async_with_options_async(
        self,
        request: main_models.ImageRemovalProAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemovalProAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemovalProAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemovalProAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_removal_pro_async(
        self,
        request: main_models.ImageRemovalProAsyncRequest,
    ) -> main_models.ImageRemovalProAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_removal_pro_async_with_options(request, runtime)

    async def image_removal_pro_async_async(
        self,
        request: main_models.ImageRemovalProAsyncRequest,
    ) -> main_models.ImageRemovalProAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_removal_pro_async_with_options_async(request, runtime)

    def image_remove_with_options(
        self,
        tmp_req: main_models.ImageRemoveRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemoveResponse:
        tmp_req.validate()
        request = main_models.ImageRemoveShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_remove_elements):
            request.non_object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_remove_elements, 'NonObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.object_remove_elements):
            request.object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_remove_elements, 'ObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.user_image):
            request.user_image_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_image, 'UserImage', 'json')
        if not DaraCore.is_null(tmp_req.user_text):
            request.user_text_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_text, 'UserText', 'json')
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mask):
            query['Mask'] = request.mask
        if not DaraCore.is_null(request.non_object_remove_elements_shrink):
            query['NonObjectRemoveElements'] = request.non_object_remove_elements_shrink
        if not DaraCore.is_null(request.object_remove_elements_shrink):
            query['ObjectRemoveElements'] = request.object_remove_elements_shrink
        if not DaraCore.is_null(request.position):
            query['Position'] = request.position
        if not DaraCore.is_null(request.user_image_shrink):
            query['UserImage'] = request.user_image_shrink
        if not DaraCore.is_null(request.user_text_shrink):
            query['UserText'] = request.user_text_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemove',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemoveResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_remove_with_options_async(
        self,
        tmp_req: main_models.ImageRemoveRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemoveResponse:
        tmp_req.validate()
        request = main_models.ImageRemoveShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_remove_elements):
            request.non_object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_remove_elements, 'NonObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.object_remove_elements):
            request.object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_remove_elements, 'ObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.user_image):
            request.user_image_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_image, 'UserImage', 'json')
        if not DaraCore.is_null(tmp_req.user_text):
            request.user_text_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_text, 'UserText', 'json')
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mask):
            query['Mask'] = request.mask
        if not DaraCore.is_null(request.non_object_remove_elements_shrink):
            query['NonObjectRemoveElements'] = request.non_object_remove_elements_shrink
        if not DaraCore.is_null(request.object_remove_elements_shrink):
            query['ObjectRemoveElements'] = request.object_remove_elements_shrink
        if not DaraCore.is_null(request.position):
            query['Position'] = request.position
        if not DaraCore.is_null(request.user_image_shrink):
            query['UserImage'] = request.user_image_shrink
        if not DaraCore.is_null(request.user_text_shrink):
            query['UserText'] = request.user_text_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemove',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemoveResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_remove(
        self,
        request: main_models.ImageRemoveRequest,
    ) -> main_models.ImageRemoveResponse:
        runtime = RuntimeOptions()
        return self.image_remove_with_options(request, runtime)

    async def image_remove_async(
        self,
        request: main_models.ImageRemoveRequest,
    ) -> main_models.ImageRemoveResponse:
        runtime = RuntimeOptions()
        return await self.image_remove_with_options_async(request, runtime)

    def image_remove_async_with_options(
        self,
        tmp_req: main_models.ImageRemoveAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemoveAsyncResponse:
        tmp_req.validate()
        request = main_models.ImageRemoveAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_remove_elements):
            request.non_object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_remove_elements, 'NonObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.object_remove_elements):
            request.object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_remove_elements, 'ObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.user_image):
            request.user_image_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_image, 'UserImage', 'json')
        if not DaraCore.is_null(tmp_req.user_text):
            request.user_text_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_text, 'UserText', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mask):
            query['Mask'] = request.mask
        if not DaraCore.is_null(request.non_object_remove_elements_shrink):
            query['NonObjectRemoveElements'] = request.non_object_remove_elements_shrink
        if not DaraCore.is_null(request.object_remove_elements_shrink):
            query['ObjectRemoveElements'] = request.object_remove_elements_shrink
        if not DaraCore.is_null(request.position):
            query['Position'] = request.position
        if not DaraCore.is_null(request.user_image_shrink):
            query['UserImage'] = request.user_image_shrink
        if not DaraCore.is_null(request.user_text_shrink):
            query['UserText'] = request.user_text_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemoveAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemoveAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_remove_async_with_options_async(
        self,
        tmp_req: main_models.ImageRemoveAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageRemoveAsyncResponse:
        tmp_req.validate()
        request = main_models.ImageRemoveAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.non_object_remove_elements):
            request.non_object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.non_object_remove_elements, 'NonObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.object_remove_elements):
            request.object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_remove_elements, 'ObjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.user_image):
            request.user_image_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_image, 'UserImage', 'json')
        if not DaraCore.is_null(tmp_req.user_text):
            request.user_text_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_text, 'UserText', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.mask):
            query['Mask'] = request.mask
        if not DaraCore.is_null(request.non_object_remove_elements_shrink):
            query['NonObjectRemoveElements'] = request.non_object_remove_elements_shrink
        if not DaraCore.is_null(request.object_remove_elements_shrink):
            query['ObjectRemoveElements'] = request.object_remove_elements_shrink
        if not DaraCore.is_null(request.position):
            query['Position'] = request.position
        if not DaraCore.is_null(request.user_image_shrink):
            query['UserImage'] = request.user_image_shrink
        if not DaraCore.is_null(request.user_text_shrink):
            query['UserText'] = request.user_text_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageRemoveAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageRemoveAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_remove_async(
        self,
        request: main_models.ImageRemoveAsyncRequest,
    ) -> main_models.ImageRemoveAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_remove_async_with_options(request, runtime)

    async def image_remove_async_async(
        self,
        request: main_models.ImageRemoveAsyncRequest,
    ) -> main_models.ImageRemoveAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_remove_async_with_options_async(request, runtime)

    def image_translation_generative_async_with_options(
        self,
        request: main_models.ImageTranslationGenerativeAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationGenerativeAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_hint):
            query['DomainHint'] = request.domain_hint
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationGenerativeAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationGenerativeAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_generative_async_with_options_async(
        self,
        request: main_models.ImageTranslationGenerativeAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationGenerativeAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain_hint):
            query['DomainHint'] = request.domain_hint
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationGenerativeAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationGenerativeAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_generative_async(
        self,
        request: main_models.ImageTranslationGenerativeAsyncRequest,
    ) -> main_models.ImageTranslationGenerativeAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_translation_generative_async_with_options(request, runtime)

    async def image_translation_generative_async_async(
        self,
        request: main_models.ImageTranslationGenerativeAsyncRequest,
    ) -> main_models.ImageTranslationGenerativeAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_generative_async_with_options_async(request, runtime)

    def image_translation_plus_with_options(
        self,
        request: main_models.ImageTranslationPlusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationPlusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.domain_hint):
            body['DomainHint'] = request.domain_hint
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            body['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            body['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            body['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            body['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationPlus',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationPlusResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_plus_with_options_async(
        self,
        request: main_models.ImageTranslationPlusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationPlusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.domain_hint):
            body['DomainHint'] = request.domain_hint
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            body['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            body['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            body['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            body['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationPlus',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationPlusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_plus(
        self,
        request: main_models.ImageTranslationPlusRequest,
    ) -> main_models.ImageTranslationPlusResponse:
        runtime = RuntimeOptions()
        return self.image_translation_plus_with_options(request, runtime)

    async def image_translation_plus_async(
        self,
        request: main_models.ImageTranslationPlusRequest,
    ) -> main_models.ImageTranslationPlusResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_plus_with_options_async(request, runtime)

    def image_translation_plus_async_with_options(
        self,
        request: main_models.ImageTranslationPlusAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationPlusAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.domain_hint):
            query['DomainHint'] = request.domain_hint
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationPlusAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationPlusAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_plus_async_with_options_async(
        self,
        request: main_models.ImageTranslationPlusAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationPlusAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.domain_hint):
            query['DomainHint'] = request.domain_hint
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationPlusAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationPlusAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_plus_async(
        self,
        request: main_models.ImageTranslationPlusAsyncRequest,
    ) -> main_models.ImageTranslationPlusAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_translation_plus_async_with_options(request, runtime)

    async def image_translation_plus_async_async(
        self,
        request: main_models.ImageTranslationPlusAsyncRequest,
    ) -> main_models.ImageTranslationPlusAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_plus_async_with_options_async(request, runtime)

    def image_translation_pro_with_options(
        self,
        request: main_models.ImageTranslationProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationProResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.async_):
            body['Async'] = request.async_
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            body['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            body['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            body['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            body['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationProResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_pro_with_options_async(
        self,
        request: main_models.ImageTranslationProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationProResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.async_):
            body['Async'] = request.async_
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            body['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            body['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            body['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            body['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationProResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_pro(
        self,
        request: main_models.ImageTranslationProRequest,
    ) -> main_models.ImageTranslationProResponse:
        runtime = RuntimeOptions()
        return self.image_translation_pro_with_options(request, runtime)

    async def image_translation_pro_async(
        self,
        request: main_models.ImageTranslationProRequest,
    ) -> main_models.ImageTranslationProResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_pro_with_options_async(request, runtime)

    def image_translation_pro_async_with_options(
        self,
        request: main_models.ImageTranslationProAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationProAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationProAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationProAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_pro_async_with_options_async(
        self,
        request: main_models.ImageTranslationProAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationProAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationProAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationProAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_pro_async(
        self,
        request: main_models.ImageTranslationProAsyncRequest,
    ) -> main_models.ImageTranslationProAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_translation_pro_async_with_options(request, runtime)

    async def image_translation_pro_async_async(
        self,
        request: main_models.ImageTranslationProAsyncRequest,
    ) -> main_models.ImageTranslationProAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_pro_async_with_options_async(request, runtime)

    def image_translation_standard_with_options(
        self,
        request: main_models.ImageTranslationStandardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationStandardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationStandard',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationStandardResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_standard_with_options_async(
        self,
        request: main_models.ImageTranslationStandardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationStandardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationStandard',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationStandardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_standard(
        self,
        request: main_models.ImageTranslationStandardRequest,
    ) -> main_models.ImageTranslationStandardResponse:
        runtime = RuntimeOptions()
        return self.image_translation_standard_with_options(request, runtime)

    async def image_translation_standard_async(
        self,
        request: main_models.ImageTranslationStandardRequest,
    ) -> main_models.ImageTranslationStandardResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_standard_with_options_async(request, runtime)

    def image_translation_standard_async_with_options(
        self,
        request: main_models.ImageTranslationStandardAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationStandardAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationStandardAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationStandardAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_translation_standard_async_with_options_async(
        self,
        request: main_models.ImageTranslationStandardAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageTranslationStandardAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.use_image_editor):
            query['UseImageEditor'] = request.use_image_editor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageTranslationStandardAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageTranslationStandardAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_translation_standard_async(
        self,
        request: main_models.ImageTranslationStandardAsyncRequest,
    ) -> main_models.ImageTranslationStandardAsyncResponse:
        runtime = RuntimeOptions()
        return self.image_translation_standard_async_with_options(request, runtime)

    async def image_translation_standard_async_async(
        self,
        request: main_models.ImageTranslationStandardAsyncRequest,
    ) -> main_models.ImageTranslationStandardAsyncResponse:
        runtime = RuntimeOptions()
        return await self.image_translation_standard_async_with_options_async(request, runtime)

    def image_upscale_with_options(
        self,
        request: main_models.ImageUpscaleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageUpscaleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.upscale_factor):
            query['UpscaleFactor'] = request.upscale_factor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageUpscale',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageUpscaleResponse(),
            self.call_api(params, req, runtime)
        )

    async def image_upscale_with_options_async(
        self,
        request: main_models.ImageUpscaleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImageUpscaleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.upscale_factor):
            query['UpscaleFactor'] = request.upscale_factor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImageUpscale',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImageUpscaleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def image_upscale(
        self,
        request: main_models.ImageUpscaleRequest,
    ) -> main_models.ImageUpscaleResponse:
        runtime = RuntimeOptions()
        return self.image_upscale_with_options(request, runtime)

    async def image_upscale_async(
        self,
        request: main_models.ImageUpscaleRequest,
    ) -> main_models.ImageUpscaleResponse:
        runtime = RuntimeOptions()
        return await self.image_upscale_with_options_async(request, runtime)

    def language_detect_with_options(
        self,
        request: main_models.LanguageDetectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LanguageDetectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.source_text):
            query['SourceText'] = request.source_text
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'LanguageDetect',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LanguageDetectResponse(),
            self.call_api(params, req, runtime)
        )

    async def language_detect_with_options_async(
        self,
        request: main_models.LanguageDetectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LanguageDetectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.source_text):
            query['SourceText'] = request.source_text
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'LanguageDetect',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LanguageDetectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def language_detect(
        self,
        request: main_models.LanguageDetectRequest,
    ) -> main_models.LanguageDetectResponse:
        runtime = RuntimeOptions()
        return self.language_detect_with_options(request, runtime)

    async def language_detect_async(
        self,
        request: main_models.LanguageDetectRequest,
    ) -> main_models.LanguageDetectResponse:
        runtime = RuntimeOptions()
        return await self.language_detect_with_options_async(request, runtime)

    def listing_images_generation_with_options(
        self,
        tmp_req: main_models.ListingImagesGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListingImagesGenerationResponse:
        tmp_req.validate()
        request = main_models.ListingImagesGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_url):
            request.image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_url, 'ImageUrl', 'json')
        if not DaraCore.is_null(tmp_req.reference_image_url):
            request.reference_image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.reference_image_url, 'ReferenceImageUrl', 'json')
        query = {}
        if not DaraCore.is_null(request.first_image_white_background):
            query['FirstImageWhiteBackground'] = request.first_image_white_background
        if not DaraCore.is_null(request.image_url_shrink):
            query['ImageUrl'] = request.image_url_shrink
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.product_description):
            query['ProductDescription'] = request.product_description
        if not DaraCore.is_null(request.product_title):
            query['ProductTitle'] = request.product_title
        if not DaraCore.is_null(request.ratio):
            query['Ratio'] = request.ratio
        if not DaraCore.is_null(request.reference_image_url_shrink):
            query['ReferenceImageUrl'] = request.reference_image_url_shrink
        if not DaraCore.is_null(request.requested_image_count):
            query['RequestedImageCount'] = request.requested_image_count
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.suite_type):
            query['SuiteType'] = request.suite_type
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListingImagesGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListingImagesGenerationResponse(),
            self.call_api(params, req, runtime)
        )

    async def listing_images_generation_with_options_async(
        self,
        tmp_req: main_models.ListingImagesGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListingImagesGenerationResponse:
        tmp_req.validate()
        request = main_models.ListingImagesGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_url):
            request.image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_url, 'ImageUrl', 'json')
        if not DaraCore.is_null(tmp_req.reference_image_url):
            request.reference_image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.reference_image_url, 'ReferenceImageUrl', 'json')
        query = {}
        if not DaraCore.is_null(request.first_image_white_background):
            query['FirstImageWhiteBackground'] = request.first_image_white_background
        if not DaraCore.is_null(request.image_url_shrink):
            query['ImageUrl'] = request.image_url_shrink
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.product_description):
            query['ProductDescription'] = request.product_description
        if not DaraCore.is_null(request.product_title):
            query['ProductTitle'] = request.product_title
        if not DaraCore.is_null(request.ratio):
            query['Ratio'] = request.ratio
        if not DaraCore.is_null(request.reference_image_url_shrink):
            query['ReferenceImageUrl'] = request.reference_image_url_shrink
        if not DaraCore.is_null(request.requested_image_count):
            query['RequestedImageCount'] = request.requested_image_count
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.suite_type):
            query['SuiteType'] = request.suite_type
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListingImagesGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListingImagesGenerationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def listing_images_generation(
        self,
        request: main_models.ListingImagesGenerationRequest,
    ) -> main_models.ListingImagesGenerationResponse:
        runtime = RuntimeOptions()
        return self.listing_images_generation_with_options(request, runtime)

    async def listing_images_generation_async(
        self,
        request: main_models.ListingImagesGenerationRequest,
    ) -> main_models.ListingImagesGenerationResponse:
        runtime = RuntimeOptions()
        return await self.listing_images_generation_with_options_async(request, runtime)

    def material_inspection_with_options(
        self,
        request: main_models.MaterialInspectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MaterialInspectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_id):
            query['ApiId'] = request.api_id
        if not DaraCore.is_null(request.image_refer):
            query['ImageRefer'] = request.image_refer
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.req_id):
            query['ReqId'] = request.req_id
        if not DaraCore.is_null(request.rules):
            query['Rules'] = request.rules
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MaterialInspection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MaterialInspectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def material_inspection_with_options_async(
        self,
        request: main_models.MaterialInspectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MaterialInspectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_id):
            query['ApiId'] = request.api_id
        if not DaraCore.is_null(request.image_refer):
            query['ImageRefer'] = request.image_refer
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.req_id):
            query['ReqId'] = request.req_id
        if not DaraCore.is_null(request.rules):
            query['Rules'] = request.rules
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MaterialInspection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MaterialInspectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def material_inspection(
        self,
        request: main_models.MaterialInspectionRequest,
    ) -> main_models.MaterialInspectionResponse:
        runtime = RuntimeOptions()
        return self.material_inspection_with_options(request, runtime)

    async def material_inspection_async(
        self,
        request: main_models.MaterialInspectionRequest,
    ) -> main_models.MaterialInspectionResponse:
        runtime = RuntimeOptions()
        return await self.material_inspection_with_options_async(request, runtime)

    def merchandise_placement_detection_with_options(
        self,
        request: main_models.MerchandisePlacementDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePlacementDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_id):
            query['ApiId'] = request.api_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePlacementDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePlacementDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def merchandise_placement_detection_with_options_async(
        self,
        request: main_models.MerchandisePlacementDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePlacementDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_id):
            query['ApiId'] = request.api_id
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePlacementDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePlacementDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def merchandise_placement_detection(
        self,
        request: main_models.MerchandisePlacementDetectionRequest,
    ) -> main_models.MerchandisePlacementDetectionResponse:
        runtime = RuntimeOptions()
        return self.merchandise_placement_detection_with_options(request, runtime)

    async def merchandise_placement_detection_async(
        self,
        request: main_models.MerchandisePlacementDetectionRequest,
    ) -> main_models.MerchandisePlacementDetectionResponse:
        runtime = RuntimeOptions()
        return await self.merchandise_placement_detection_with_options_async(request, runtime)

    def merchandise_placement_detection_lite_with_options(
        self,
        request: main_models.MerchandisePlacementDetectionLiteRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePlacementDetectionLiteResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePlacementDetectionLite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePlacementDetectionLiteResponse(),
            self.call_api(params, req, runtime)
        )

    async def merchandise_placement_detection_lite_with_options_async(
        self,
        request: main_models.MerchandisePlacementDetectionLiteRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePlacementDetectionLiteResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePlacementDetectionLite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePlacementDetectionLiteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def merchandise_placement_detection_lite(
        self,
        request: main_models.MerchandisePlacementDetectionLiteRequest,
    ) -> main_models.MerchandisePlacementDetectionLiteResponse:
        runtime = RuntimeOptions()
        return self.merchandise_placement_detection_lite_with_options(request, runtime)

    async def merchandise_placement_detection_lite_async(
        self,
        request: main_models.MerchandisePlacementDetectionLiteRequest,
    ) -> main_models.MerchandisePlacementDetectionLiteResponse:
        runtime = RuntimeOptions()
        return await self.merchandise_placement_detection_lite_with_options_async(request, runtime)

    def merchandise_placement_detection_pro_with_options(
        self,
        request: main_models.MerchandisePlacementDetectionProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePlacementDetectionProResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        if not DaraCore.is_null(request.top_k):
            query['TopK'] = request.top_k
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePlacementDetectionPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePlacementDetectionProResponse(),
            self.call_api(params, req, runtime)
        )

    async def merchandise_placement_detection_pro_with_options_async(
        self,
        request: main_models.MerchandisePlacementDetectionProRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePlacementDetectionProResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.rule):
            query['Rule'] = request.rule
        if not DaraCore.is_null(request.top_k):
            query['TopK'] = request.top_k
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePlacementDetectionPro',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePlacementDetectionProResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def merchandise_placement_detection_pro(
        self,
        request: main_models.MerchandisePlacementDetectionProRequest,
    ) -> main_models.MerchandisePlacementDetectionProResponse:
        runtime = RuntimeOptions()
        return self.merchandise_placement_detection_pro_with_options(request, runtime)

    async def merchandise_placement_detection_pro_async(
        self,
        request: main_models.MerchandisePlacementDetectionProRequest,
    ) -> main_models.MerchandisePlacementDetectionProResponse:
        runtime = RuntimeOptions()
        return await self.merchandise_placement_detection_pro_with_options_async(request, runtime)

    def merchandise_price_tag_detection_with_options(
        self,
        request: main_models.MerchandisePriceTagDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePriceTagDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePriceTagDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePriceTagDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def merchandise_price_tag_detection_with_options_async(
        self,
        request: main_models.MerchandisePriceTagDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandisePriceTagDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandisePriceTagDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandisePriceTagDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def merchandise_price_tag_detection(
        self,
        request: main_models.MerchandisePriceTagDetectionRequest,
    ) -> main_models.MerchandisePriceTagDetectionResponse:
        runtime = RuntimeOptions()
        return self.merchandise_price_tag_detection_with_options(request, runtime)

    async def merchandise_price_tag_detection_async(
        self,
        request: main_models.MerchandisePriceTagDetectionRequest,
    ) -> main_models.MerchandisePriceTagDetectionResponse:
        runtime = RuntimeOptions()
        return await self.merchandise_price_tag_detection_with_options_async(request, runtime)

    def merchandise_scene_detection_with_options(
        self,
        request: main_models.MerchandiseSceneDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandiseSceneDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandiseSceneDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandiseSceneDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def merchandise_scene_detection_with_options_async(
        self,
        request: main_models.MerchandiseSceneDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MerchandiseSceneDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MerchandiseSceneDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MerchandiseSceneDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def merchandise_scene_detection(
        self,
        request: main_models.MerchandiseSceneDetectionRequest,
    ) -> main_models.MerchandiseSceneDetectionResponse:
        runtime = RuntimeOptions()
        return self.merchandise_scene_detection_with_options(request, runtime)

    async def merchandise_scene_detection_async(
        self,
        request: main_models.MerchandiseSceneDetectionRequest,
    ) -> main_models.MerchandiseSceneDetectionResponse:
        runtime = RuntimeOptions()
        return await self.merchandise_scene_detection_with_options_async(request, runtime)

    def milk_powder_can_bottom_code_rephotography_detection_with_options(
        self,
        request: main_models.MilkPowderCanBottomCodeRephotographyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MilkPowderCanBottomCodeRephotographyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MilkPowderCanBottomCodeRephotographyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MilkPowderCanBottomCodeRephotographyDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def milk_powder_can_bottom_code_rephotography_detection_with_options_async(
        self,
        request: main_models.MilkPowderCanBottomCodeRephotographyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MilkPowderCanBottomCodeRephotographyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MilkPowderCanBottomCodeRephotographyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MilkPowderCanBottomCodeRephotographyDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def milk_powder_can_bottom_code_rephotography_detection(
        self,
        request: main_models.MilkPowderCanBottomCodeRephotographyDetectionRequest,
    ) -> main_models.MilkPowderCanBottomCodeRephotographyDetectionResponse:
        runtime = RuntimeOptions()
        return self.milk_powder_can_bottom_code_rephotography_detection_with_options(request, runtime)

    async def milk_powder_can_bottom_code_rephotography_detection_async(
        self,
        request: main_models.MilkPowderCanBottomCodeRephotographyDetectionRequest,
    ) -> main_models.MilkPowderCanBottomCodeRephotographyDetectionResponse:
        runtime = RuntimeOptions()
        return await self.milk_powder_can_bottom_code_rephotography_detection_with_options_async(request, runtime)

    def milk_powder_carton_code_rephotography_detection_with_options(
        self,
        request: main_models.MilkPowderCartonCodeRephotographyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MilkPowderCartonCodeRephotographyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MilkPowderCartonCodeRephotographyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MilkPowderCartonCodeRephotographyDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def milk_powder_carton_code_rephotography_detection_with_options_async(
        self,
        request: main_models.MilkPowderCartonCodeRephotographyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MilkPowderCartonCodeRephotographyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MilkPowderCartonCodeRephotographyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MilkPowderCartonCodeRephotographyDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def milk_powder_carton_code_rephotography_detection(
        self,
        request: main_models.MilkPowderCartonCodeRephotographyDetectionRequest,
    ) -> main_models.MilkPowderCartonCodeRephotographyDetectionResponse:
        runtime = RuntimeOptions()
        return self.milk_powder_carton_code_rephotography_detection_with_options(request, runtime)

    async def milk_powder_carton_code_rephotography_detection_async(
        self,
        request: main_models.MilkPowderCartonCodeRephotographyDetectionRequest,
    ) -> main_models.MilkPowderCartonCodeRephotographyDetectionResponse:
        runtime = RuntimeOptions()
        return await self.milk_powder_carton_code_rephotography_detection_with_options_async(request, runtime)

    def package_weight_size_check_with_options(
        self,
        request: main_models.PackageWeightSizeCheckRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PackageWeightSizeCheckResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.annotated_image_url):
            query['AnnotatedImageUrl'] = request.annotated_image_url
        if not DaraCore.is_null(request.raw_image_url):
            query['RawImageUrl'] = request.raw_image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PackageWeightSizeCheck',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PackageWeightSizeCheckResponse(),
            self.call_api(params, req, runtime)
        )

    async def package_weight_size_check_with_options_async(
        self,
        request: main_models.PackageWeightSizeCheckRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PackageWeightSizeCheckResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.annotated_image_url):
            query['AnnotatedImageUrl'] = request.annotated_image_url
        if not DaraCore.is_null(request.raw_image_url):
            query['RawImageUrl'] = request.raw_image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PackageWeightSizeCheck',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PackageWeightSizeCheckResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def package_weight_size_check(
        self,
        request: main_models.PackageWeightSizeCheckRequest,
    ) -> main_models.PackageWeightSizeCheckResponse:
        runtime = RuntimeOptions()
        return self.package_weight_size_check_with_options(request, runtime)

    async def package_weight_size_check_async(
        self,
        request: main_models.PackageWeightSizeCheckRequest,
    ) -> main_models.PackageWeightSizeCheckResponse:
        runtime = RuntimeOptions()
        return await self.package_weight_size_check_with_options_async(request, runtime)

    def pet_health_analysis_with_options(
        self,
        tmp_req: main_models.PetHealthAnalysisRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PetHealthAnalysisResponse:
        tmp_req.validate()
        request = main_models.PetHealthAnalysisShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_url):
            request.image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_url, 'ImageUrl', 'json')
        query = {}
        if not DaraCore.is_null(request.image_url_shrink):
            query['ImageUrl'] = request.image_url_shrink
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.user_prompt):
            query['UserPrompt'] = request.user_prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PetHealthAnalysis',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PetHealthAnalysisResponse(),
            self.call_api(params, req, runtime)
        )

    async def pet_health_analysis_with_options_async(
        self,
        tmp_req: main_models.PetHealthAnalysisRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PetHealthAnalysisResponse:
        tmp_req.validate()
        request = main_models.PetHealthAnalysisShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.image_url):
            request.image_url_shrink = Utils.array_to_string_with_specified_style(tmp_req.image_url, 'ImageUrl', 'json')
        query = {}
        if not DaraCore.is_null(request.image_url_shrink):
            query['ImageUrl'] = request.image_url_shrink
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.user_prompt):
            query['UserPrompt'] = request.user_prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PetHealthAnalysis',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PetHealthAnalysisResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def pet_health_analysis(
        self,
        request: main_models.PetHealthAnalysisRequest,
    ) -> main_models.PetHealthAnalysisResponse:
        runtime = RuntimeOptions()
        return self.pet_health_analysis_with_options(request, runtime)

    async def pet_health_analysis_async(
        self,
        request: main_models.PetHealthAnalysisRequest,
    ) -> main_models.PetHealthAnalysisResponse:
        runtime = RuntimeOptions()
        return await self.pet_health_analysis_with_options_async(request, runtime)

    def prepaid_text_translate_with_options(
        self,
        tmp_req: main_models.PrepaidTextTranslateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PrepaidTextTranslateResponse:
        tmp_req.validate()
        request = main_models.PrepaidTextTranslateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_text_list):
            request.source_text_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_text_list, 'SourceTextList', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_name):
            body['BizName'] = request.biz_name
        if not DaraCore.is_null(request.format_type):
            body['FormatType'] = request.format_type
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text_list_shrink):
            body['SourceTextList'] = request.source_text_list_shrink
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translate_scene):
            body['TranslateScene'] = request.translate_scene
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PrepaidTextTranslate',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PrepaidTextTranslateResponse(),
            self.call_api(params, req, runtime)
        )

    async def prepaid_text_translate_with_options_async(
        self,
        tmp_req: main_models.PrepaidTextTranslateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PrepaidTextTranslateResponse:
        tmp_req.validate()
        request = main_models.PrepaidTextTranslateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_text_list):
            request.source_text_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_text_list, 'SourceTextList', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_name):
            body['BizName'] = request.biz_name
        if not DaraCore.is_null(request.format_type):
            body['FormatType'] = request.format_type
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text_list_shrink):
            body['SourceTextList'] = request.source_text_list_shrink
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translate_scene):
            body['TranslateScene'] = request.translate_scene
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PrepaidTextTranslate',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PrepaidTextTranslateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def prepaid_text_translate(
        self,
        request: main_models.PrepaidTextTranslateRequest,
    ) -> main_models.PrepaidTextTranslateResponse:
        runtime = RuntimeOptions()
        return self.prepaid_text_translate_with_options(request, runtime)

    async def prepaid_text_translate_async(
        self,
        request: main_models.PrepaidTextTranslateRequest,
    ) -> main_models.PrepaidTextTranslateResponse:
        runtime = RuntimeOptions()
        return await self.prepaid_text_translate_with_options_async(request, runtime)

    def product_hotspot_detection_with_options(
        self,
        tmp_req: main_models.ProductHotspotDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ProductHotspotDetectionResponse:
        tmp_req.validate()
        request = main_models.ProductHotspotDetectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reference_image_urls):
            request.reference_image_urls_shrink = Utils.array_to_string_with_specified_style(tmp_req.reference_image_urls, 'ReferenceImageUrls', 'json')
        query = {}
        if not DaraCore.is_null(request.reference_image_urls_shrink):
            query['ReferenceImageUrls'] = request.reference_image_urls_shrink
        if not DaraCore.is_null(request.req_id):
            query['ReqId'] = request.req_id
        if not DaraCore.is_null(request.target_image_url):
            query['TargetImageUrl'] = request.target_image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ProductHotspotDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ProductHotspotDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def product_hotspot_detection_with_options_async(
        self,
        tmp_req: main_models.ProductHotspotDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ProductHotspotDetectionResponse:
        tmp_req.validate()
        request = main_models.ProductHotspotDetectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reference_image_urls):
            request.reference_image_urls_shrink = Utils.array_to_string_with_specified_style(tmp_req.reference_image_urls, 'ReferenceImageUrls', 'json')
        query = {}
        if not DaraCore.is_null(request.reference_image_urls_shrink):
            query['ReferenceImageUrls'] = request.reference_image_urls_shrink
        if not DaraCore.is_null(request.req_id):
            query['ReqId'] = request.req_id
        if not DaraCore.is_null(request.target_image_url):
            query['TargetImageUrl'] = request.target_image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ProductHotspotDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ProductHotspotDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def product_hotspot_detection(
        self,
        request: main_models.ProductHotspotDetectionRequest,
    ) -> main_models.ProductHotspotDetectionResponse:
        runtime = RuntimeOptions()
        return self.product_hotspot_detection_with_options(request, runtime)

    async def product_hotspot_detection_async(
        self,
        request: main_models.ProductHotspotDetectionRequest,
    ) -> main_models.ProductHotspotDetectionResponse:
        runtime = RuntimeOptions()
        return await self.product_hotspot_detection_with_options_async(request, runtime)

    def product_video_generation_with_options(
        self,
        tmp_req: main_models.ProductVideoGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ProductVideoGenerationResponse:
        tmp_req.validate()
        request = main_models.ProductVideoGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.product_images):
            request.product_images_shrink = Utils.array_to_string_with_specified_style(tmp_req.product_images, 'product_images', 'json')
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['aspect_ratio'] = request.aspect_ratio
        if not DaraCore.is_null(request.audio_mode):
            query['audio_mode'] = request.audio_mode
        if not DaraCore.is_null(request.duration):
            query['duration'] = request.duration
        if not DaraCore.is_null(request.model):
            query['model'] = request.model
        if not DaraCore.is_null(request.product_images_shrink):
            query['product_images'] = request.product_images_shrink
        if not DaraCore.is_null(request.product_title):
            query['product_title'] = request.product_title
        if not DaraCore.is_null(request.resolution):
            query['resolution'] = request.resolution
        if not DaraCore.is_null(request.script):
            query['script'] = request.script
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ProductVideoGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ProductVideoGenerationResponse(),
            self.call_api(params, req, runtime)
        )

    async def product_video_generation_with_options_async(
        self,
        tmp_req: main_models.ProductVideoGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ProductVideoGenerationResponse:
        tmp_req.validate()
        request = main_models.ProductVideoGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.product_images):
            request.product_images_shrink = Utils.array_to_string_with_specified_style(tmp_req.product_images, 'product_images', 'json')
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['aspect_ratio'] = request.aspect_ratio
        if not DaraCore.is_null(request.audio_mode):
            query['audio_mode'] = request.audio_mode
        if not DaraCore.is_null(request.duration):
            query['duration'] = request.duration
        if not DaraCore.is_null(request.model):
            query['model'] = request.model
        if not DaraCore.is_null(request.product_images_shrink):
            query['product_images'] = request.product_images_shrink
        if not DaraCore.is_null(request.product_title):
            query['product_title'] = request.product_title
        if not DaraCore.is_null(request.resolution):
            query['resolution'] = request.resolution
        if not DaraCore.is_null(request.script):
            query['script'] = request.script
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ProductVideoGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ProductVideoGenerationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def product_video_generation(
        self,
        request: main_models.ProductVideoGenerationRequest,
    ) -> main_models.ProductVideoGenerationResponse:
        runtime = RuntimeOptions()
        return self.product_video_generation_with_options(request, runtime)

    async def product_video_generation_async(
        self,
        request: main_models.ProductVideoGenerationRequest,
    ) -> main_models.ProductVideoGenerationResponse:
        runtime = RuntimeOptions()
        return await self.product_video_generation_with_options_async(request, runtime)

    def query_async_task_result_with_options(
        self,
        request: main_models.QueryAsyncTaskResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAsyncTaskResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAsyncTaskResult',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAsyncTaskResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_async_task_result_with_options_async(
        self,
        request: main_models.QueryAsyncTaskResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAsyncTaskResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAsyncTaskResult',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAsyncTaskResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_async_task_result(
        self,
        request: main_models.QueryAsyncTaskResultRequest,
    ) -> main_models.QueryAsyncTaskResultResponse:
        runtime = RuntimeOptions()
        return self.query_async_task_result_with_options(request, runtime)

    async def query_async_task_result_async(
        self,
        request: main_models.QueryAsyncTaskResultRequest,
    ) -> main_models.QueryAsyncTaskResultResponse:
        runtime = RuntimeOptions()
        return await self.query_async_task_result_with_options_async(request, runtime)

    def query_display_knowledge_with_options(
        self,
        tmp_req: main_models.QueryDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.QueryDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.statuses):
            request.statuses_shrink = Utils.array_to_string_with_specified_style(tmp_req.statuses, 'Statuses', 'json')
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.sku_id):
            query['SkuId'] = request.sku_id
        if not DaraCore.is_null(request.sku_name):
            query['SkuName'] = request.sku_name
        if not DaraCore.is_null(request.statuses_shrink):
            query['Statuses'] = request.statuses_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDisplayKnowledgeResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_display_knowledge_with_options_async(
        self,
        tmp_req: main_models.QueryDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.QueryDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.statuses):
            request.statuses_shrink = Utils.array_to_string_with_specified_style(tmp_req.statuses, 'Statuses', 'json')
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.sku_id):
            query['SkuId'] = request.sku_id
        if not DaraCore.is_null(request.sku_name):
            query['SkuName'] = request.sku_name
        if not DaraCore.is_null(request.statuses_shrink):
            query['Statuses'] = request.statuses_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDisplayKnowledgeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_display_knowledge(
        self,
        request: main_models.QueryDisplayKnowledgeRequest,
    ) -> main_models.QueryDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return self.query_display_knowledge_with_options(request, runtime)

    async def query_display_knowledge_async(
        self,
        request: main_models.QueryDisplayKnowledgeRequest,
    ) -> main_models.QueryDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return await self.query_display_knowledge_with_options_async(request, runtime)

    def realtime_speech_translation_with_options(
        self,
        request: main_models.RealtimeSpeechTranslationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RealtimeSpeechTranslationResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'RealtimeSpeechTranslation',
            version = '2026-04-28',
            protocol = 'wss',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json',
            websocket_sub_protocol = 'general'
        )
        res = main_models.RealtimeSpeechTranslationResponse()
        tmp = self.call_api(params, req, runtime)
        if not DaraCore.is_null(tmp.get('webSocketClient')):
            res.web_socket_client = WebSocketUtilsClient.create_web_socket_client(tmp.get('webSocketClient'))
        return res

    async def realtime_speech_translation_with_options_async(
        self,
        request: main_models.RealtimeSpeechTranslationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RealtimeSpeechTranslationResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'RealtimeSpeechTranslation',
            version = '2026-04-28',
            protocol = 'wss',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json',
            websocket_sub_protocol = 'general'
        )
        res = main_models.RealtimeSpeechTranslationResponse()
        tmp = await self.call_api_async(params, req, runtime)
        if not DaraCore.is_null(tmp.get('webSocketClient')):
            res.web_socket_client = WebSocketUtilsClient.create_web_socket_client(tmp.get('webSocketClient'))
        return res

    def realtime_speech_translation(
        self,
        request: main_models.RealtimeSpeechTranslationRequest,
    ) -> main_models.RealtimeSpeechTranslationResponse:
        runtime = RuntimeOptions()
        return self.realtime_speech_translation_with_options(request, runtime)

    async def realtime_speech_translation_async(
        self,
        request: main_models.RealtimeSpeechTranslationRequest,
    ) -> main_models.RealtimeSpeechTranslationResponse:
        runtime = RuntimeOptions()
        return await self.realtime_speech_translation_with_options_async(request, runtime)

    def size_chart_detect_with_options(
        self,
        request: main_models.SizeChartDetectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SizeChartDetectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.threshold):
            query['Threshold'] = request.threshold
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SizeChartDetect',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SizeChartDetectResponse(),
            self.call_api(params, req, runtime)
        )

    async def size_chart_detect_with_options_async(
        self,
        request: main_models.SizeChartDetectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SizeChartDetectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.threshold):
            query['Threshold'] = request.threshold
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SizeChartDetect',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SizeChartDetectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def size_chart_detect(
        self,
        request: main_models.SizeChartDetectRequest,
    ) -> main_models.SizeChartDetectResponse:
        runtime = RuntimeOptions()
        return self.size_chart_detect_with_options(request, runtime)

    async def size_chart_detect_async(
        self,
        request: main_models.SizeChartDetectRequest,
    ) -> main_models.SizeChartDetectResponse:
        runtime = RuntimeOptions()
        return await self.size_chart_detect_with_options_async(request, runtime)

    def size_chart_extract_with_options(
        self,
        tmp_req: main_models.SizeChartExtractRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SizeChartExtractResponse:
        tmp_req.validate()
        request = main_models.SizeChartExtractShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.column_name_list):
            request.column_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.column_name_list, 'ColumnNameList', 'json')
        query = {}
        if not DaraCore.is_null(request.column_name_list_shrink):
            query['ColumnNameList'] = request.column_name_list_shrink
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.language_model):
            query['LanguageModel'] = request.language_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SizeChartExtract',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SizeChartExtractResponse(),
            self.call_api(params, req, runtime)
        )

    async def size_chart_extract_with_options_async(
        self,
        tmp_req: main_models.SizeChartExtractRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SizeChartExtractResponse:
        tmp_req.validate()
        request = main_models.SizeChartExtractShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.column_name_list):
            request.column_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.column_name_list, 'ColumnNameList', 'json')
        query = {}
        if not DaraCore.is_null(request.column_name_list_shrink):
            query['ColumnNameList'] = request.column_name_list_shrink
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.language_model):
            query['LanguageModel'] = request.language_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SizeChartExtract',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SizeChartExtractResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def size_chart_extract(
        self,
        request: main_models.SizeChartExtractRequest,
    ) -> main_models.SizeChartExtractResponse:
        runtime = RuntimeOptions()
        return self.size_chart_extract_with_options(request, runtime)

    async def size_chart_extract_async(
        self,
        request: main_models.SizeChartExtractRequest,
    ) -> main_models.SizeChartExtractResponse:
        runtime = RuntimeOptions()
        return await self.size_chart_extract_with_options_async(request, runtime)

    def size_chart_extract_async_with_options(
        self,
        tmp_req: main_models.SizeChartExtractAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SizeChartExtractAsyncResponse:
        tmp_req.validate()
        request = main_models.SizeChartExtractAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.column_name_list):
            request.column_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.column_name_list, 'ColumnNameList', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.column_name_list_shrink):
            query['ColumnNameList'] = request.column_name_list_shrink
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.language_model):
            query['LanguageModel'] = request.language_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SizeChartExtractAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SizeChartExtractAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def size_chart_extract_async_with_options_async(
        self,
        tmp_req: main_models.SizeChartExtractAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SizeChartExtractAsyncResponse:
        tmp_req.validate()
        request = main_models.SizeChartExtractAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.column_name_list):
            request.column_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.column_name_list, 'ColumnNameList', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.column_name_list_shrink):
            query['ColumnNameList'] = request.column_name_list_shrink
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.language_model):
            query['LanguageModel'] = request.language_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SizeChartExtractAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SizeChartExtractAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def size_chart_extract_async(
        self,
        request: main_models.SizeChartExtractAsyncRequest,
    ) -> main_models.SizeChartExtractAsyncResponse:
        runtime = RuntimeOptions()
        return self.size_chart_extract_async_with_options(request, runtime)

    async def size_chart_extract_async_async(
        self,
        request: main_models.SizeChartExtractAsyncRequest,
    ) -> main_models.SizeChartExtractAsyncResponse:
        runtime = RuntimeOptions()
        return await self.size_chart_extract_async_with_options_async(request, runtime)

    def storefront_scene_recognition_with_options(
        self,
        request: main_models.StorefrontSceneRecognitionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StorefrontSceneRecognitionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StorefrontSceneRecognition',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StorefrontSceneRecognitionResponse(),
            self.call_api(params, req, runtime)
        )

    async def storefront_scene_recognition_with_options_async(
        self,
        request: main_models.StorefrontSceneRecognitionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StorefrontSceneRecognitionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StorefrontSceneRecognition',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StorefrontSceneRecognitionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def storefront_scene_recognition(
        self,
        request: main_models.StorefrontSceneRecognitionRequest,
    ) -> main_models.StorefrontSceneRecognitionResponse:
        runtime = RuntimeOptions()
        return self.storefront_scene_recognition_with_options(request, runtime)

    async def storefront_scene_recognition_async(
        self,
        request: main_models.StorefrontSceneRecognitionRequest,
    ) -> main_models.StorefrontSceneRecognitionResponse:
        runtime = RuntimeOptions()
        return await self.storefront_scene_recognition_with_options_async(request, runtime)

    def submit_product_match_with_options(
        self,
        request: main_models.SubmitProductMatchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitProductMatchResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.brand_name):
            query['BrandName'] = request.brand_name
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.item_id):
            query['ItemId'] = request.item_id
        if not DaraCore.is_null(request.product_url):
            query['ProductUrl'] = request.product_url
        if not DaraCore.is_null(request.shop_name):
            query['ShopName'] = request.shop_name
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitProductMatch',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitProductMatchResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_product_match_with_options_async(
        self,
        request: main_models.SubmitProductMatchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitProductMatchResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.brand_name):
            query['BrandName'] = request.brand_name
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.item_id):
            query['ItemId'] = request.item_id
        if not DaraCore.is_null(request.product_url):
            query['ProductUrl'] = request.product_url
        if not DaraCore.is_null(request.shop_name):
            query['ShopName'] = request.shop_name
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitProductMatch',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitProductMatchResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_product_match(
        self,
        request: main_models.SubmitProductMatchRequest,
    ) -> main_models.SubmitProductMatchResponse:
        runtime = RuntimeOptions()
        return self.submit_product_match_with_options(request, runtime)

    async def submit_product_match_async(
        self,
        request: main_models.SubmitProductMatchRequest,
    ) -> main_models.SubmitProductMatchResponse:
        runtime = RuntimeOptions()
        return await self.submit_product_match_with_options_async(request, runtime)

    def text_correct_with_options(
        self,
        request: main_models.TextCorrectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TextCorrectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text):
            query['SourceText'] = request.source_text
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TextCorrect',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TextCorrectResponse(),
            self.call_api(params, req, runtime)
        )

    async def text_correct_with_options_async(
        self,
        request: main_models.TextCorrectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TextCorrectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text):
            query['SourceText'] = request.source_text
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TextCorrect',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TextCorrectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def text_correct(
        self,
        request: main_models.TextCorrectRequest,
    ) -> main_models.TextCorrectResponse:
        runtime = RuntimeOptions()
        return self.text_correct_with_options(request, runtime)

    async def text_correct_async(
        self,
        request: main_models.TextCorrectRequest,
    ) -> main_models.TextCorrectResponse:
        runtime = RuntimeOptions()
        return await self.text_correct_with_options_async(request, runtime)

    def text_translate_with_options(
        self,
        tmp_req: main_models.TextTranslateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TextTranslateResponse:
        tmp_req.validate()
        request = main_models.TextTranslateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_text_list):
            request.source_text_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_text_list, 'SourceTextList', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_name):
            body['BizName'] = request.biz_name
        if not DaraCore.is_null(request.format_type):
            body['FormatType'] = request.format_type
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text_list_shrink):
            body['SourceTextList'] = request.source_text_list_shrink
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translate_scene):
            body['TranslateScene'] = request.translate_scene
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TextTranslate',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TextTranslateResponse(),
            self.call_api(params, req, runtime)
        )

    async def text_translate_with_options_async(
        self,
        tmp_req: main_models.TextTranslateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TextTranslateResponse:
        tmp_req.validate()
        request = main_models.TextTranslateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_text_list):
            request.source_text_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_text_list, 'SourceTextList', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_name):
            body['BizName'] = request.biz_name
        if not DaraCore.is_null(request.format_type):
            body['FormatType'] = request.format_type
        if not DaraCore.is_null(request.glossary):
            body['Glossary'] = request.glossary
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text_list_shrink):
            body['SourceTextList'] = request.source_text_list_shrink
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translate_scene):
            body['TranslateScene'] = request.translate_scene
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TextTranslate',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TextTranslateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def text_translate(
        self,
        request: main_models.TextTranslateRequest,
    ) -> main_models.TextTranslateResponse:
        runtime = RuntimeOptions()
        return self.text_translate_with_options(request, runtime)

    async def text_translate_async(
        self,
        request: main_models.TextTranslateRequest,
    ) -> main_models.TextTranslateResponse:
        runtime = RuntimeOptions()
        return await self.text_translate_with_options_async(request, runtime)

    def text_translate_async_with_options(
        self,
        tmp_req: main_models.TextTranslateAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TextTranslateAsyncResponse:
        tmp_req.validate()
        request = main_models.TextTranslateAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_text_list):
            request.source_text_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_text_list, 'SourceTextList', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.biz_name):
            query['BizName'] = request.biz_name
        if not DaraCore.is_null(request.format_type):
            query['FormatType'] = request.format_type
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text_list_shrink):
            query['SourceTextList'] = request.source_text_list_shrink
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translate_scene):
            query['TranslateScene'] = request.translate_scene
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TextTranslateAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TextTranslateAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def text_translate_async_with_options_async(
        self,
        tmp_req: main_models.TextTranslateAsyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TextTranslateAsyncResponse:
        tmp_req.validate()
        request = main_models.TextTranslateAsyncShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_text_list):
            request.source_text_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_text_list, 'SourceTextList', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_id):
            query['BizId'] = request.biz_id
        if not DaraCore.is_null(request.biz_name):
            query['BizName'] = request.biz_name
        if not DaraCore.is_null(request.format_type):
            query['FormatType'] = request.format_type
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.source_text_list_shrink):
            query['SourceTextList'] = request.source_text_list_shrink
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.translate_scene):
            query['TranslateScene'] = request.translate_scene
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TextTranslateAsync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TextTranslateAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def text_translate_async(
        self,
        request: main_models.TextTranslateAsyncRequest,
    ) -> main_models.TextTranslateAsyncResponse:
        runtime = RuntimeOptions()
        return self.text_translate_async_with_options(request, runtime)

    async def text_translate_async_async(
        self,
        request: main_models.TextTranslateAsyncRequest,
    ) -> main_models.TextTranslateAsyncResponse:
        runtime = RuntimeOptions()
        return await self.text_translate_async_with_options_async(request, runtime)

    def update_display_knowledge_with_options(
        self,
        tmp_req: main_models.UpdateDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.UpdateDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.records):
            request.records_shrink = Utils.array_to_string_with_specified_style(tmp_req.records, 'Records', 'json')
        query = {}
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.records_shrink):
            query['Records'] = request.records_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDisplayKnowledgeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_display_knowledge_with_options_async(
        self,
        tmp_req: main_models.UpdateDisplayKnowledgeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDisplayKnowledgeResponse:
        tmp_req.validate()
        request = main_models.UpdateDisplayKnowledgeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.records):
            request.records_shrink = Utils.array_to_string_with_specified_style(tmp_req.records, 'Records', 'json')
        query = {}
        if not DaraCore.is_null(request.rag_id):
            query['RagId'] = request.rag_id
        if not DaraCore.is_null(request.records_shrink):
            query['Records'] = request.records_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDisplayKnowledge',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDisplayKnowledgeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_display_knowledge(
        self,
        request: main_models.UpdateDisplayKnowledgeRequest,
    ) -> main_models.UpdateDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return self.update_display_knowledge_with_options(request, runtime)

    async def update_display_knowledge_async(
        self,
        request: main_models.UpdateDisplayKnowledgeRequest,
    ) -> main_models.UpdateDisplayKnowledgeResponse:
        runtime = RuntimeOptions()
        return await self.update_display_knowledge_with_options_async(request, runtime)

    def vacancy_detection_with_options(
        self,
        request: main_models.VacancyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VacancyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.user_prompt):
            query['UserPrompt'] = request.user_prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VacancyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VacancyDetectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def vacancy_detection_with_options_async(
        self,
        request: main_models.VacancyDetectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VacancyDetectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.user_prompt):
            query['UserPrompt'] = request.user_prompt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VacancyDetection',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VacancyDetectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def vacancy_detection(
        self,
        request: main_models.VacancyDetectionRequest,
    ) -> main_models.VacancyDetectionResponse:
        runtime = RuntimeOptions()
        return self.vacancy_detection_with_options(request, runtime)

    async def vacancy_detection_async(
        self,
        request: main_models.VacancyDetectionRequest,
    ) -> main_models.VacancyDetectionResponse:
        runtime = RuntimeOptions()
        return await self.vacancy_detection_with_options_async(request, runtime)

    def vacancy_detection_sync_with_options(
        self,
        request: main_models.VacancyDetectionSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VacancyDetectionSyncResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image):
            body['Image'] = request.image
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VacancyDetectionSync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VacancyDetectionSyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def vacancy_detection_sync_with_options_async(
        self,
        request: main_models.VacancyDetectionSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VacancyDetectionSyncResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image):
            body['Image'] = request.image
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VacancyDetectionSync',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VacancyDetectionSyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def vacancy_detection_sync(
        self,
        request: main_models.VacancyDetectionSyncRequest,
    ) -> main_models.VacancyDetectionSyncResponse:
        runtime = RuntimeOptions()
        return self.vacancy_detection_sync_with_options(request, runtime)

    async def vacancy_detection_sync_async(
        self,
        request: main_models.VacancyDetectionSyncRequest,
    ) -> main_models.VacancyDetectionSyncResponse:
        runtime = RuntimeOptions()
        return await self.vacancy_detection_sync_with_options_async(request, runtime)

    def video_generation_with_options(
        self,
        tmp_req: main_models.VideoGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VideoGenerationResponse:
        tmp_req.validate()
        request = main_models.VideoGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input):
            request.input_shrink = Utils.array_to_string_with_specified_style(tmp_req.input, 'Input', 'json')
        if not DaraCore.is_null(tmp_req.intent):
            request.intent_shrink = Utils.array_to_string_with_specified_style(tmp_req.intent, 'Intent', 'json')
        if not DaraCore.is_null(tmp_req.output):
            request.output_shrink = Utils.array_to_string_with_specified_style(tmp_req.output, 'Output', 'json')
        query = {}
        if not DaraCore.is_null(request.input_shrink):
            query['Input'] = request.input_shrink
        if not DaraCore.is_null(request.intent_shrink):
            query['Intent'] = request.intent_shrink
        if not DaraCore.is_null(request.output_shrink):
            query['Output'] = request.output_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VideoGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VideoGenerationResponse(),
            self.call_api(params, req, runtime)
        )

    async def video_generation_with_options_async(
        self,
        tmp_req: main_models.VideoGenerationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VideoGenerationResponse:
        tmp_req.validate()
        request = main_models.VideoGenerationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input):
            request.input_shrink = Utils.array_to_string_with_specified_style(tmp_req.input, 'Input', 'json')
        if not DaraCore.is_null(tmp_req.intent):
            request.intent_shrink = Utils.array_to_string_with_specified_style(tmp_req.intent, 'Intent', 'json')
        if not DaraCore.is_null(tmp_req.output):
            request.output_shrink = Utils.array_to_string_with_specified_style(tmp_req.output, 'Output', 'json')
        query = {}
        if not DaraCore.is_null(request.input_shrink):
            query['Input'] = request.input_shrink
        if not DaraCore.is_null(request.intent_shrink):
            query['Intent'] = request.intent_shrink
        if not DaraCore.is_null(request.output_shrink):
            query['Output'] = request.output_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VideoGeneration',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VideoGenerationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def video_generation(
        self,
        request: main_models.VideoGenerationRequest,
    ) -> main_models.VideoGenerationResponse:
        runtime = RuntimeOptions()
        return self.video_generation_with_options(request, runtime)

    async def video_generation_async(
        self,
        request: main_models.VideoGenerationRequest,
    ) -> main_models.VideoGenerationResponse:
        runtime = RuntimeOptions()
        return await self.video_generation_with_options_async(request, runtime)

    def video_translation_with_options(
        self,
        tmp_req: main_models.VideoTranslationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VideoTranslationResponse:
        tmp_req.validate()
        request = main_models.VideoTranslationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.capabilities):
            request.capabilities_shrink = Utils.array_to_string_with_specified_style(tmp_req.capabilities, 'Capabilities', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_code):
            query['BizCode'] = request.biz_code
        if not DaraCore.is_null(request.enable_lip_sync):
            query['EnableLipSync'] = request.enable_lip_sync
        if not DaraCore.is_null(request.enhance_speech_clarity):
            query['EnhanceSpeechClarity'] = request.enhance_speech_clarity
        if not DaraCore.is_null(request.erase_only):
            query['EraseOnly'] = request.erase_only
        if not DaraCore.is_null(request.remove_logo):
            query['RemoveLogo'] = request.remove_logo
        if not DaraCore.is_null(request.subtitle_mode):
            query['SubtitleMode'] = request.subtitle_mode
        body = {}
        if not DaraCore.is_null(request.capabilities_shrink):
            body['Capabilities'] = request.capabilities_shrink
        if not DaraCore.is_null(request.enable_quality_check):
            body['EnableQualityCheck'] = request.enable_quality_check
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.video_url):
            body['VideoUrl'] = request.video_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VideoTranslation',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VideoTranslationResponse(),
            self.call_api(params, req, runtime)
        )

    async def video_translation_with_options_async(
        self,
        tmp_req: main_models.VideoTranslationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VideoTranslationResponse:
        tmp_req.validate()
        request = main_models.VideoTranslationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.capabilities):
            request.capabilities_shrink = Utils.array_to_string_with_specified_style(tmp_req.capabilities, 'Capabilities', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_code):
            query['BizCode'] = request.biz_code
        if not DaraCore.is_null(request.enable_lip_sync):
            query['EnableLipSync'] = request.enable_lip_sync
        if not DaraCore.is_null(request.enhance_speech_clarity):
            query['EnhanceSpeechClarity'] = request.enhance_speech_clarity
        if not DaraCore.is_null(request.erase_only):
            query['EraseOnly'] = request.erase_only
        if not DaraCore.is_null(request.remove_logo):
            query['RemoveLogo'] = request.remove_logo
        if not DaraCore.is_null(request.subtitle_mode):
            query['SubtitleMode'] = request.subtitle_mode
        body = {}
        if not DaraCore.is_null(request.capabilities_shrink):
            body['Capabilities'] = request.capabilities_shrink
        if not DaraCore.is_null(request.enable_quality_check):
            body['EnableQualityCheck'] = request.enable_quality_check
        if not DaraCore.is_null(request.source_language):
            body['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_language):
            body['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.video_url):
            body['VideoUrl'] = request.video_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VideoTranslation',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VideoTranslationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def video_translation(
        self,
        request: main_models.VideoTranslationRequest,
    ) -> main_models.VideoTranslationResponse:
        runtime = RuntimeOptions()
        return self.video_translation_with_options(request, runtime)

    async def video_translation_async(
        self,
        request: main_models.VideoTranslationRequest,
    ) -> main_models.VideoTranslationResponse:
        runtime = RuntimeOptions()
        return await self.video_translation_with_options_async(request, runtime)

    def virtual_try_on_with_options(
        self,
        request: main_models.VirtualTryOnRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VirtualTryOnResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cloth_image_url):
            query['ClothImageUrl'] = request.cloth_image_url
        if not DaraCore.is_null(request.cloth_type):
            query['ClothType'] = request.cloth_type
        if not DaraCore.is_null(request.model_image_url):
            query['ModelImageUrl'] = request.model_image_url
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VirtualTryOn',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VirtualTryOnResponse(),
            self.call_api(params, req, runtime)
        )

    async def virtual_try_on_with_options_async(
        self,
        request: main_models.VirtualTryOnRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VirtualTryOnResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cloth_image_url):
            query['ClothImageUrl'] = request.cloth_image_url
        if not DaraCore.is_null(request.cloth_type):
            query['ClothType'] = request.cloth_type
        if not DaraCore.is_null(request.model_image_url):
            query['ModelImageUrl'] = request.model_image_url
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VirtualTryOn',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VirtualTryOnResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def virtual_try_on(
        self,
        request: main_models.VirtualTryOnRequest,
    ) -> main_models.VirtualTryOnResponse:
        runtime = RuntimeOptions()
        return self.virtual_try_on_with_options(request, runtime)

    async def virtual_try_on_async(
        self,
        request: main_models.VirtualTryOnRequest,
    ) -> main_models.VirtualTryOnResponse:
        runtime = RuntimeOptions()
        return await self.virtual_try_on_with_options_async(request, runtime)

    def vision_flow_with_options(
        self,
        tmp_req: main_models.VisionFlowRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VisionFlowResponse:
        tmp_req.validate()
        request = main_models.VisionFlowShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ability):
            request.ability_shrink = Utils.array_to_string_with_specified_style(tmp_req.ability, 'Ability', 'json')
        if not DaraCore.is_null(tmp_req.nonobject_detect_elements):
            request.nonobject_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.nonobject_detect_elements, 'NonobjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.nonobject_remove_elements):
            request.nonobject_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.nonobject_remove_elements, 'NonobjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.object_detect_elements):
            request.object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_detect_elements, 'ObjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.object_remove_elements):
            request.object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_remove_elements, 'ObjectRemoveElements', 'json')
        query = {}
        if not DaraCore.is_null(request.ability_shrink):
            query['Ability'] = request.ability_shrink
        if not DaraCore.is_null(request.back_ground_type):
            query['BackGroundType'] = request.back_ground_type
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.is_filter):
            query['IsFilter'] = request.is_filter
        if not DaraCore.is_null(request.mask):
            query['Mask'] = request.mask
        if not DaraCore.is_null(request.nonobject_detect_elements_shrink):
            query['NonobjectDetectElements'] = request.nonobject_detect_elements_shrink
        if not DaraCore.is_null(request.nonobject_remove_elements_shrink):
            query['NonobjectRemoveElements'] = request.nonobject_remove_elements_shrink
        if not DaraCore.is_null(request.object_detect_elements_shrink):
            query['ObjectDetectElements'] = request.object_detect_elements_shrink
        if not DaraCore.is_null(request.object_remove_elements_shrink):
            query['ObjectRemoveElements'] = request.object_remove_elements_shrink
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.upscale_factor):
            query['UpscaleFactor'] = request.upscale_factor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VisionFlow',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VisionFlowResponse(),
            self.call_api(params, req, runtime)
        )

    async def vision_flow_with_options_async(
        self,
        tmp_req: main_models.VisionFlowRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VisionFlowResponse:
        tmp_req.validate()
        request = main_models.VisionFlowShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.ability):
            request.ability_shrink = Utils.array_to_string_with_specified_style(tmp_req.ability, 'Ability', 'json')
        if not DaraCore.is_null(tmp_req.nonobject_detect_elements):
            request.nonobject_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.nonobject_detect_elements, 'NonobjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.nonobject_remove_elements):
            request.nonobject_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.nonobject_remove_elements, 'NonobjectRemoveElements', 'json')
        if not DaraCore.is_null(tmp_req.object_detect_elements):
            request.object_detect_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_detect_elements, 'ObjectDetectElements', 'json')
        if not DaraCore.is_null(tmp_req.object_remove_elements):
            request.object_remove_elements_shrink = Utils.array_to_string_with_specified_style(tmp_req.object_remove_elements, 'ObjectRemoveElements', 'json')
        query = {}
        if not DaraCore.is_null(request.ability_shrink):
            query['Ability'] = request.ability_shrink
        if not DaraCore.is_null(request.back_ground_type):
            query['BackGroundType'] = request.back_ground_type
        if not DaraCore.is_null(request.glossary):
            query['Glossary'] = request.glossary
        if not DaraCore.is_null(request.image_url):
            query['ImageUrl'] = request.image_url
        if not DaraCore.is_null(request.including_product_area):
            query['IncludingProductArea'] = request.including_product_area
        if not DaraCore.is_null(request.is_filter):
            query['IsFilter'] = request.is_filter
        if not DaraCore.is_null(request.mask):
            query['Mask'] = request.mask
        if not DaraCore.is_null(request.nonobject_detect_elements_shrink):
            query['NonobjectDetectElements'] = request.nonobject_detect_elements_shrink
        if not DaraCore.is_null(request.nonobject_remove_elements_shrink):
            query['NonobjectRemoveElements'] = request.nonobject_remove_elements_shrink
        if not DaraCore.is_null(request.object_detect_elements_shrink):
            query['ObjectDetectElements'] = request.object_detect_elements_shrink
        if not DaraCore.is_null(request.object_remove_elements_shrink):
            query['ObjectRemoveElements'] = request.object_remove_elements_shrink
        if not DaraCore.is_null(request.source_language):
            query['SourceLanguage'] = request.source_language
        if not DaraCore.is_null(request.target_height):
            query['TargetHeight'] = request.target_height
        if not DaraCore.is_null(request.target_language):
            query['TargetLanguage'] = request.target_language
        if not DaraCore.is_null(request.target_width):
            query['TargetWidth'] = request.target_width
        if not DaraCore.is_null(request.translating_brand_in_the_product):
            query['TranslatingBrandInTheProduct'] = request.translating_brand_in_the_product
        if not DaraCore.is_null(request.upscale_factor):
            query['UpscaleFactor'] = request.upscale_factor
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VisionFlow',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VisionFlowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def vision_flow(
        self,
        request: main_models.VisionFlowRequest,
    ) -> main_models.VisionFlowResponse:
        runtime = RuntimeOptions()
        return self.vision_flow_with_options(request, runtime)

    async def vision_flow_async(
        self,
        request: main_models.VisionFlowRequest,
    ) -> main_models.VisionFlowResponse:
        runtime = RuntimeOptions()
        return await self.vision_flow_with_options_async(request, runtime)
