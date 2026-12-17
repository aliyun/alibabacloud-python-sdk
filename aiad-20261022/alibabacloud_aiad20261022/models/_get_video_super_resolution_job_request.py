# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetVideoSuperResolutionJobRequest(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        team_id: str = None,
        yike_lang: str = None,
    ):
        # The job ID returned by calling SubmitVideoSuperResolutionJob. The value must be 1 to 64 characters in length and cannot be empty or contain control characters.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The ID of the team to which the query scope belongs. Only the default team of the current account is supported. If this parameter is not specified, the default team is used.
        self.team_id = team_id
        # The optional language for displaying error messages, such as zh-CN and en-US. This parameter only affects the displayed text and does not change the error code or job status.
        self.yike_lang = yike_lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.team_id is not None:
            result['TeamId'] = self.team_id

        if self.yike_lang is not None:
            result['YikeLang'] = self.yike_lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('TeamId') is not None:
            self.team_id = m.get('TeamId')

        if m.get('YikeLang') is not None:
            self.yike_lang = m.get('YikeLang')

        return self

