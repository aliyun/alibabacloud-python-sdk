# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class StartAppInstanceLoginForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        module: main_models.StartAppInstanceLoginForPartnerResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        synchro: bool = None,
    ):
        # The access denial details returned by the gateway, typically a JSON string. Used only when authentication fails and the gateway provides details.
        self.access_denied_detail = access_denied_detail
        # Specifies whether the error response allows retries. If true is returned, you can determine whether to retry based on the error message.
        self.allow_retry = allow_retry
        # The application name carried in the response, used to locate the service that generated the response.
        self.app_name = app_name
        # The dynamic error code carried in the response, used to supplement error diagnostics.
        self.dynamic_code = dynamic_code
        # The dynamic error message carried in the response, used to supplement the error context.
        self.dynamic_message = dynamic_message
        # The list of parameters for the error message. Returned only when the error response carries parameters.
        self.error_args = error_args
        # The logon initiation result, which returns a flow or a challenge based on the selected mode.
        self.module = module
        # The unique identifier of the API request, used to correlate request logs and troubleshoot issues.
        self.request_id = request_id
        # The root cause error code carried in the response for issue troubleshooting.
        self.root_error_code = root_error_code
        # The root cause error description carried in the response for issue troubleshooting.
        self.root_error_msg = root_error_msg
        # The synchronous execution flag in the common response. Refer to Module for the business processing result.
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
            temp_model = main_models.StartAppInstanceLoginForPartnerResponseBodyModule()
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

class StartAppInstanceLoginForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        challenge: main_models.StartAppInstanceLoginForPartnerResponseBodyModuleChallenge = None,
        flow: main_models.AppLoginFlow = None,
        status: str = None,
    ):
        # The instance logon challenge.
        self.challenge = challenge
        # The logon flow returned when the v2 status is CONTINUE.
        self.flow = flow
        # Returns CONTINUE for v2, and CHALLENGE_REQUIRED upon success in legacy mode.
        self.status = status

    def validate(self):
        if self.challenge:
            self.challenge.validate()
        if self.flow:
            self.flow.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.challenge is not None:
            result['Challenge'] = self.challenge.to_map()

        if self.flow is not None:
            result['Flow'] = self.flow.to_map()

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Challenge') is not None:
            temp_model = main_models.StartAppInstanceLoginForPartnerResponseBodyModuleChallenge()
            self.challenge = temp_model.from_map(m.get('Challenge'))

        if m.get('Flow') is not None:
            temp_model = main_models.AppLoginFlow()
            self.flow = temp_model.from_map(m.get('Flow'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class StartAppInstanceLoginForPartnerResponseBodyModuleChallenge(DaraModel):
    def __init__(
        self,
        challenge_id: str = None,
        expires_in: int = None,
        resend_after_seconds: int = None,
        type: str = None,
    ):
        # The logon challenge ID.
        self.challenge_id = challenge_id
        # The validity period of the challenge in seconds.
        self.expires_in = expires_in
        # The number of seconds to wait before resending the verification code.
        self.resend_after_seconds = resend_after_seconds
        # The logon method type. The initial version supports PHONE_OTP.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.challenge_id is not None:
            result['ChallengeId'] = self.challenge_id

        if self.expires_in is not None:
            result['ExpiresIn'] = self.expires_in

        if self.resend_after_seconds is not None:
            result['ResendAfterSeconds'] = self.resend_after_seconds

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChallengeId') is not None:
            self.challenge_id = m.get('ChallengeId')

        if m.get('ExpiresIn') is not None:
            self.expires_in = m.get('ExpiresIn')

        if m.get('ResendAfterSeconds') is not None:
            self.resend_after_seconds = m.get('ResendAfterSeconds')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

