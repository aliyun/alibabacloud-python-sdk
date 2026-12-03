# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_yike20260707 import models as main_models
from darabonba.model import DaraModel

class GetVideoRemakeRenderJobResponseBody(DaraModel):
    def __init__(
        self,
        job: main_models.GetVideoRemakeRenderJobResponseBodyJob = None,
        request_id: str = None,
    ):
        # The job details. The results are returned incrementally as the job progresses through stages. Artifacts that are not yet generated may be empty.
        self.job = job
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.job:
            self.job.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job is not None:
            result['Job'] = self.job.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Job') is not None:
            temp_model = main_models.GetVideoRemakeRenderJobResponseBodyJob()
            self.job = temp_model.from_map(m.get('Job'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetVideoRemakeRenderJobResponseBodyJob(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
        job_id: str = None,
        job_result: main_models.GetVideoRemakeRenderJobResponseBodyJobJobResult = None,
        remake_type: str = None,
        stage: str = None,
        status: str = None,
        user_data: str = None,
    ):
        # The error code. This field is empty if the job is successful.
        self.error_code = error_code
        # The error message. This field is empty if the job is successful.
        self.error_message = error_message
        # The ID of the viral video remake job.
        self.job_id = job_id
        # The task result of the node, which includes partially or fully generated artifacts. Artifacts that are not yet generated are empty.
        self.job_result = job_result
        # The remake type specified when the job was submitted. Valid values: structure-remake (structure remake) and element-remake (element remake).
        self.remake_type = remake_type
        # The current generation stage. Valid values: Preparing (preparation), Analyzing (content comprehension), Generating (creative script generation), and Rendering (rendering).
        self.stage = stage
        # The job status.
        self.status = status
        # The user-defined data. The user data specified when the job was submitted is returned as is.
        self.user_data = user_data

    def validate(self):
        if self.job_result:
            self.job_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_result is not None:
            result['JobResult'] = self.job_result.to_map()

        if self.remake_type is not None:
            result['RemakeType'] = self.remake_type

        if self.stage is not None:
            result['Stage'] = self.stage

        if self.status is not None:
            result['Status'] = self.status

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobResult') is not None:
            temp_model = main_models.GetVideoRemakeRenderJobResponseBodyJobJobResult()
            self.job_result = temp_model.from_map(m.get('JobResult'))

        if m.get('RemakeType') is not None:
            self.remake_type = m.get('RemakeType')

        if m.get('Stage') is not None:
            self.stage = m.get('Stage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class GetVideoRemakeRenderJobResponseBodyJobJobResult(DaraModel):
    def __init__(
        self,
        comprehension_result: str = None,
        output: main_models.GetVideoRemakeRenderJobResponseBodyJobJobResultOutput = None,
        script_result: str = None,
    ):
        # The download URL of the JSON file for the content comprehension result.
        self.comprehension_result = comprehension_result
        # The rendered video result. This field is empty if no valid video is generated.
        self.output = output
        # The download URL of the JSON file for the creative script.
        self.script_result = script_result

    def validate(self):
        if self.output:
            self.output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comprehension_result is not None:
            result['ComprehensionResult'] = self.comprehension_result

        if self.output is not None:
            result['Output'] = self.output.to_map()

        if self.script_result is not None:
            result['ScriptResult'] = self.script_result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ComprehensionResult') is not None:
            self.comprehension_result = m.get('ComprehensionResult')

        if m.get('Output') is not None:
            temp_model = main_models.GetVideoRemakeRenderJobResponseBodyJobJobResultOutput()
            self.output = temp_model.from_map(m.get('Output'))

        if m.get('ScriptResult') is not None:
            self.script_result = m.get('ScriptResult')

        return self

class GetVideoRemakeRenderJobResponseBodyJobJobResultOutput(DaraModel):
    def __init__(
        self,
        editing_project_id: str = None,
        language: str = None,
        media_url: str = None,
    ):
        # The ID of the online editing project. You can use this ID to perform secondary editing on the rendered video. This field may be empty.
        self.editing_project_id = editing_project_id
        # The voiceover language of the rendered video.
        self.language = language
        # The download URL of the rendered video.
        self.media_url = media_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.editing_project_id is not None:
            result['EditingProjectId'] = self.editing_project_id

        if self.language is not None:
            result['Language'] = self.language

        if self.media_url is not None:
            result['MediaUrl'] = self.media_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EditingProjectId') is not None:
            self.editing_project_id = m.get('EditingProjectId')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('MediaUrl') is not None:
            self.media_url = m.get('MediaUrl')

        return self

