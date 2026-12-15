# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_dtsai20260401 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import exceptions as open_api_exceptions
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore
from darabonba.core import DaraCore as DaraCore
from darabonba.exceptions import UnretryableException
from darabonba.policy.retry import RetryPolicyContext
from darabonba.request import DaraRequest
from darabonba.runtime import RuntimeOptions
from darabonba.utils.form import FileField
from darabonba.utils.form import Form as DaraForm
from darabonba.utils.stream import Stream as DaraStream
from darabonba.utils.xml import XML as DaraXML

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'DtsAI'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('dtsai', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

    def _post_ossobject(
        self,
        bucket_name: str,
        form: dict,
        runtime: RuntimeOptions,
    ) -> dict:
        _runtime = {
            'key': runtime.key or self._key,
            'cert': runtime.cert or self._cert,
            'ca': runtime.ca or self._ca,
            'readTimeout': DaraCore.to_number(runtime.read_timeout or self._read_timeout),
            'connectTimeout': DaraCore.to_number(runtime.connect_timeout or self._connect_timeout),
            'httpProxy': runtime.http_proxy or self._http_proxy,
            'httpsProxy': runtime.https_proxy or self._https_proxy,
            'noProxy': runtime.no_proxy or self._no_proxy,
            'socks5Proxy': runtime.socks_5proxy or self._socks_5proxy,
            'socks5NetWork': runtime.socks_5net_work or self._socks_5net_work,
            'maxIdleConns': DaraCore.to_number(runtime.max_idle_conns or self._max_idle_conns),
            'retryOptions': self._retry_options,
            'ignoreSSL': bool(runtime.ignore_ssl or False),
            'tlsMinVersion': self._tls_min_version,
        }
        _last_request = None
        _last_response = None
        _retries_attempted = 0
        _context = RetryPolicyContext(
            retries_attempted= _retries_attempted
        )
        while DaraCore.should_retry(_runtime.get('retryOptions'), _context):
            if _retries_attempted > 0:
                _backoff_time = DaraCore.get_backoff_time(_runtime.get('retryOptions'), _context)
                if _backoff_time > 0:
                    DaraCore.sleep(_backoff_time)
            _retries_attempted = _retries_attempted + 1
            try:
                _request = DaraRequest()
                boundary = DaraForm.get_boundary()
                tmp = str(form.get("host"))
                host = f'{bucket_name}.{tmp}'
                _request.protocol = 'HTTPS'
                _request.method = 'POST'
                _request.pathname = f'/'
                _request.headers = {
                    'host': host,
                    'date': Utils.get_date_utcstring(),
                    'user-agent': Utils.get_user_agent('')
                }
                _request.headers["content-type"] = f'multipart/form-data; boundary={boundary}'
                _request.body = DaraForm.to_file_form(form, boundary)
                _last_request = _request
                _response = DaraCore.do_action(_request, _runtime)
                _last_response = _response
                resp_map = None
                body_str = DaraStream.read_as_string(_response.body)
                if (_response.status_code >= 400) and (_response.status_code < 600):
                    resp_map = DaraXML.parse_xml(body_str, None)
                    err = resp_map.get("Error")
                    raise open_api_exceptions.ClientException(
                        code = str(err.get("Code")),
                        message = str(err.get("Message")),
                        data = {
                            'httpCode': _response.status_code,
                            'requestId': str(err.get("RequestId")),
                            'hostId': str(err.get("HostId"))
                        }
                    )
                resp_map = DaraXML.parse_xml(body_str, None)
                return DaraCore.merge({}, resp_map)
            except Exception as e:
                _context = RetryPolicyContext(
                    retries_attempted= _retries_attempted,
                    http_request = _last_request,
                    http_response = _last_response,
                    exception = e
                )
                continue
        raise UnretryableException(_context)

    async def _post_ossobject_async(
        self,
        bucket_name: str,
        form: dict,
        runtime: RuntimeOptions,
    ) -> dict:
        _runtime = {
            'key': runtime.key or self._key,
            'cert': runtime.cert or self._cert,
            'ca': runtime.ca or self._ca,
            'readTimeout': DaraCore.to_number(runtime.read_timeout or self._read_timeout),
            'connectTimeout': DaraCore.to_number(runtime.connect_timeout or self._connect_timeout),
            'httpProxy': runtime.http_proxy or self._http_proxy,
            'httpsProxy': runtime.https_proxy or self._https_proxy,
            'noProxy': runtime.no_proxy or self._no_proxy,
            'socks5Proxy': runtime.socks_5proxy or self._socks_5proxy,
            'socks5NetWork': runtime.socks_5net_work or self._socks_5net_work,
            'maxIdleConns': DaraCore.to_number(runtime.max_idle_conns or self._max_idle_conns),
            'retryOptions': self._retry_options,
            'ignoreSSL': bool(runtime.ignore_ssl or False),
            'tlsMinVersion': self._tls_min_version,
        }
        _last_request = None
        _last_response = None
        _retries_attempted = 0
        _context = RetryPolicyContext(
            retries_attempted= _retries_attempted
        )
        while DaraCore.should_retry(_runtime.get('retryOptions'), _context):
            if _retries_attempted > 0:
                _backoff_time = DaraCore.get_backoff_time(_runtime.get('retryOptions'), _context)
                if _backoff_time > 0:
                    DaraCore.sleep(_backoff_time)
            _retries_attempted = _retries_attempted + 1
            try:
                _request = DaraRequest()
                boundary = DaraForm.get_boundary()
                tmp = str(form.get("host"))
                host = f'{bucket_name}.{tmp}'
                _request.protocol = 'HTTPS'
                _request.method = 'POST'
                _request.pathname = f'/'
                _request.headers = {
                    'host': host,
                    'date': Utils.get_date_utcstring(),
                    'user-agent': Utils.get_user_agent('')
                }
                _request.headers["content-type"] = f'multipart/form-data; boundary={boundary}'
                _request.body = DaraForm.to_file_form(form, boundary)
                _last_request = _request
                _response = await DaraCore.async_do_action(_request, _runtime)
                _last_response = _response
                resp_map = None
                body_str = await DaraStream.read_as_string_async(_response.body)
                if (_response.status_code >= 400) and (_response.status_code < 600):
                    resp_map = DaraXML.parse_xml(body_str, None)
                    err = resp_map.get("Error")
                    raise open_api_exceptions.ClientException(
                        code = str(err.get("Code")),
                        message = str(err.get("Message")),
                        data = {
                            'httpCode': _response.status_code,
                            'requestId': str(err.get("RequestId")),
                            'hostId': str(err.get("HostId"))
                        }
                    )
                resp_map = DaraXML.parse_xml(body_str, None)
                return DaraCore.merge({}, resp_map)
            except Exception as e:
                _context = RetryPolicyContext(
                    retries_attempted= _retries_attempted,
                    http_request = _last_request,
                    http_response = _last_response,
                    exception = e
                )
                continue
        raise UnretryableException(_context)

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

    def authorize_file_upload_with_options(
        self,
        request: main_models.AuthorizeFileUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AuthorizeFileUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.batch_size):
            query['BatchSize'] = request.batch_size
        if not DaraCore.is_null(request.file_format):
            query['FileFormat'] = request.file_format
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AuthorizeFileUpload',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AuthorizeFileUploadResponse(),
            self.call_api(params, req, runtime)
        )

    async def authorize_file_upload_with_options_async(
        self,
        request: main_models.AuthorizeFileUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AuthorizeFileUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.batch_size):
            query['BatchSize'] = request.batch_size
        if not DaraCore.is_null(request.file_format):
            query['FileFormat'] = request.file_format
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AuthorizeFileUpload',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AuthorizeFileUploadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def authorize_file_upload(
        self,
        request: main_models.AuthorizeFileUploadRequest,
    ) -> main_models.AuthorizeFileUploadResponse:
        runtime = RuntimeOptions()
        return self.authorize_file_upload_with_options(request, runtime)

    async def authorize_file_upload_async(
        self,
        request: main_models.AuthorizeFileUploadRequest,
    ) -> main_models.AuthorizeFileUploadResponse:
        runtime = RuntimeOptions()
        return await self.authorize_file_upload_with_options_async(request, runtime)

    def create_doc_parser_job_with_options(
        self,
        tmp_req: main_models.CreateDocParserJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDocParserJobResponse:
        tmp_req.validate()
        request = main_models.CreateDocParserJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reserved):
            request.reserved_shrink = Utils.array_to_string_with_specified_style(tmp_req.reserved, 'Reserved', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.asr_language):
            query['AsrLanguage'] = request.asr_language
        if not DaraCore.is_null(request.audio_clip_output):
            query['AudioClipOutput'] = request.audio_clip_output
        if not DaraCore.is_null(request.audio_window_seconds):
            query['AudioWindowSeconds'] = request.audio_window_seconds
        if not DaraCore.is_null(request.chunk_summary):
            query['ChunkSummary'] = request.chunk_summary
        if not DaraCore.is_null(request.document_structure):
            query['DocumentStructure'] = request.document_structure
        if not DaraCore.is_null(request.file_format):
            query['FileFormat'] = request.file_format
        if not DaraCore.is_null(request.file_name):
            query['FileName'] = request.file_name
        if not DaraCore.is_null(request.file_url):
            query['FileUrl'] = request.file_url
        if not DaraCore.is_null(request.frame_output):
            query['FrameOutput'] = request.frame_output
        if not DaraCore.is_null(request.global_summary):
            query['GlobalSummary'] = request.global_summary
        if not DaraCore.is_null(request.image_mode):
            query['ImageMode'] = request.image_mode
        if not DaraCore.is_null(request.image_understanding):
            query['ImageUnderstanding'] = request.image_understanding
        if not DaraCore.is_null(request.media_chunk_interval_seconds):
            query['MediaChunkIntervalSeconds'] = request.media_chunk_interval_seconds
        if not DaraCore.is_null(request.media_chunk_strategy):
            query['MediaChunkStrategy'] = request.media_chunk_strategy
        if not DaraCore.is_null(request.media_frames_per_minute):
            query['MediaFramesPerMinute'] = request.media_frames_per_minute
        if not DaraCore.is_null(request.media_max_frame_budget):
            query['MediaMaxFrameBudget'] = request.media_max_frame_budget
        if not DaraCore.is_null(request.media_min_frame_budget):
            query['MediaMinFrameBudget'] = request.media_min_frame_budget
        if not DaraCore.is_null(request.oss_file_url):
            query['OssFileUrl'] = request.oss_file_url
        if not DaraCore.is_null(request.output_format):
            query['OutputFormat'] = request.output_format
        if not DaraCore.is_null(request.parse_scene):
            query['ParseScene'] = request.parse_scene
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.reserved_shrink):
            query['Reserved'] = request.reserved_shrink
        if not DaraCore.is_null(request.response_mode):
            query['ResponseMode'] = request.response_mode
        if not DaraCore.is_null(request.result_type):
            query['ResultType'] = request.result_type
        if not DaraCore.is_null(request.table_format):
            query['TableFormat'] = request.table_format
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDocParserJob',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDocParserJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_doc_parser_job_with_options_async(
        self,
        tmp_req: main_models.CreateDocParserJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDocParserJobResponse:
        tmp_req.validate()
        request = main_models.CreateDocParserJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reserved):
            request.reserved_shrink = Utils.array_to_string_with_specified_style(tmp_req.reserved, 'Reserved', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.asr_language):
            query['AsrLanguage'] = request.asr_language
        if not DaraCore.is_null(request.audio_clip_output):
            query['AudioClipOutput'] = request.audio_clip_output
        if not DaraCore.is_null(request.audio_window_seconds):
            query['AudioWindowSeconds'] = request.audio_window_seconds
        if not DaraCore.is_null(request.chunk_summary):
            query['ChunkSummary'] = request.chunk_summary
        if not DaraCore.is_null(request.document_structure):
            query['DocumentStructure'] = request.document_structure
        if not DaraCore.is_null(request.file_format):
            query['FileFormat'] = request.file_format
        if not DaraCore.is_null(request.file_name):
            query['FileName'] = request.file_name
        if not DaraCore.is_null(request.file_url):
            query['FileUrl'] = request.file_url
        if not DaraCore.is_null(request.frame_output):
            query['FrameOutput'] = request.frame_output
        if not DaraCore.is_null(request.global_summary):
            query['GlobalSummary'] = request.global_summary
        if not DaraCore.is_null(request.image_mode):
            query['ImageMode'] = request.image_mode
        if not DaraCore.is_null(request.image_understanding):
            query['ImageUnderstanding'] = request.image_understanding
        if not DaraCore.is_null(request.media_chunk_interval_seconds):
            query['MediaChunkIntervalSeconds'] = request.media_chunk_interval_seconds
        if not DaraCore.is_null(request.media_chunk_strategy):
            query['MediaChunkStrategy'] = request.media_chunk_strategy
        if not DaraCore.is_null(request.media_frames_per_minute):
            query['MediaFramesPerMinute'] = request.media_frames_per_minute
        if not DaraCore.is_null(request.media_max_frame_budget):
            query['MediaMaxFrameBudget'] = request.media_max_frame_budget
        if not DaraCore.is_null(request.media_min_frame_budget):
            query['MediaMinFrameBudget'] = request.media_min_frame_budget
        if not DaraCore.is_null(request.oss_file_url):
            query['OssFileUrl'] = request.oss_file_url
        if not DaraCore.is_null(request.output_format):
            query['OutputFormat'] = request.output_format
        if not DaraCore.is_null(request.parse_scene):
            query['ParseScene'] = request.parse_scene
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.reserved_shrink):
            query['Reserved'] = request.reserved_shrink
        if not DaraCore.is_null(request.response_mode):
            query['ResponseMode'] = request.response_mode
        if not DaraCore.is_null(request.result_type):
            query['ResultType'] = request.result_type
        if not DaraCore.is_null(request.table_format):
            query['TableFormat'] = request.table_format
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateDocParserJob',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDocParserJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_doc_parser_job(
        self,
        request: main_models.CreateDocParserJobRequest,
    ) -> main_models.CreateDocParserJobResponse:
        runtime = RuntimeOptions()
        return self.create_doc_parser_job_with_options(request, runtime)

    async def create_doc_parser_job_async(
        self,
        request: main_models.CreateDocParserJobRequest,
    ) -> main_models.CreateDocParserJobResponse:
        runtime = RuntimeOptions()
        return await self.create_doc_parser_job_with_options_async(request, runtime)

    def create_doc_parser_job_advance(
        self,
        request: main_models.CreateDocParserJobAdvanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDocParserJobResponse:
        # Step 0: init client
        if DaraCore.is_null(self._credential):
            raise open_api_exceptions.ClientException(
                code = 'InvalidCredentials',
                message = 'Please set up the credentials correctly. If you are setting them through environment variables, please ensure that ALIBABA_CLOUD_ACCESS_KEY_ID and ALIBABA_CLOUD_ACCESS_KEY_SECRET are set correctly. See https://help.aliyun.com/zh/sdk/developer-reference/configure-the-alibaba-cloud-accesskey-environment-variable-on-linux-macos-and-windows-systems for more details.'
            )
        credential_model = self._credential.get_credential()
        access_key_id = credential_model.access_key_id
        access_key_secret = credential_model.access_key_secret
        security_token = credential_model.security_token
        credential_type = credential_model.type
        open_platform_endpoint = self._open_platform_endpoint
        if DaraCore.is_null(open_platform_endpoint) or open_platform_endpoint == '':
            open_platform_endpoint = 'openplatform.aliyuncs.com'
        if DaraCore.is_null(credential_type):
            credential_type = 'access_key'
        auth_config = open_api_util_models.Config(
            access_key_id = access_key_id,
            access_key_secret = access_key_secret,
            security_token = security_token,
            type = credential_type,
            endpoint = open_platform_endpoint,
            protocol = self._protocol,
            region_id = self._region_id
        )
        auth_client = OpenApiClient(auth_config)
        auth_request = {
            'Product': 'DtsAI',
            'RegionId': self._region_id
        }
        auth_req = open_api_util_models.OpenApiRequest(
            query = Utils.query(auth_request)
        )
        auth_params = open_api_util_models.Params(
            action = 'AuthorizeFileUpload',
            version = '2019-12-19',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        auth_response = {}
        file_obj = FileField()
        oss_header = {}
        tmp_body = {}
        use_accelerate = False
        auth_response_body = {}
        create_doc_parser_job_req = main_models.CreateDocParserJobRequest()
        Utils.convert(request, create_doc_parser_job_req)
        if not DaraCore.is_null(request.file_url_object):
            auth_response = auth_client.call_api(auth_params, auth_req, runtime)
            tmp_body = auth_response.get('body')
            use_accelerate = bool(tmp_body.get('UseAccelerate'))
            auth_response_body = Utils.stringify_map_value(tmp_body)
            file_obj = FileField(
                filename = auth_response_body.get('ObjectKey'),
                content = request.file_url_object,
                content_type = ''
            )
            oss_header = {
                'host': auth_response_body.get('Endpoint'),
                'OSSAccessKeyId': auth_response_body.get('AccessKeyId'),
                'policy': auth_response_body.get('EncodedPolicy'),
                'Signature': auth_response_body.get('Signature'),
                'key': auth_response_body.get('ObjectKey'),
                'file': file_obj,
                'success_action_status': '201'
            }
            self._upload_ossobject(auth_response_body.get('Bucket'), oss_header, use_accelerate, runtime)
            create_doc_parser_job_req.file_url = f"http://{auth_response_body.get('Bucket')}.{auth_response_body.get('Endpoint')}/{auth_response_body.get('ObjectKey')}"
        create_doc_parser_job_resp = self.create_doc_parser_job_with_options(create_doc_parser_job_req, runtime)
        return create_doc_parser_job_resp

    async def create_doc_parser_job_advance_async(
        self,
        request: main_models.CreateDocParserJobAdvanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDocParserJobResponse:
        # Step 0: init client
        if DaraCore.is_null(self._credential):
            raise open_api_exceptions.ClientException(
                code = 'InvalidCredentials',
                message = 'Please set up the credentials correctly. If you are setting them through environment variables, please ensure that ALIBABA_CLOUD_ACCESS_KEY_ID and ALIBABA_CLOUD_ACCESS_KEY_SECRET are set correctly. See https://help.aliyun.com/zh/sdk/developer-reference/configure-the-alibaba-cloud-accesskey-environment-variable-on-linux-macos-and-windows-systems for more details.'
            )
        credential_model = await self._credential.get_credential_async()
        access_key_id = credential_model.access_key_id
        access_key_secret = credential_model.access_key_secret
        security_token = credential_model.security_token
        credential_type = credential_model.type
        open_platform_endpoint = self._open_platform_endpoint
        if DaraCore.is_null(open_platform_endpoint) or open_platform_endpoint == '':
            open_platform_endpoint = 'openplatform.aliyuncs.com'
        if DaraCore.is_null(credential_type):
            credential_type = 'access_key'
        auth_config = open_api_util_models.Config(
            access_key_id = access_key_id,
            access_key_secret = access_key_secret,
            security_token = security_token,
            type = credential_type,
            endpoint = open_platform_endpoint,
            protocol = self._protocol,
            region_id = self._region_id
        )
        auth_client = OpenApiClient(auth_config)
        auth_request = {
            'Product': 'DtsAI',
            'RegionId': self._region_id
        }
        auth_req = open_api_util_models.OpenApiRequest(
            query = Utils.query(auth_request)
        )
        auth_params = open_api_util_models.Params(
            action = 'AuthorizeFileUpload',
            version = '2019-12-19',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        auth_response = {}
        file_obj = FileField()
        oss_header = {}
        tmp_body = {}
        use_accelerate = False
        auth_response_body = {}
        create_doc_parser_job_req = main_models.CreateDocParserJobRequest()
        Utils.convert(request, create_doc_parser_job_req)
        if not DaraCore.is_null(request.file_url_object):
            auth_response = await auth_client.call_api_async(auth_params, auth_req, runtime)
            tmp_body = auth_response.get('body')
            use_accelerate = bool(tmp_body.get('UseAccelerate'))
            auth_response_body = Utils.stringify_map_value(tmp_body)
            file_obj = FileField(
                filename = auth_response_body.get('ObjectKey'),
                content = request.file_url_object,
                content_type = ''
            )
            oss_header = {
                'host': auth_response_body.get('Endpoint'),
                'OSSAccessKeyId': auth_response_body.get('AccessKeyId'),
                'policy': auth_response_body.get('EncodedPolicy'),
                'Signature': auth_response_body.get('Signature'),
                'key': auth_response_body.get('ObjectKey'),
                'file': file_obj,
                'success_action_status': '201'
            }
            await self._upload_ossobject_async(auth_response_body.get('Bucket'), oss_header, use_accelerate, runtime)
            create_doc_parser_job_req.file_url = f"http://{auth_response_body.get('Bucket')}.{auth_response_body.get('Endpoint')}/{auth_response_body.get('ObjectKey')}"
        create_doc_parser_job_resp = await self.create_doc_parser_job_with_options_async(create_doc_parser_job_req, runtime)
        return create_doc_parser_job_resp

    def describe_doc_parser_job_result_with_options(
        self,
        request: main_models.DescribeDocParserJobResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDocParserJobResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.result_type):
            query['ResultType'] = request.result_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDocParserJobResult',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDocParserJobResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_doc_parser_job_result_with_options_async(
        self,
        request: main_models.DescribeDocParserJobResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDocParserJobResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.result_type):
            query['ResultType'] = request.result_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDocParserJobResult',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDocParserJobResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_doc_parser_job_result(
        self,
        request: main_models.DescribeDocParserJobResultRequest,
    ) -> main_models.DescribeDocParserJobResultResponse:
        runtime = RuntimeOptions()
        return self.describe_doc_parser_job_result_with_options(request, runtime)

    async def describe_doc_parser_job_result_async(
        self,
        request: main_models.DescribeDocParserJobResultRequest,
    ) -> main_models.DescribeDocParserJobResultResponse:
        runtime = RuntimeOptions()
        return await self.describe_doc_parser_job_result_with_options_async(request, runtime)

    def describe_doc_parser_job_status_with_options(
        self,
        request: main_models.DescribeDocParserJobStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDocParserJobStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDocParserJobStatus',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDocParserJobStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_doc_parser_job_status_with_options_async(
        self,
        request: main_models.DescribeDocParserJobStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDocParserJobStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDocParserJobStatus',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDocParserJobStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_doc_parser_job_status(
        self,
        request: main_models.DescribeDocParserJobStatusRequest,
    ) -> main_models.DescribeDocParserJobStatusResponse:
        runtime = RuntimeOptions()
        return self.describe_doc_parser_job_status_with_options(request, runtime)

    async def describe_doc_parser_job_status_async(
        self,
        request: main_models.DescribeDocParserJobStatusRequest,
    ) -> main_models.DescribeDocParserJobStatusResponse:
        runtime = RuntimeOptions()
        return await self.describe_doc_parser_job_status_with_options_async(request, runtime)

    def web_fetch_with_options(
        self,
        tmp_req: main_models.WebFetchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.WebFetchResponse:
        tmp_req.validate()
        request = main_models.WebFetchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reserved):
            request.reserved_shrink = Utils.array_to_string_with_specified_style(tmp_req.reserved, 'Reserved', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.include_screenshot):
            query['IncludeScreenshot'] = request.include_screenshot
        if not DaraCore.is_null(request.output_format):
            query['OutputFormat'] = request.output_format
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.reserved_shrink):
            query['Reserved'] = request.reserved_shrink
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'WebFetch',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.WebFetchResponse(),
            self.call_api(params, req, runtime)
        )

    async def web_fetch_with_options_async(
        self,
        tmp_req: main_models.WebFetchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.WebFetchResponse:
        tmp_req.validate()
        request = main_models.WebFetchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reserved):
            request.reserved_shrink = Utils.array_to_string_with_specified_style(tmp_req.reserved, 'Reserved', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.include_screenshot):
            query['IncludeScreenshot'] = request.include_screenshot
        if not DaraCore.is_null(request.output_format):
            query['OutputFormat'] = request.output_format
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.reserved_shrink):
            query['Reserved'] = request.reserved_shrink
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'WebFetch',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.WebFetchResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def web_fetch(
        self,
        request: main_models.WebFetchRequest,
    ) -> main_models.WebFetchResponse:
        runtime = RuntimeOptions()
        return self.web_fetch_with_options(request, runtime)

    async def web_fetch_async(
        self,
        request: main_models.WebFetchRequest,
    ) -> main_models.WebFetchResponse:
        runtime = RuntimeOptions()
        return await self.web_fetch_with_options_async(request, runtime)

    def web_search_with_options(
        self,
        tmp_req: main_models.WebSearchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.WebSearchResponse:
        tmp_req.validate()
        request = main_models.WebSearchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reserved):
            request.reserved_shrink = Utils.array_to_string_with_specified_style(tmp_req.reserved, 'Reserved', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.include_original_url):
            query['IncludeOriginalUrl'] = request.include_original_url
        if not DaraCore.is_null(request.include_screenshot):
            query['IncludeScreenshot'] = request.include_screenshot
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.reserved_shrink):
            query['Reserved'] = request.reserved_shrink
        if not DaraCore.is_null(request.search_engine):
            query['SearchEngine'] = request.search_engine
        if not DaraCore.is_null(request.url_scope_domains):
            query['UrlScopeDomains'] = request.url_scope_domains
        if not DaraCore.is_null(request.url_scope_mode):
            query['UrlScopeMode'] = request.url_scope_mode
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'WebSearch',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.WebSearchResponse(),
            self.call_api(params, req, runtime)
        )

    async def web_search_with_options_async(
        self,
        tmp_req: main_models.WebSearchRequest,
        runtime: RuntimeOptions,
    ) -> main_models.WebSearchResponse:
        tmp_req.validate()
        request = main_models.WebSearchShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.reserved):
            request.reserved_shrink = Utils.array_to_string_with_specified_style(tmp_req.reserved, 'Reserved', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.include_original_url):
            query['IncludeOriginalUrl'] = request.include_original_url
        if not DaraCore.is_null(request.include_screenshot):
            query['IncludeScreenshot'] = request.include_screenshot
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.reserved_shrink):
            query['Reserved'] = request.reserved_shrink
        if not DaraCore.is_null(request.search_engine):
            query['SearchEngine'] = request.search_engine
        if not DaraCore.is_null(request.url_scope_domains):
            query['UrlScopeDomains'] = request.url_scope_domains
        if not DaraCore.is_null(request.url_scope_mode):
            query['UrlScopeMode'] = request.url_scope_mode
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'WebSearch',
            version = '2026-04-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.WebSearchResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def web_search(
        self,
        request: main_models.WebSearchRequest,
    ) -> main_models.WebSearchResponse:
        runtime = RuntimeOptions()
        return self.web_search_with_options(request, runtime)

    async def web_search_async(
        self,
        request: main_models.WebSearchRequest,
    ) -> main_models.WebSearchResponse:
        runtime = RuntimeOptions()
        return await self.web_search_with_options_async(request, runtime)

    def _upload_ossobject(
        self,
        bucket_name: str,
        form: dict,
        use_accelerate: bool,
        runtime: RuntimeOptions,
    ) -> dict:
        oss_private_url = self.get_ossprivate_url(runtime)
        if not DaraCore.is_null(oss_private_url) and oss_private_url != '':
            return self.post_ossobject_with_url(oss_private_url, bucket_name, form, runtime)
        form["host"] = Utils.get_endpoint(str(form.get("host")), use_accelerate, self._endpoint_type)
        return self._post_ossobject(bucket_name, form, runtime)

    async def _upload_ossobject_async(
        self,
        bucket_name: str,
        form: dict,
        use_accelerate: bool,
        runtime: RuntimeOptions,
    ) -> dict:
        oss_private_url = self.get_ossprivate_url(runtime)
        if not DaraCore.is_null(oss_private_url) and oss_private_url != '':
            return await self.post_ossobject_with_url_async(oss_private_url, bucket_name, form, runtime)
        form["host"] = Utils.get_endpoint(str(form.get("host")), use_accelerate, self._endpoint_type)
        return await self._post_ossobject_async(bucket_name, form, runtime)
