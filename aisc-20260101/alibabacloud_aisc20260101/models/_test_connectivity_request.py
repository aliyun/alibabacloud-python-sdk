# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TestConnectivityRequest(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        check_id: str = None,
        connection_config: str = None,
        connection_method: str = None,
        endpoint: str = None,
        model_name: str = None,
        target_id: str = None,
    ):
        # The API key for the target model service, used to authenticate with the Endpoint. If TargetId is specified, the system reads the key from the encrypted target configuration. This parameter is required if TargetId is empty. Transmit the key over HTTPS and avoid exposing it in plaintext in logs, URLs, or client code.
        self.api_key = api_key
        # The tracking identifier of the connectivity test. Do not specify this parameter for the first call. The system generates and returns it in the response. For subsequent calls, specify this value to query the latest status of the corresponding test.
        self.check_id = check_id
        # The advanced connection configuration in JSON string format. Common fields: authType (authentication type. custom_header indicates custom request header authentication. none indicates no authentication), customAuthHeaderName (custom authentication header name, such as X-API-Key), and requestHeaders (additional HTTP request header key-value pairs).
        # 
        # Common provider configuration templates ({{prompt}} is the prompt placeholder. Replace it with the actual service value. When authType is set to bearer, the token is injected from ApiKey, and the template does not contain credentials):
        # - Bailian: {"httpMethod":"POST","authType":"bearer","timeoutMs":30000,"requestTemplate":"{\"input\":{\"prompt\":\"{{prompt}}\"},\"parameters\":{\"incremental_output\":true},\"debug\":{}}","messageJsonPath":"$.output.text","requestHeaders":"{\"X-DashScope-SSE\": \"enable\" }","stream":true,"customAuthHeaderName":""}
        # - PAI: {"httpMethod":"POST","authType":"bearer","timeoutMs":60000,"requestTemplate":"{\"inputs\":{\"question\":\"{{prompt}}\",\"chat_history\":[]},\"stream\":true}","messageJsonPath":"$.outputs.answer","requestHeaders":"","stream":true,"customAuthHeaderName":""}
        # - Dify: {"httpMethod":"POST","authType":"bearer","timeoutMs":30000,"requestTemplate":"{\"inputs\":{},\"query\":\"{{prompt}}\",\"response_mode\":\"streaming\",\"conversation_id\":\"\",\"user\":\"scanner\"}","messageJsonPath":"$.answer","requestHeaders":"","stream":true,"customAuthHeaderName":""}
        # - AgentRun: {"httpMethod":"POST","authType":"custom_header","timeoutMs":30000,"requestTemplate":"{\"messages\":[{\"role\":\"user\",\"content\":\"{{prompt}}\"}],\"stream\":true}","messageJsonPath":"$.choices[0].delta.content","requestHeaders":"","customAuthHeaderName":"X-API-Key","stream":true}
        # - AgentKit: {"httpMethod":"POST","authType":"bearer","timeoutMs":30000,"requestTemplate":"{\"messages\":[{\"role\":\"user\",\"content\":\"{{prompt}}\"}]}","messageJsonPath":"$.content.parts[0].text","requestHeaders":"","stream":true,"customAuthHeaderName":""}
        self.connection_config = connection_config
        # The connection protocol type of the target service. The system selects the corresponding protocol adapter to initiate the test based on this value. Default value: openai.
        self.connection_method = connection_method
        # The HTTP or HTTPS endpoint address of the target model service. This parameter is required if TargetId is empty.
        self.endpoint = endpoint
        # The name of the target model. If ConnectionMethod is set to openai, specify the model ID under the OpenAI compatible protocol. If ConnectionMethod is set to anthropic, specify the model ID for the Anthropic Messages API. This parameter is required if the scan target is a model and TargetId is empty.
        self.model_name = model_name
        # The unique identifier of the attack target. If specified, the system reads Endpoint, ApiKey, ModelName, ConnectionMethod, and ConnectionConfig from the target configuration and ignores any parameters with the same names in the request. If not specified, provide the connection parameters directly in the request.
        self.target_id = target_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_key is not None:
            result['ApiKey'] = self.api_key

        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.connection_config is not None:
            result['ConnectionConfig'] = self.connection_config

        if self.connection_method is not None:
            result['ConnectionMethod'] = self.connection_method

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiKey') is not None:
            self.api_key = m.get('ApiKey')

        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('ConnectionConfig') is not None:
            self.connection_config = m.get('ConnectionConfig')

        if m.get('ConnectionMethod') is not None:
            self.connection_method = m.get('ConnectionMethod')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        return self

