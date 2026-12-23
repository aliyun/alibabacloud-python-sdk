# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_mhub20170825 import models as main_models
from darabonba.model import DaraModel

class QueryAppSecurityInfoResponseBody(DaraModel):
    def __init__(
        self,
        app_security_info: main_models.QueryAppSecurityInfoResponseBodyAppSecurityInfo = None,
        request_id: str = None,
    ):
        # The security information of the application.
        self.app_security_info = app_security_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.app_security_info:
            self.app_security_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_security_info is not None:
            result['AppSecurityInfo'] = self.app_security_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppSecurityInfo') is not None:
            temp_model = main_models.QueryAppSecurityInfoResponseBodyAppSecurityInfo()
            self.app_security_info = temp_model.from_map(m.get('AppSecurityInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryAppSecurityInfoResponseBodyAppSecurityInfo(DaraModel):
    def __init__(
        self,
        app_key: str = None,
        app_secret: str = None,
        ext_config: main_models.QueryAppSecurityInfoResponseBodyAppSecurityInfoExtConfig = None,
    ):
        # The AppKey of the application, which uniquely identifies the application.
        self.app_key = app_key
        # The AppSecret of the application, which is used for signature authentication in API requests.
        self.app_secret = app_secret
        # The extended security configuration information of the application.
        self.ext_config = ext_config

    def validate(self):
        if self.ext_config:
            self.ext_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_key is not None:
            result['AppKey'] = self.app_key

        if self.app_secret is not None:
            result['AppSecret'] = self.app_secret

        if self.ext_config is not None:
            result['ExtConfig'] = self.ext_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppKey') is not None:
            self.app_key = m.get('AppKey')

        if m.get('AppSecret') is not None:
            self.app_secret = m.get('AppSecret')

        if m.get('ExtConfig') is not None:
            temp_model = main_models.QueryAppSecurityInfoResponseBodyAppSecurityInfoExtConfig()
            self.ext_config = temp_model.from_map(m.get('ExtConfig'))

        return self

class QueryAppSecurityInfoResponseBodyAppSecurityInfoExtConfig(DaraModel):
    def __init__(
        self,
        tlog_rsa_secret: str = None,
    ):
        # The RSA public key used by the remote log service for log encryption.
        self.tlog_rsa_secret = tlog_rsa_secret

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tlog_rsa_secret is not None:
            result['TlogRsaSecret'] = self.tlog_rsa_secret

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TlogRsaSecret') is not None:
            self.tlog_rsa_secret = m.get('TlogRsaSecret')

        return self

