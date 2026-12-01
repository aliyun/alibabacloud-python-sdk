# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartWorkflowRequest(DaraModel):
    def __init__(
        self,
        skip_input_verification: bool = None,
        task_input: str = None,
        user_data: str = None,
        workflow_id: str = None,
    ):
        # Specifies whether to skip the input path verification for the workflow. This parameter takes effect only when the workflow input is an OSS file. We recommend that you do not skip the verification to avoid errors caused by incorrect paths. If this parameter is not specified, the default value is false. Valid values:
        # 
        # - **true**: Skip the verification.
        # 
        # - **false**: Do not skip the verification.
        self.skip_input_verification = skip_input_verification
        # The workflow input. Currently, media asset types and OSS files are supported.
        # 
        # Type: the supported media object type. Valid values:
        # 
        # - OSS: an OSS file.
        # 
        # - Media: a media asset ID.
        # 
        # Media: the media value. Valid values:
        # 
        # - If Type is set to OSS, the value is a URL that supports the OSS protocol and HTTP protocol.
        # 
        # - If Type is set to Media, the value is a media asset ID.
        self.task_input = task_input
        # The custom settings in JSON format. The maximum length is 512 bytes. [Custom callback URL configuration](https://help.aliyun.com/document_detail/451631.html) is supported.
        self.user_data = user_data
        # The workflow template ID. You can view the template ID in the [Intelligent Media Services console](https://ims.console.aliyun.com/settings/workflow/list) by navigating to Configuration Management > Workflow Template.
        self.workflow_id = workflow_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.skip_input_verification is not None:
            result['SkipInputVerification'] = self.skip_input_verification

        if self.task_input is not None:
            result['TaskInput'] = self.task_input

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SkipInputVerification') is not None:
            self.skip_input_verification = m.get('SkipInputVerification')

        if m.get('TaskInput') is not None:
            self.task_input = m.get('TaskInput')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        return self

