# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_mse20190531 import models as main_models
from darabonba.model import DaraModel

class UpdateGatewayOptionRequest(DaraModel):
    def __init__(
        self,
        accept_language: str = None,
        gateway_id: int = None,
        gateway_option: main_models.GatewayOption = None,
        gateway_unique_id: str = None,
    ):
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        self.accept_language = accept_language
        # The gateway ID.
        self.gateway_id = gateway_id
        # The details of the gateway options.
        # 
        # - **TraceDetails**: the XTrace sampling description. Content: TraceEnabled specifies whether XTrace is enabled, and Sample specifies the sampling rate of XTrace.
        # 
        # - **LogConfigDetails**: the log delivery service description. Content: LogEnabled specifies whether log delivery to Simple Log Service (SLS) is enabled, ProjectName specifies the destination project for log delivery, and LogStoreName specifies the name of the Logstore.
        # 
        # - **EnableHardwareAcceleration**: specifies whether to enable hardware acceleration.
        # 
        # - **DisableHttp2Alpn**: specifies whether to disable the HTTP/2 protocol.
        # 
        # - **EnableWaf**: specifies whether to enable Web Application Firewall (WAF).
        # 
        # Note: When this parameter is provided, it must include both the TraceDetails and LogConfigDetails sub-objects. Sub-fields such as TraceDetails.TraceEnable are required. If they are missing, InvalidParameter is returned.
        self.gateway_option = gateway_option
        # The unique ID of the gateway.
        self.gateway_unique_id = gateway_unique_id

    def validate(self):
        if self.gateway_option:
            self.gateway_option.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accept_language is not None:
            result['AcceptLanguage'] = self.accept_language

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_option is not None:
            result['GatewayOption'] = self.gateway_option.to_map()

        if self.gateway_unique_id is not None:
            result['GatewayUniqueId'] = self.gateway_unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceptLanguage') is not None:
            self.accept_language = m.get('AcceptLanguage')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayOption') is not None:
            temp_model = main_models.GatewayOption()
            self.gateway_option = temp_model.from_map(m.get('GatewayOption'))

        if m.get('GatewayUniqueId') is not None:
            self.gateway_unique_id = m.get('GatewayUniqueId')

        return self

