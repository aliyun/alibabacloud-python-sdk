# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class AddAppLoginMethodResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        module: main_models.AddAppLoginMethodResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        synchro: bool = None,
    ):
        # The access denial details returned by the gateway, which is typically a JSON string. This is used only when authentication fails and the gateway provides details.
        self.access_denied_detail = access_denied_detail
        # Specifies whether retries are allowed for error responses. If true is returned, you can determine whether to retry based on the error message.
        self.allow_retry = allow_retry
        # The application name returned in the response, which is used to locate the service that generated the response.
        self.app_name = app_name
        # The dynamic error code returned in the response, which is used to supplement error diagnostics.
        self.dynamic_code = dynamic_code
        # The dynamic error message returned in the response, which is used to supplement the error context.
        self.dynamic_message = dynamic_message
        # The list of parameters for the error message. This is returned only when the error response contains parameters.
        self.error_args = error_args
        # The registered login method, which includes the login method ID, type, masked login identifier, and registration time.
        self.module = module
        # The unique identifier of the API request, which is used to associate request logs and troubleshoot issues.
        self.request_id = request_id
        # The root cause error code returned in the response for issue troubleshooting.
        self.root_error_code = root_error_code
        # The root cause error description returned in the response for issue troubleshooting.
        self.root_error_msg = root_error_msg
        # The synchronous execution flag in the common response. For the business processing result, see Module.
        self.synchro = synchro

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.allow_retry is not None:
            result['AllowRetry'] = self.allow_retry

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.dynamic_code is not None:
            result['DynamicCode'] = self.dynamic_code

        if self.dynamic_message is not None:
            result['DynamicMessage'] = self.dynamic_message

        if self.error_args is not None:
            result['ErrorArgs'] = self.error_args

        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root_error_code is not None:
            result['RootErrorCode'] = self.root_error_code

        if self.root_error_msg is not None:
            result['RootErrorMsg'] = self.root_error_msg

        if self.synchro is not None:
            result['Synchro'] = self.synchro

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('AllowRetry') is not None:
            self.allow_retry = m.get('AllowRetry')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('DynamicCode') is not None:
            self.dynamic_code = m.get('DynamicCode')

        if m.get('DynamicMessage') is not None:
            self.dynamic_message = m.get('DynamicMessage')

        if m.get('ErrorArgs') is not None:
            self.error_args = m.get('ErrorArgs')

        if m.get('Module') is not None:
            temp_model = main_models.AddAppLoginMethodResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RootErrorCode') is not None:
            self.root_error_code = m.get('RootErrorCode')

        if m.get('RootErrorMsg') is not None:
            self.root_error_msg = m.get('RootErrorMsg')

        if m.get('Synchro') is not None:
            self.synchro = m.get('Synchro')

        return self

class AddAppLoginMethodResponseBodyModule(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        login_method_id: str = None,
        masked_identifier: str = None,
        type: str = None,
    ):
        # The time when the login method was added, in ISO 8601 format.
        self.created_at = created_at
        # The application login method ID.
        self.login_method_id = login_method_id
        # The masked login identifier. For mobile phone numbers, only the first three and last four digits are displayed.
        self.masked_identifier = masked_identifier
        # The login method type. The initial version supports PHONE_OTP.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.login_method_id is not None:
            result['LoginMethodId'] = self.login_method_id

        if self.masked_identifier is not None:
            result['MaskedIdentifier'] = self.masked_identifier

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('LoginMethodId') is not None:
            self.login_method_id = m.get('LoginMethodId')

        if m.get('MaskedIdentifier') is not None:
            self.masked_identifier = m.get('MaskedIdentifier')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

