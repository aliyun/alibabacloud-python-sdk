# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetModelAsyncResultResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetModelAsyncResultResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check this code together with Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The overall and itemized results of the operation. A successful request does not mean the original operation succeeded. Check Status first.
        self.data = data
        # The HTTP status code of the current request. The success of the business operation depends on Success and the specific operation result.
        self.http_status_code = http_status_code
        # The result description of the request. If the request fails, check this message together with Code and RequestId to locate the issue.
        self.message = message
        # The tracking ID of the current request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the current request is successful. If the value is false, check Code and Message. If the value is true, you must still check Data.Status to determine the result of the original operation.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetModelAsyncResultResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetModelAsyncResultResponseBodyData(DaraModel):
    def __init__(
        self,
        approval_info: main_models.GetModelAsyncResultResponseBodyDataApprovalInfo = None,
        failed_count: int = None,
        items: List[main_models.GetModelAsyncResultResponseBodyDataItems] = None,
        publish_required: bool = None,
        status: str = None,
        success_count: int = None,
        total_count: int = None,
    ):
        # Returned when a common dimension or fact table submission involves code review. Submissions of metrics and business filters, as well as offline and deletion operations, do not require approval. After approval is granted, you must still query the final status of the operation.
        self.approval_info = approval_info
        # The number of failed objects, including those with FAILED, REJECTED, and REVOKED statuses. If the operation is not complete, the sum of successful and failed objects may be less than the total count.
        self.failed_count = failed_count
        # The details returned by operation object. For batch operations, match the input IDs by ModelId and check the status and errors item by item.
        self.items = items
        # Returned only for submission operations. A value of true indicates that the submission must still be published to the production environment after it succeeds. A value of false indicates that no separate publishing is required. Omitted for offline and deletion operations.
        self.publish_required = publish_required
        # For a single object, this is consistent with the Status of the item in Items. Valid values: RUNNING, SUCCESS, and FAILED. Depending on the submission scenario, WARNING and INTERRUPTED may also be returned. For table submissions that involve approval, WAITING_APPROVAL, REJECTED, and REVOKED may also be returned. For multiple objects, only RUNNING (processing), SUCCESS (all successful), FAILED (all failed), or PARTIAL_SUCCESS (partially successful) is returned. Check the details by ModelId.
        self.status = status
        # The number of successful objects, including those with SUCCESS and WARNING statuses. Check the warning messages.
        self.success_count = success_count
        # The number of objects involved in the current operation, including objects that have not finished processing.
        self.total_count = total_count

    def validate(self):
        if self.approval_info:
            self.approval_info.validate()
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_info is not None:
            result['ApprovalInfo'] = self.approval_info.to_map()

        if self.failed_count is not None:
            result['FailedCount'] = self.failed_count

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.publish_required is not None:
            result['PublishRequired'] = self.publish_required

        if self.status is not None:
            result['Status'] = self.status

        if self.success_count is not None:
            result['SuccessCount'] = self.success_count

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalInfo') is not None:
            temp_model = main_models.GetModelAsyncResultResponseBodyDataApprovalInfo()
            self.approval_info = temp_model.from_map(m.get('ApprovalInfo'))

        if m.get('FailedCount') is not None:
            self.failed_count = m.get('FailedCount')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.GetModelAsyncResultResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PublishRequired') is not None:
            self.publish_required = m.get('PublishRequired')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SuccessCount') is not None:
            self.success_count = m.get('SuccessCount')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class GetModelAsyncResultResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
        model_id: int = None,
        object_id: str = None,
        object_type: str = None,
        status: str = None,
    ):
        # The error code for the item. If the value is NONE_DEPENDENCY, NODE_NOT_FOUND, or LACK_DEPENDENCY, check the upstream nodes and dependency configurations. For other errors, troubleshoot based on ErrorMessage.
        self.error_code = error_code
        # The details of the failure, interruption, or warning for the object. After fixing the issue, retry only for the objects that need processing.
        self.error_message = error_message
        # The original object ID of the current operation. When operating on metrics or business filters, this is the corresponding metric or filter ID. For batch operations, use this field to match the input.
        self.model_id = model_id
        # The ID string of the published object. This may be empty during submission, and multiple metrics may share the same published object. For offline or deletion operations, this corresponds to the model ID. Use ModelId to match the original input.
        self.object_id = object_id
        # The object type. Valid values: DIM_LOGICAL_TABLE (dimension table), FCT_LOGICAL_TABLE (fact table), SUMMARY_LOGICAL_TABLE (aggregate table), ATOM_INDEX (atomic metric), BIZ_CONDITION (business filter), and DERIVED_INDEX (derived metric). Submitting an existing calculated metric may return CALC_DERIVED_INDEX. Submitting an existing expert mode metric may return DOMAIN_SUMMARY_TABLE or UNIT_SUMMARY_TABLE. Automatically calculated metrics created in batches are processed as DERIVED_INDEX.
        self.object_type = object_type
        # For offline, deletion, enumeration or virtual dimension submission, and derived metric submission, only RUNNING, SUCCESS, and FAILED are returned. Other submissions may also return WARNING or INTERRUPTED. Table submissions that involve approval may also return WAITING_APPROVAL, REJECTED, and REVOKED.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetModelAsyncResultResponseBodyDataApprovalInfo(DaraModel):
    def __init__(
        self,
        apply_id: int = None,
        approval_status: str = None,
        approval_type: str = None,
        flow_id: int = None,
    ):
        # The ID of the current approval application, used to locate the approval ticket. Do not use it as SubmissionId.
        self.apply_id = apply_id
        # The approval status. Valid values:
        # - WAITING_APPROVAL: Pending approval.
        # - APPROVED: Approved.
        # - REJECTED: Rejected.
        # - REVOKED: Revoked.
        # - FAILED: Approval failed.
        self.approval_status = approval_status
        # The approval type. A value of OBJECT_CODE_REVIEW indicates object code review.
        self.approval_type = approval_type
        # The ID of the approval flow, used to locate the review process. To query the current operation, pass the original SubmissionId.
        self.flow_id = flow_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apply_id is not None:
            result['ApplyId'] = self.apply_id

        if self.approval_status is not None:
            result['ApprovalStatus'] = self.approval_status

        if self.approval_type is not None:
            result['ApprovalType'] = self.approval_type

        if self.flow_id is not None:
            result['FlowId'] = self.flow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplyId') is not None:
            self.apply_id = m.get('ApplyId')

        if m.get('ApprovalStatus') is not None:
            self.approval_status = m.get('ApprovalStatus')

        if m.get('ApprovalType') is not None:
            self.approval_type = m.get('ApprovalType')

        if m.get('FlowId') is not None:
            self.flow_id = m.get('FlowId')

        return self

