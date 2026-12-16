# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class GetImageGenerationTaskForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        error_code: str = None,
        error_msg: str = None,
        module: main_models.GetImageGenerationTaskForPartnerResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        success: bool = None,
        synchro: bool = None,
    ):
        # The detailed cause of access denial. This field is returned only in scenarios such as RAM authentication failures.
        self.access_denied_detail = access_denied_detail
        # Specifies whether the caller is allowed to retry the current request.
        self.allow_retry = allow_retry
        # The name of the application that generated the error code.
        self.app_name = app_name
        # The dynamic error code returned by the platform, which is used to supplement the specific error description.
        self.dynamic_code = dynamic_code
        # The dynamic error message, which is used to replace parameter placeholders in the error message.
        self.dynamic_message = dynamic_message
        # The list of error parameters returned, which is used to describe the parameters involved in the error.
        self.error_args = error_args
        # The error code returned when the request fails. This field is empty when the request is successful.
        self.error_code = error_code
        # The error message returned when the request fails. This field is empty when the request is successful.
        self.error_msg = error_msg
        # The business response data, which includes the task ID, execution status, statistics, and successful image results.
        self.module = module
        # The unique identifier of the request, which is used to locate and troubleshoot issues.
        self.request_id = request_id
        # The root cause error code, which is used to troubleshoot downstream or internal service exceptions.
        self.root_error_code = root_error_code
        # The root cause error message, which is used to troubleshoot downstream or internal service exceptions.
        self.root_error_msg = root_error_msg
        # Specifies whether the current query request is successful. A success only indicates that the query operation is successful. For the status and result of the task itself, refer to the Module field.
        self.success = success
        # The synchronization processing identifier compatible with the legacy result structure. It does not indicate that the image generation task synchronization is complete.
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

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root_error_code is not None:
            result['RootErrorCode'] = self.root_error_code

        if self.root_error_msg is not None:
            result['RootErrorMsg'] = self.root_error_msg

        if self.success is not None:
            result['Success'] = self.success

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

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('Module') is not None:
            temp_model = main_models.GetImageGenerationTaskForPartnerResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RootErrorCode') is not None:
            self.root_error_code = m.get('RootErrorCode')

        if m.get('RootErrorMsg') is not None:
            self.root_error_msg = m.get('RootErrorMsg')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Synchro') is not None:
            self.synchro = m.get('Synchro')

        return self

class GetImageGenerationTaskForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        failed_count: int = None,
        generated_count: int = None,
        pending_count: int = None,
        results: List[main_models.GetImageGenerationTaskForPartnerResponseBodyModuleResults] = None,
        status: str = None,
        success_count: int = None,
        task_id: str = None,
        total_count: int = None,
    ):
        # The number of explicitly failed items, including items that failed to save after generation.
        self.failed_count = failed_count
        # The number of images successfully generated by the model, which may be greater than SuccessCount. When metering is required, a save failure after successful generation may still consume inspiration points. This field does not indicate that the deduction is completed.
        self.generated_count = generated_count
        # The number of unfinished items. It is 0 in the final state.
        self.pending_count = pending_count
        # The list of successful images only, sorted in ascending order by the original Index. It is an empty list when there are no successful items. For sites, the original image URL of the model is returned by default, and only successfully saved items are returned after the material switch is enabled. No placeholders are used for failed items.
        self.results = results
        # The task status. Valid values:
        # - PENDING: Not started.
        # - RUNNING: Executing.
        # - SUCCEEDED: All completed according to the result policy.
        # - PARTIALLY_SUCCEEDED: All finished but partially failed.
        # - FAILED: All finished with no successful items.
        # A failed task can still be queried successfully.
        self.status = status
        # The number of images generated and completed according to the result policy, which is consistent with the length of the Results list. For sites, the original image is returned by default, and saving is required only when the material switch is enabled.
        self.success_count = success_count
        # The UUID of the accepted task.
        self.task_id = task_id
        # The total number of accepted images, ranging from 1 to 10. It equals the sum of the number of successful, failed, and pending images.
        self.total_count = total_count

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failed_count is not None:
            result['FailedCount'] = self.failed_count

        if self.generated_count is not None:
            result['GeneratedCount'] = self.generated_count

        if self.pending_count is not None:
            result['PendingCount'] = self.pending_count

        result['Results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['Results'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        if self.success_count is not None:
            result['SuccessCount'] = self.success_count

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FailedCount') is not None:
            self.failed_count = m.get('FailedCount')

        if m.get('GeneratedCount') is not None:
            self.generated_count = m.get('GeneratedCount')

        if m.get('PendingCount') is not None:
            self.pending_count = m.get('PendingCount')

        self.results = []
        if m.get('Results') is not None:
            for k1 in m.get('Results'):
                temp_model = main_models.GetImageGenerationTaskForPartnerResponseBodyModuleResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SuccessCount') is not None:
            self.success_count = m.get('SuccessCount')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class GetImageGenerationTaskForPartnerResponseBodyModuleResults(DaraModel):
    def __init__(
        self,
        image_url: str = None,
        index: int = None,
    ):
        # The image result URL. For non-site scenarios, it is the CDN URL of the partner shared image library. For site scenarios, the original image link of the model is returned by default, which may have an expiration time. The caller should download and save it promptly, as queries do not refresh the link. After the server-side Diamond material switch is enabled, it is the URL of the site material center.
        self.image_url = image_url
        # The original input index starting from 0. Failed items are not renumbered after being filtered out.
        self.index = index

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.index is not None:
            result['Index'] = self.index

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('Index') is not None:
            self.index = m.get('Index')

        return self

