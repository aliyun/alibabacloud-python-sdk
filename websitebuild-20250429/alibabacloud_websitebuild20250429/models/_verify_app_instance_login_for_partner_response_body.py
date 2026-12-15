# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class VerifyAppInstanceLoginForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        module: main_models.VerifyAppInstanceLoginForPartnerResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        synchro: bool = None,
    ):
        # The access denial details returned by the gateway, typically a JSON string. This parameter is used only when authentication fails and the gateway provides details.
        self.access_denied_detail = access_denied_detail
        # Specifies whether retries are allowed for error responses. If true is returned, you can determine whether to retry based on the error message.
        self.allow_retry = allow_retry
        # The application name carried in the response, which is used to locate the service that generated the response.
        self.app_name = app_name
        # The dynamic error code carried in the response, which is used to supplement error diagnostics.
        self.dynamic_code = dynamic_code
        # The dynamic error message carried in the response, which is used to supplement the error context.
        self.dynamic_message = dynamic_message
        # The list of parameters for the error message. This parameter is returned only when the error response carries parameters.
        self.error_args = error_args
        # The logon step result. Flow is returned when a code is sent or resent. Session information is returned when the code is verified.
        self.module = module
        # The unique identifier of the API request, which is used to associate request logs and troubleshoot issues.
        self.request_id = request_id
        # The root cause error code carried in the response for issue troubleshooting.
        self.root_error_code = root_error_code
        # The root cause error description carried in the response for issue troubleshooting.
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
            temp_model = main_models.VerifyAppInstanceLoginForPartnerResponseBodyModule()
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

class VerifyAppInstanceLoginForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        auth_revision: int = None,
        expires_at: str = None,
        flow: main_models.AppLoginFlow = None,
        scope: str = None,
        session_ref: str = None,
        status: str = None,
    ):
        # The member authorization revision number at the time of issuance. This parameter is returned only upon successful verification.
        self.auth_revision = auth_revision
        # The expiration time in ISO 8601 UTC format. The latest expiration time is the time when the instance expires. This parameter is returned only upon successful verification.
        self.expires_at = expires_at
        # The logon flow returned when the status is CONTINUE in v2.
        self.flow = flow
        # The scope. The current value is CHAT_WORKBENCH. This parameter is returned only upon successful verification.
        self.scope = scope
        # The session reference for the current site returned upon successful verification. Keep this reference secure.
        self.session_ref = session_ref
        # The status. CONTINUE is returned when a code is sent or resent. AUTHENTICATED is returned when the code is successfully verified.
        self.status = status

    def validate(self):
        if self.flow:
            self.flow.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_revision is not None:
            result['AuthRevision'] = self.auth_revision

        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.flow is not None:
            result['Flow'] = self.flow.to_map()

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.session_ref is not None:
            result['SessionRef'] = self.session_ref

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthRevision') is not None:
            self.auth_revision = m.get('AuthRevision')

        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('Flow') is not None:
            temp_model = main_models.AppLoginFlow()
            self.flow = temp_model.from_map(m.get('Flow'))

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('SessionRef') is not None:
            self.session_ref = m.get('SessionRef')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

