# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_imagesearch20201214 import models as main_models
from darabonba.model import DaraModel

class CompareSimilarByImageResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: main_models.CompareSimilarByImageResponseBodyAccessDeniedDetail = None,
        code: int = None,
        msg: str = None,
        request_id: str = None,
        score: float = None,
        success: bool = None,
    ):
        # The access denied details.
        self.access_denied_detail = access_denied_detail
        # The error code. Valid values:
        # - 0: The request is successful.
        # - Non-zero: The request fails.
        self.code = code
        # The error message.
        self.msg = msg
        # The request ID.
        self.request_id = request_id
        # The similarity score of the images. Valid values: 0 to 1.
        self.score = score
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.access_denied_detail:
            self.access_denied_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.score is not None:
            result['Score'] = self.score

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            temp_model = main_models.CompareSimilarByImageResponseBodyAccessDeniedDetail()
            self.access_denied_detail = temp_model.from_map(m.get('AccessDeniedDetail'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Score') is not None:
            self.score = m.get('Score')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class CompareSimilarByImageResponseBodyAccessDeniedDetail(DaraModel):
    def __init__(
        self,
        auth_action: str = None,
        auth_principal_display_name: str = None,
        auth_principal_owner_id: str = None,
        auth_principal_type: str = None,
        encoded_diagnostic_message: str = None,
        no_permission_type: str = None,
        policy_type: str = None,
    ):
        # The action in the authorization request.
        self.auth_action = auth_action
        # The display name of the principal.
        self.auth_principal_display_name = auth_principal_display_name
        # The ID of the Alibaba Cloud account that owns the principal.
        self.auth_principal_owner_id = auth_principal_owner_id
        # The type of the principal.
        self.auth_principal_type = auth_principal_type
        # The encoded complete diagnostic message.
        self.encoded_diagnostic_message = encoded_diagnostic_message
        # The type of the no-permission error. Valid values:
        # - ImplicitDeny: No policy is matched.
        # - ExplicitDeny: A Deny policy is explicitly matched.
        self.no_permission_type = no_permission_type
        # The type of the policy that causes the access denial.
        self.policy_type = policy_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_action is not None:
            result['AuthAction'] = self.auth_action

        if self.auth_principal_display_name is not None:
            result['AuthPrincipalDisplayName'] = self.auth_principal_display_name

        if self.auth_principal_owner_id is not None:
            result['AuthPrincipalOwnerId'] = self.auth_principal_owner_id

        if self.auth_principal_type is not None:
            result['AuthPrincipalType'] = self.auth_principal_type

        if self.encoded_diagnostic_message is not None:
            result['EncodedDiagnosticMessage'] = self.encoded_diagnostic_message

        if self.no_permission_type is not None:
            result['NoPermissionType'] = self.no_permission_type

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthAction') is not None:
            self.auth_action = m.get('AuthAction')

        if m.get('AuthPrincipalDisplayName') is not None:
            self.auth_principal_display_name = m.get('AuthPrincipalDisplayName')

        if m.get('AuthPrincipalOwnerId') is not None:
            self.auth_principal_owner_id = m.get('AuthPrincipalOwnerId')

        if m.get('AuthPrincipalType') is not None:
            self.auth_principal_type = m.get('AuthPrincipalType')

        if m.get('EncodedDiagnosticMessage') is not None:
            self.encoded_diagnostic_message = m.get('EncodedDiagnosticMessage')

        if m.get('NoPermissionType') is not None:
            self.no_permission_type = m.get('NoPermissionType')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        return self

