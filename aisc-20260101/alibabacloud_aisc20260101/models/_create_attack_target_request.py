# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAttackTargetRequest(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        connection_config: str = None,
        connection_method: str = None,
        description: str = None,
        endpoint: str = None,
        model_name: str = None,
        provider: str = None,
        target_name: str = None,
        target_type: str = None,
    ):
        # The API key for the target model service, used to authenticate with the endpoint. The key is encrypted and stored after submission. Subsequent queries do not return the plaintext value. When ConnectionMethod is set to enterprise_relay, the actual credentials are held by the corporate internal network agent. Transmit the key over HTTPS and avoid exposing it in plaintext in logs, URLs, or client code.
        # 
        # This parameter is required.
        self.api_key = api_key
        # The advanced connection configuration in JSON string format. Common fields: authType (authentication type. custom_header: custom request header authentication. none: no authentication), customAuthHeaderName (custom authentication header name, such as X-API-Key), and requestHeaders (additional HTTP request header key-value pairs).
        # 
        # Common provider configuration templates ({{prompt}} is a prompt placeholder that you replace with the actual service value. When authType is set to bearer, the token is injected from ApiKey and the template does not contain credentials):
        # - Bailian: {"httpMethod":"POST","authType":"bearer","timeoutMs":30000,"requestTemplate":"{\"input\":{\"prompt\":\"{{prompt}}\"},\"parameters\":{\"incremental_output\":true},\"debug\":{}}","messageJsonPath":"$.output.text","requestHeaders":"{\"X-DashScope-SSE\": \"enable\" }","stream":true,"customAuthHeaderName":""}
        # - PAI: {"httpMethod":"POST","authType":"bearer","timeoutMs":60000,"requestTemplate":"{\"inputs\":{\"question\":\"{{prompt}}\",\"chat_history\":[]},\"stream\":true}","messageJsonPath":"$.outputs.answer","requestHeaders":"","stream":true,"customAuthHeaderName":""}
        # - Dify: {"httpMethod":"POST","authType":"bearer","timeoutMs":30000,"requestTemplate":"{\"inputs\":{},\"query\":\"{{prompt}}\",\"response_mode\":\"streaming\",\"conversation_id\":\"\",\"user\":\"scanner\"}","messageJsonPath":"$.answer","requestHeaders":"","stream":true,"customAuthHeaderName":""}
        # - AgentRun: {"httpMethod":"POST","authType":"custom_header","timeoutMs":30000,"requestTemplate":"{\"messages\":[{\"role\":\"user\",\"content\":\"{{prompt}}\"}],\"stream\":true}","messageJsonPath":"$.choices[0].delta.content","requestHeaders":"","customAuthHeaderName":"X-API-Key","stream":true}
        # - AgentKit: {"httpMethod":"POST","authType":"bearer","timeoutMs":30000,"requestTemplate":"{\"messages\":[{\"role\":\"user\",\"content\":\"{{prompt}}\"}]}","messageJsonPath":"$.content.parts[0].text","requestHeaders":"","stream":true,"customAuthHeaderName":""}
        # When ConnectionMethod is set to enterprise_relay, you can use the protocol field to specify the tunnel protocol (defaults to openai). The provider configuration templates above apply only to non-enterprise_relay connections.
        self.connection_config = connection_config
        # The connection protocol type for the target service. The system selects the corresponding protocol adapter based on this value.
        # 
        # This parameter is required.
        self.connection_method = connection_method
        # An optional description of the scan target usage.
        self.description = description
        # The HTTP or HTTPS endpoint address of the target model service. When ConnectionMethod is set to enterprise_relay, this value is ignored and the platform uses a fixed internal endpoint.
        # 
        # This parameter is required.
        self.endpoint = endpoint
        # The name of the target model. When ConnectionMethod is set to openai, specify the model ID under the OpenAI compatible protocol. When ConnectionMethod is set to anthropic, specify the model ID for the Anthropic Messages API. When ConnectionMethod is set to enterprise_relay, this value is ignored and the platform uses a fixed value.
        self.model_name = model_name
        # The business label of the model or agent provider, used for UI filtering and form display. This is decoupled from ConnectionMethod (technical protocol): the same Provider may use multiple protocols, and vice versa.
        self.provider = provider
        # The display name of the scan target, used for list display and filtering. Use a distinguishable name within the same tenant.
        # 
        # This parameter is required.
        self.target_name = target_name
        # The type of the scan target, which determines the sampling dimension for scan tasks. Valid values:
        # - agent: agent-type samples.
        # - model: model-type samples.
        # 
        # This parameter is required.
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_key is not None:
            result['ApiKey'] = self.api_key

        if self.connection_config is not None:
            result['ConnectionConfig'] = self.connection_config

        if self.connection_method is not None:
            result['ConnectionMethod'] = self.connection_method

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.provider is not None:
            result['Provider'] = self.provider

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiKey') is not None:
            self.api_key = m.get('ApiKey')

        if m.get('ConnectionConfig') is not None:
            self.connection_config = m.get('ConnectionConfig')

        if m.get('ConnectionMethod') is not None:
            self.connection_method = m.get('ConnectionMethod')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('Provider') is not None:
            self.provider = m.get('Provider')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

