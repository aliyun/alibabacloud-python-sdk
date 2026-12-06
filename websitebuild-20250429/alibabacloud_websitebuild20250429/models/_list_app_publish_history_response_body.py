# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class ListAppPublishHistoryResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        max_results: int = None,
        module: main_models.ListAppPublishHistoryResponseBodyModule = None,
        next_token: str = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        synchro: bool = None,
    ):
        # The detailed reason for the access denial.
        self.access_denied_detail = access_denied_detail
        # Indicates whether retries are allowed.
        self.allow_retry = allow_retry
        # The name of the frontend application.
        self.app_name = app_name
        # The dynamic error code.
        self.dynamic_code = dynamic_code
        # The dynamic message. This parameter is currently unused and can be ignored.
        self.dynamic_message = dynamic_message
        # The error parameters.
        self.error_args = error_args
        # The number of results to return per query. Valid values: 10 to 100. Default value: 20.
        self.max_results = max_results
        # The data table module.
        # 
        # - ABTest: experiment data table
        # 
        # - ExperimentTool: experiment tool table
        # 
        # - DataDiagnosis: data diagnostics
        self.module = module
        # The token used to start the next query. This parameter is empty if no more results are available.
        self.next_token = next_token
        # The unique identifier of the request.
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

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.next_token is not None:
            result['NextToken'] = self.next_token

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

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Module') is not None:
            temp_model = main_models.ListAppPublishHistoryResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RootErrorCode') is not None:
            self.root_error_code = m.get('RootErrorCode')

        if m.get('RootErrorMsg') is not None:
            self.root_error_msg = m.get('RootErrorMsg')

        if m.get('Synchro') is not None:
            self.synchro = m.get('Synchro')

        return self

class ListAppPublishHistoryResponseBodyModule(DaraModel):
    def __init__(
        self,
        current_publish_order_id: int = None,
        history: List[main_models.ListAppPublishHistoryResponseBodyModuleHistory] = None,
        page_num: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The ID of the current publish order.
        self.current_publish_order_id = current_publish_order_id
        # Indicates whether to display the history of applying alert templates to application groups. Valid values:
        # 
        # - true: Display.
        # 
        # - false: Do not display. This is the default value.
        self.history = history
        # The page number. Default value: 1.
        self.page_num = page_num
        # The page size.
        self.page_size = page_size
        # The total number of entries.
        self.total = total

    def validate(self):
        if self.history:
            for v1 in self.history:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_publish_order_id is not None:
            result['CurrentPublishOrderId'] = self.current_publish_order_id

        result['History'] = []
        if self.history is not None:
            for k1 in self.history:
                result['History'].append(k1.to_map() if k1 else None)

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPublishOrderId') is not None:
            self.current_publish_order_id = m.get('CurrentPublishOrderId')

        self.history = []
        if m.get('History') is not None:
            for k1 in m.get('History'):
                temp_model = main_models.ListAppPublishHistoryResponseBodyModuleHistory()
                self.history.append(temp_model.from_map(k1))

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListAppPublishHistoryResponseBodyModuleHistory(DaraModel):
    def __init__(
        self,
        artifact_digest: str = None,
        audit_id: str = None,
        binding_id: str = None,
        can_quick_revert: str = None,
        candidate_id: str = None,
        candidate_status: str = None,
        commit_hash: str = None,
        current_step: str = None,
        current_step_code: str = None,
        deploy_channel: str = None,
        description: str = None,
        error_step: str = None,
        error_step_code: str = None,
        is_finish: bool = None,
        is_success: bool = None,
        msg: str = None,
        order_type: str = None,
        order_type_code: str = None,
        percent: int = None,
        platform_appid: str = None,
        plugin_declaration_hash: str = None,
        plugin_state: str = None,
        privacy_draft_id: str = None,
        privacy_revision: str = None,
        publish_diagnostics: str = None,
        publish_env: str = None,
        publish_number: str = None,
        publish_order_id: int = None,
        publish_time: str = None,
        readback_status: str = None,
        step_codes: List[str] = None,
        steps: List[str] = None,
        subchannel: str = None,
        submit_intent_status: str = None,
        updated_at: int = None,
        upload_attempt_id: str = None,
        upload_lease_state: str = None,
        upload_sequence: int = None,
        upload_ticket_state: str = None,
    ):
        # The SHA-256 digest of the build artifact, starting with sha256:.
        self.artifact_digest = artifact_digest
        # The review order ID returned after WeChat accepts the review submission for the candidate. This field is returned as a string.
        self.audit_id = audit_id
        # The ID of the binding record generated after the server associates the upload ticket with the artifact.
        self.binding_id = binding_id
        # Indicates whether quick rollback is supported.
        self.can_quick_revert = can_quick_revert
        # The ID of the WeChat mini program candidate version bound to the publish order.
        self.candidate_id = candidate_id
        # The current status of the candidate version. A value of PENDING_CONFIRMATION indicates that the version is prepared and pending user confirmation.
        self.candidate_status = candidate_status
        # The hash value of the code commit.
        self.commit_hash = commit_hash
        # The current step number.
        self.current_step = current_step
        # The code of the current publish step.
        self.current_step_code = current_step_code
        # The deployment channel.
        self.deploy_channel = deploy_channel
        # The application description.
        self.description = description
        # The publish process.
        self.error_step = error_step
        # The code of the publish step where the error occurred.
        self.error_step_code = error_step_code
        # Indicates whether the operation is completed.
        self.is_finish = is_finish
        # Indicates whether the resource allocation for the financial unit is successful. Valid values:
        # - true: The allocation is successful.
        # - false: The allocation fails.
        self.is_success = is_success
        # The error message.
        self.msg = msg
        # The sort type, such as ASC or DESC.
        self.order_type = order_type
        # The code of the publish order type.
        self.order_type_code = order_type_code
        # The transcoding progress.
        self.percent = percent
        # The AppID of the WeChat mini program bound to this release.
        self.platform_appid = platform_appid
        # The plugin declaration fingerprint of the candidate, used to verify whether the declaration remains consistent upon confirmation.
        self.plugin_declaration_hash = plugin_declaration_hash
        # The plugin declaration detection status of the artifact. A value of NO_PLUGINS_CONFIRMED indicates that the detection is completed and no plugin declarations are found.
        self.plugin_state = plugin_state
        # The ID of the privacy statement draft associated with the current candidate.
        self.privacy_draft_id = privacy_draft_id
        # The version check value of the current privacy statement, used to check whether the corresponding privacy statement has changed upon confirmation.
        self.privacy_revision = privacy_revision
        # The structured diagnostics of the publish process. This field is a JSON string and can be used to display categorized faults and corresponding actions.
        self.publish_diagnostics = publish_diagnostics
        # The publish purpose. A value of PREVIEW indicates the WeChat trial version, and PROD indicates the official release.
        self.publish_env = publish_env
        # The publish number.
        self.publish_number = publish_number
        # The publish order ID.
        self.publish_order_id = publish_order_id
        # The publish time, in the UTC format yyyy-MM-dd\"T\"HH:mm:ss.SSS\"Z\".
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.publish_time = publish_time
        # The readback status of the WeChat privacy statement. A value of READY indicates that the readback is ready.
        self.readback_status = readback_status
        # The list of publish step codes.
        self.step_codes = step_codes
        # The specific configurations of the component.
        self.steps = steps
        # The publish subchannel.
        self.subchannel = subchannel
        # The processing status of the review submission intent. A value of SUBMITTED indicates that WeChat has accepted the review submission.
        self.submit_intent_status = submit_intent_status
        # The latest update time of the publish status, in the Unix timestamp format in milliseconds.
        self.updated_at = updated_at
        # The ID of the attempt record used to distinguish different upload executions under the same candidate.
        self.upload_attempt_id = upload_attempt_id
        # The upload lease state for this upload. A value of RELEASED indicates that the lease is released.
        self.upload_lease_state = upload_lease_state
        # The sequence number of the upload for the same WeChat mini program, used to verify the upload corresponding to the candidate.
        self.upload_sequence = upload_sequence
        # The processing status of the upload ticket for this upload. A value of UPLOADED indicates that the upload corresponding to the ticket is confirmed as completed.
        self.upload_ticket_state = upload_ticket_state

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

        if self.binding_id is not None:
            result['BindingId'] = self.binding_id

        if self.can_quick_revert is not None:
            result['CanQuickRevert'] = self.can_quick_revert

        if self.candidate_id is not None:
            result['CandidateId'] = self.candidate_id

        if self.candidate_status is not None:
            result['CandidateStatus'] = self.candidate_status

        if self.commit_hash is not None:
            result['CommitHash'] = self.commit_hash

        if self.current_step is not None:
            result['CurrentStep'] = self.current_step

        if self.current_step_code is not None:
            result['CurrentStepCode'] = self.current_step_code

        if self.deploy_channel is not None:
            result['DeployChannel'] = self.deploy_channel

        if self.description is not None:
            result['Description'] = self.description

        if self.error_step is not None:
            result['ErrorStep'] = self.error_step

        if self.error_step_code is not None:
            result['ErrorStepCode'] = self.error_step_code

        if self.is_finish is not None:
            result['IsFinish'] = self.is_finish

        if self.is_success is not None:
            result['IsSuccess'] = self.is_success

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.order_type is not None:
            result['OrderType'] = self.order_type

        if self.order_type_code is not None:
            result['OrderTypeCode'] = self.order_type_code

        if self.percent is not None:
            result['Percent'] = self.percent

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

        if self.publish_diagnostics is not None:
            result['PublishDiagnostics'] = self.publish_diagnostics

        if self.publish_env is not None:
            result['PublishEnv'] = self.publish_env

        if self.publish_number is not None:
            result['PublishNumber'] = self.publish_number

        if self.publish_order_id is not None:
            result['PublishOrderId'] = self.publish_order_id

        if self.publish_time is not None:
            result['PublishTime'] = self.publish_time

        if self.readback_status is not None:
            result['ReadbackStatus'] = self.readback_status

        if self.step_codes is not None:
            result['StepCodes'] = self.step_codes

        if self.steps is not None:
            result['Steps'] = self.steps

        if self.subchannel is not None:
            result['Subchannel'] = self.subchannel

        if self.submit_intent_status is not None:
            result['SubmitIntentStatus'] = self.submit_intent_status

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        if self.upload_attempt_id is not None:
            result['UploadAttemptId'] = self.upload_attempt_id

        if self.upload_lease_state is not None:
            result['UploadLeaseState'] = self.upload_lease_state

        if self.upload_sequence is not None:
            result['UploadSequence'] = self.upload_sequence

        if self.upload_ticket_state is not None:
            result['UploadTicketState'] = self.upload_ticket_state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactDigest') is not None:
            self.artifact_digest = m.get('ArtifactDigest')

        if m.get('AuditId') is not None:
            self.audit_id = m.get('AuditId')

        if m.get('BindingId') is not None:
            self.binding_id = m.get('BindingId')

        if m.get('CanQuickRevert') is not None:
            self.can_quick_revert = m.get('CanQuickRevert')

        if m.get('CandidateId') is not None:
            self.candidate_id = m.get('CandidateId')

        if m.get('CandidateStatus') is not None:
            self.candidate_status = m.get('CandidateStatus')

        if m.get('CommitHash') is not None:
            self.commit_hash = m.get('CommitHash')

        if m.get('CurrentStep') is not None:
            self.current_step = m.get('CurrentStep')

        if m.get('CurrentStepCode') is not None:
            self.current_step_code = m.get('CurrentStepCode')

        if m.get('DeployChannel') is not None:
            self.deploy_channel = m.get('DeployChannel')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ErrorStep') is not None:
            self.error_step = m.get('ErrorStep')

        if m.get('ErrorStepCode') is not None:
            self.error_step_code = m.get('ErrorStepCode')

        if m.get('IsFinish') is not None:
            self.is_finish = m.get('IsFinish')

        if m.get('IsSuccess') is not None:
            self.is_success = m.get('IsSuccess')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('OrderType') is not None:
            self.order_type = m.get('OrderType')

        if m.get('OrderTypeCode') is not None:
            self.order_type_code = m.get('OrderTypeCode')

        if m.get('Percent') is not None:
            self.percent = m.get('Percent')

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

        if m.get('PublishDiagnostics') is not None:
            self.publish_diagnostics = m.get('PublishDiagnostics')

        if m.get('PublishEnv') is not None:
            self.publish_env = m.get('PublishEnv')

        if m.get('PublishNumber') is not None:
            self.publish_number = m.get('PublishNumber')

        if m.get('PublishOrderId') is not None:
            self.publish_order_id = m.get('PublishOrderId')

        if m.get('PublishTime') is not None:
            self.publish_time = m.get('PublishTime')

        if m.get('ReadbackStatus') is not None:
            self.readback_status = m.get('ReadbackStatus')

        if m.get('StepCodes') is not None:
            self.step_codes = m.get('StepCodes')

        if m.get('Steps') is not None:
            self.steps = m.get('Steps')

        if m.get('Subchannel') is not None:
            self.subchannel = m.get('Subchannel')

        if m.get('SubmitIntentStatus') is not None:
            self.submit_intent_status = m.get('SubmitIntentStatus')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        if m.get('UploadAttemptId') is not None:
            self.upload_attempt_id = m.get('UploadAttemptId')

        if m.get('UploadLeaseState') is not None:
            self.upload_lease_state = m.get('UploadLeaseState')

        if m.get('UploadSequence') is not None:
            self.upload_sequence = m.get('UploadSequence')

        if m.get('UploadTicketState') is not None:
            self.upload_ticket_state = m.get('UploadTicketState')

        return self

