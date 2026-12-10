# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetSQLJobDiagnosisResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetSQLJobDiagnosisResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The diagnostic results of the SQL job.
        self.data = data
        # The error code. This parameter is empty if the request is successful.
        self.error_code = error_code
        # The error message. This parameter is empty if the request is successful.
        self.error_msg = error_msg
        # The HTTP status code in the response body. This parameter is empty if the query is successful.
        self.http_code = http_code
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetSQLJobDiagnosisResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetSQLJobDiagnosisResponseBodyData(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        job_insight_id: str = None,
        project_name: str = None,
        scene_results: List[main_models.GetSQLJobDiagnosisResponseBodyDataSceneResults] = None,
    ):
        # The ID of the diagnosed job instance.
        self.instance_id = instance_id
        # The real-time diagnostic task ID.
        self.job_insight_id = job_insight_id
        # The name of the project to which the diagnosed job belongs.
        self.project_name = project_name
        # The list of results for job diagnostic scenarios.
        self.scene_results = scene_results

    def validate(self):
        if self.scene_results:
            for v1 in self.scene_results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.job_insight_id is not None:
            result['jobInsightId'] = self.job_insight_id

        if self.project_name is not None:
            result['projectName'] = self.project_name

        result['sceneResults'] = []
        if self.scene_results is not None:
            for k1 in self.scene_results:
                result['sceneResults'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('jobInsightId') is not None:
            self.job_insight_id = m.get('jobInsightId')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        self.scene_results = []
        if m.get('sceneResults') is not None:
            for k1 in m.get('sceneResults'):
                temp_model = main_models.GetSQLJobDiagnosisResponseBodyDataSceneResults()
                self.scene_results.append(temp_model.from_map(k1))

        return self

class GetSQLJobDiagnosisResponseBodyDataSceneResults(DaraModel):
    def __init__(
        self,
        description: str = None,
        params: Dict[str, str] = None,
        scene: str = None,
        scene_tag: str = None,
        summary: str = None,
        type: str = None,
    ):
        # The detailed diagnostic description for the current scenario.
        self.description = description
        # The parameters of the diagnostic scenario. The key is the parameter name of the description template, and the value is the text used for display.
        self.params = params
        # The display name of the diagnostic scenario.
        self.scene = scene
        # The identifier of the job diagnostic scenario.
        self.scene_tag = scene_tag
        # The summary of the diagnostic results for the current scenario.
        self.summary = summary
        # The type of the diagnostic scenario, such as WARNING or ERROR.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.params is not None:
            result['params'] = self.params

        if self.scene is not None:
            result['scene'] = self.scene

        if self.scene_tag is not None:
            result['sceneTag'] = self.scene_tag

        if self.summary is not None:
            result['summary'] = self.summary

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('params') is not None:
            self.params = m.get('params')

        if m.get('scene') is not None:
            self.scene = m.get('scene')

        if m.get('sceneTag') is not None:
            self.scene_tag = m.get('sceneTag')

        if m.get('summary') is not None:
            self.summary = m.get('summary')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

