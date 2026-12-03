# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class FetchGitResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.FetchGitResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result of the fetch operation.
        self.data = data
        # The business error code. This parameter is not empty when success is false, and is empty when success is true.
        self.error_code = error_code
        # The business error message. This parameter is not empty when success is false, and is empty when success is true.
        self.error_message = error_message
        # The business status code, which is always 200. The success field indicates whether the business request is successful.
        self.http_code = http_code
        # The request ID.
        self.request_id = request_id
        # Indicates whether the business request is successful.
        self.success = success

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

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.FetchGitResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class FetchGitResponseBodyData(DaraModel):
    def __init__(
        self,
        fetch_success: bool = None,
        latest_commit_id: str = None,
        message: str = None,
        remote_has_updated: bool = None,
    ):
        # Indicates whether the fetch operation is successful.
        self.fetch_success = fetch_success
        # The latest commit ID of the remote repository.
        self.latest_commit_id = latest_commit_id
        # The message of the fetch operation.
        self.message = message
        # Indicates whether the remote repository has updates.
        self.remote_has_updated = remote_has_updated

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fetch_success is not None:
            result['fetchSuccess'] = self.fetch_success

        if self.latest_commit_id is not None:
            result['latestCommitId'] = self.latest_commit_id

        if self.message is not None:
            result['message'] = self.message

        if self.remote_has_updated is not None:
            result['remoteHasUpdated'] = self.remote_has_updated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fetchSuccess') is not None:
            self.fetch_success = m.get('fetchSuccess')

        if m.get('latestCommitId') is not None:
            self.latest_commit_id = m.get('latestCommitId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('remoteHasUpdated') is not None:
            self.remote_has_updated = m.get('remoteHasUpdated')

        return self

