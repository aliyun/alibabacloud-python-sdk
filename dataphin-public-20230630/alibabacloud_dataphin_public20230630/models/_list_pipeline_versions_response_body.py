# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListPipelineVersionsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListPipelineVersionsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The backend response code.
        self.code = code
        # The list of submitted versions.
        self.data = data
        # The HTTP response code.
        self.http_status_code = http_status_code
        # The error message returned when the request fails.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful.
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
            temp_model = main_models.ListPipelineVersionsResponseBodyData()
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

class ListPipelineVersionsResponseBodyData(DaraModel):
    def __init__(
        self,
        versions: List[main_models.ListPipelineVersionsResponseBodyDataVersions] = None,
    ):
        # Returns up to 100 recent submit records in descending order of Version, excluding unsubmitted drafts. The first record is the latest submission, which may not be published in dual-environment projects.
        self.versions = versions

    def validate(self):
        if self.versions:
            for v1 in self.versions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Versions'] = []
        if self.versions is not None:
            for k1 in self.versions:
                result['Versions'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.versions = []
        if m.get('Versions') is not None:
            for k1 in m.get('Versions'):
                temp_model = main_models.ListPipelineVersionsResponseBodyDataVersions()
                self.versions.append(temp_model.from_map(k1))

        return self

class ListPipelineVersionsResponseBodyDataVersions(DaraModel):
    def __init__(
        self,
        comment: str = None,
        published: bool = None,
        submit_time: int = None,
        submitter: str = None,
        version: int = None,
    ):
        # The submission comment.
        self.comment = comment
        # Specifies whether the version is published. Valid values: true: Published. false: Not published.
        self.published = published
        # The submission time. It is a UNIX timestamp in milliseconds.
        self.submit_time = submit_time
        # The display name of the submitter. Do not use this field if the user ID is required.
        self.submitter = submitter
        # The submitted version.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.published is not None:
            result['Published'] = self.published

        if self.submit_time is not None:
            result['SubmitTime'] = self.submit_time

        if self.submitter is not None:
            result['Submitter'] = self.submitter

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Published') is not None:
            self.published = m.get('Published')

        if m.get('SubmitTime') is not None:
            self.submit_time = m.get('SubmitTime')

        if m.get('Submitter') is not None:
            self.submitter = m.get('Submitter')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

