# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_iacservice20210806 import models as main_models
from darabonba.model import DaraModel

class GetStackTriggerResultResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        stack_result: main_models.GetStackTriggerResultResponseBodyStackResult = None,
        trigger_id: str = None,
    ):
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # The execution results of the specified stack in the current trigger operation.
        self.stack_result = stack_result
        # The ID of the trigger operation. This ID is used together with the stack ID to query the execution results.
        self.trigger_id = trigger_id

    def validate(self):
        if self.stack_result:
            self.stack_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.stack_result is not None:
            result['stackResult'] = self.stack_result.to_map()

        if self.trigger_id is not None:
            result['triggerId'] = self.trigger_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('stackResult') is not None:
            temp_model = main_models.GetStackTriggerResultResponseBodyStackResult()
            self.stack_result = temp_model.from_map(m.get('stackResult'))

        if m.get('triggerId') is not None:
            self.trigger_id = m.get('triggerId')

        return self

class GetStackTriggerResultResponseBodyStackResult(DaraModel):
    def __init__(
        self,
        deployments: List[main_models.GetStackTriggerResultResponseBodyStackResultDeployments] = None,
        error_code: str = None,
        message: str = None,
        stack_id: str = None,
        stack_name: str = None,
        stack_status: str = None,
        triggered_status: str = None,
    ):
        # The list of deployment details for the current stack. This list may be empty if the deployment records have not been generated.
        self.deployments = deployments
        # The error code returned when the execution of the current stack fails. For example, `StackDeployment.NotFound` may be returned if no deployment records are found.
        self.error_code = error_code
        # The description of the execution results for the current stack. If the execution fails, you can troubleshoot the cause by checking the error code and deployment details.
        self.message = message
        # The ID of the stack. You must use the stack ID specified during the trigger operation to query the results.
        self.stack_id = stack_id
        # The name of the stack.
        self.stack_name = stack_name
        # The execution status of the current stack. For example, `Waiting` indicates that the execution is pending, `Deploying` indicates that the execution is in progress, `Deployed` indicates that the current operation is complete, and `Errored` indicates that the execution failed. `Deployed` may also be returned when a plan is complete. Check the deployment details to determine whether the resource changes have been executed.
        self.stack_status = stack_status
        # The overall status of the trigger event. For example, `Running` indicates that the event continues to execute, `Success` indicates success, `Errored` indicates that the event failed, and `Canceled` indicates that the event was canceled. This field may not be returned for a historical record.
        self.triggered_status = triggered_status

    def validate(self):
        if self.deployments:
            for v1 in self.deployments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['deployments'] = []
        if self.deployments is not None:
            for k1 in self.deployments:
                result['deployments'].append(k1.to_map() if k1 else None)

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.message is not None:
            result['message'] = self.message

        if self.stack_id is not None:
            result['stackId'] = self.stack_id

        if self.stack_name is not None:
            result['stackName'] = self.stack_name

        if self.stack_status is not None:
            result['stackStatus'] = self.stack_status

        if self.triggered_status is not None:
            result['triggeredStatus'] = self.triggered_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.deployments = []
        if m.get('deployments') is not None:
            for k1 in m.get('deployments'):
                temp_model = main_models.GetStackTriggerResultResponseBodyStackResultDeployments()
                self.deployments.append(temp_model.from_map(k1))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('stackId') is not None:
            self.stack_id = m.get('stackId')

        if m.get('stackName') is not None:
            self.stack_name = m.get('stackName')

        if m.get('stackStatus') is not None:
            self.stack_status = m.get('stackStatus')

        if m.get('triggeredStatus') is not None:
            self.triggered_status = m.get('triggeredStatus')

        return self

class GetStackTriggerResultResponseBodyStackResultDeployments(DaraModel):
    def __init__(
        self,
        deployment_name: str = None,
        job_result: str = None,
        status: str = None,
        url: str = None,
    ):
        # The name of the deployment.
        self.deployment_name = deployment_name
        # The execution results or failure cause returned by the job.
        self.job_result = job_result
        # The job status corresponding to the deployment. For example, `Planning` indicates that a plan is being generated, `Planned` indicates that the plan has been generated, and `Applied` indicates that the changes have been applied.
        self.status = status
        # The URL used to view the execution details of the deployment.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deployment_name is not None:
            result['deploymentName'] = self.deployment_name

        if self.job_result is not None:
            result['jobResult'] = self.job_result

        if self.status is not None:
            result['status'] = self.status

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deploymentName') is not None:
            self.deployment_name = m.get('deploymentName')

        if m.get('jobResult') is not None:
            self.job_result = m.get('jobResult')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

