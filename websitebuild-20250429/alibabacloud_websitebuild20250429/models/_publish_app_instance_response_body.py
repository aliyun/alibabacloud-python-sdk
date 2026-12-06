# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class PublishAppInstanceResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        module: main_models.PublishAppInstanceResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        synchro: bool = None,
    ):
        # The access denied details.
        self.access_denied_detail = access_denied_detail
        # Specifies whether retries are allowed.
        self.allow_retry = allow_retry
        # The application name.
        self.app_name = app_name
        # The dynamic error code.
        self.dynamic_code = dynamic_code
        # The dynamic message. This parameter is not used and can be ignored.
        self.dynamic_message = dynamic_message
        # The returned error parameters.
        self.error_args = error_args
        # The response data.
        self.module = module
        # Id of the request
        self.request_id = request_id
        # The error code.
        self.root_error_code = root_error_code
        # The exception message.
        self.root_error_msg = root_error_msg
        # The reserved parameter.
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
            temp_model = main_models.PublishAppInstanceResponseBodyModule()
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

class PublishAppInstanceResponseBodyModule(DaraModel):
    def __init__(
        self,
        artifact_digest: str = None,
        audit_id: str = None,
        candidate_id: str = None,
        candidate_status: str = None,
        commit_hash: str = None,
        platform_appid: str = None,
        plugin_declaration_hash: str = None,
        plugin_state: str = None,
        privacy_draft_id: str = None,
        privacy_revision: str = None,
        publish_env: str = None,
        publish_number: str = None,
        publish_order_id: int = None,
        readback_status: str = None,
        submit_intent_status: str = None,
        updated_at: int = None,
        upload_sequence: int = None,
    ):
        # The SHA-256 digest of the build artifact for this release. The value starts with sha256:.
        self.artifact_digest = artifact_digest
        # The audit order ID returned after WeChat accepts the submission for this candidate. This field is returned as a string.
        self.audit_id = audit_id
        # The ID of the WeChat mini program candidate version bound to the publish order.
        self.candidate_id = candidate_id
        # The current status of the candidate version. PENDING_CONFIRMATION indicates that the version is prepared and pending user confirmation.
        self.candidate_status = candidate_status
        # The Git commit hash used for this build.
        self.commit_hash = commit_hash
        # The WeChat mini program AppID bound to this release.
        self.platform_appid = platform_appid
        # The plugin declaration fingerprint of this candidate, used to verify whether the declarations remain consistent upon confirmation.
        self.plugin_declaration_hash = plugin_declaration_hash
        # The plugin declaration detection status of this artifact. NO_PLUGINS_CONFIRMED indicates that the detection is complete and no plugin declarations are found.
        self.plugin_state = plugin_state
        # The ID of the privacy statement draft associated with the current candidate.
        self.privacy_draft_id = privacy_draft_id
        # The version check value of the current privacy statement, used to verify whether the corresponding privacy statement has changed upon confirmation.
        self.privacy_revision = privacy_revision
        # The publish environment. PREVIEW indicates the WeChat trial version, and PROD indicates the official release.
        self.publish_env = publish_env
        # The version number used for this publish task.
        self.publish_number = publish_number
        # The publish order ID.
        self.publish_order_id = publish_order_id
        # The readback status of the WeChat privacy statement. READY indicates that the readback is ready.
        self.readback_status = readback_status
        # The processing status of the submission intent. SUBMITTED indicates that WeChat has accepted the submission for review.
        self.submit_intent_status = submit_intent_status
        # The last update time of the publish status, in UNIX timestamp format and measured in milliseconds.
        self.updated_at = updated_at
        # The sequence number of uploads for the same WeChat mini program, used to verify the upload corresponding to this candidate.
        self.upload_sequence = upload_sequence

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_digest is not None:
            result['ArtifactDigest'] = self.artifact_digest

        if self.audit_id is not None:
            result['AuditId'] = self.audit_id

        if self.candidate_id is not None:
            result['CandidateId'] = self.candidate_id

        if self.candidate_status is not None:
            result['CandidateStatus'] = self.candidate_status

        if self.commit_hash is not None:
            result['CommitHash'] = self.commit_hash

        if self.platform_appid is not None:
            result['PlatformAppid'] = self.platform_appid

        if self.plugin_declaration_hash is not None:
            result['PluginDeclarationHash'] = self.plugin_declaration_hash

        if self.plugin_state is not None:
            result['PluginState'] = self.plugin_state

        if self.privacy_draft_id is not None:
            result['PrivacyDraftId'] = self.privacy_draft_id

        if self.privacy_revision is not None:
            result['PrivacyRevision'] = self.privacy_revision

        if self.publish_env is not None:
            result['PublishEnv'] = self.publish_env

        if self.publish_number is not None:
            result['PublishNumber'] = self.publish_number

        if self.publish_order_id is not None:
            result['PublishOrderId'] = self.publish_order_id

        if self.readback_status is not None:
            result['ReadbackStatus'] = self.readback_status

        if self.submit_intent_status is not None:
            result['SubmitIntentStatus'] = self.submit_intent_status

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        if self.upload_sequence is not None:
            result['UploadSequence'] = self.upload_sequence

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactDigest') is not None:
            self.artifact_digest = m.get('ArtifactDigest')

        if m.get('AuditId') is not None:
            self.audit_id = m.get('AuditId')

        if m.get('CandidateId') is not None:
            self.candidate_id = m.get('CandidateId')

        if m.get('CandidateStatus') is not None:
            self.candidate_status = m.get('CandidateStatus')

        if m.get('CommitHash') is not None:
            self.commit_hash = m.get('CommitHash')

        if m.get('PlatformAppid') is not None:
            self.platform_appid = m.get('PlatformAppid')

        if m.get('PluginDeclarationHash') is not None:
            self.plugin_declaration_hash = m.get('PluginDeclarationHash')

        if m.get('PluginState') is not None:
            self.plugin_state = m.get('PluginState')

        if m.get('PrivacyDraftId') is not None:
            self.privacy_draft_id = m.get('PrivacyDraftId')

        if m.get('PrivacyRevision') is not None:
            self.privacy_revision = m.get('PrivacyRevision')

        if m.get('PublishEnv') is not None:
            self.publish_env = m.get('PublishEnv')

        if m.get('PublishNumber') is not None:
            self.publish_number = m.get('PublishNumber')

        if m.get('PublishOrderId') is not None:
            self.publish_order_id = m.get('PublishOrderId')

        if m.get('ReadbackStatus') is not None:
            self.readback_status = m.get('ReadbackStatus')

        if m.get('SubmitIntentStatus') is not None:
            self.submit_intent_status = m.get('SubmitIntentStatus')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        if m.get('UploadSequence') is not None:
            self.upload_sequence = m.get('UploadSequence')

        return self

