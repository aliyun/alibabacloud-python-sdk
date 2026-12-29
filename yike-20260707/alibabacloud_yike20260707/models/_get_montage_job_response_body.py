# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_yike20260707 import models as main_models
from darabonba.model import DaraModel

class GetMontageJobResponseBody(DaraModel):
    def __init__(
        self,
        montage_job: main_models.GetMontageJobResponseBodyMontageJob = None,
        request_id: str = None,
    ):
        # The intelligent video montage task information.
        self.montage_job = montage_job
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.montage_job:
            self.montage_job.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.montage_job is not None:
            result['MontageJob'] = self.montage_job.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MontageJob') is not None:
            temp_model = main_models.GetMontageJobResponseBodyMontageJob()
            self.montage_job = temp_model.from_map(m.get('MontageJob'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetMontageJobResponseBodyMontageJob(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        project_id: str = None,
        result_urls: str = None,
        stage: str = None,
        status: str = None,
        timelines: str = None,
    ):
        # The ID of the parent montage task.
        self.job_id = job_id
        # The ID of the editing project.
        self.project_id = project_id
        # The list of final videos. The value is a JSON array string that contains fields such as Url, MediaId, and Duration. The duration is measured in seconds.
        self.result_urls = result_urls
        # The current stage of the task. Valid values: ShotsScript, MaterialSupplement, EditAssemble, and Completed.
        self.stage = stage
        # The status of the task. Valid values: Queued, Running, Succeeded, and Failed.
        self.status = status
        # The list of timelines returned when only timelines are output. The value is a JSON array string that contains fields such as TimelineId and DownloadURL.
        self.timelines = timelines

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.result_urls is not None:
            result['ResultUrls'] = self.result_urls

        if self.stage is not None:
            result['Stage'] = self.stage

        if self.status is not None:
            result['Status'] = self.status

        if self.timelines is not None:
            result['Timelines'] = self.timelines

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResultUrls') is not None:
            self.result_urls = m.get('ResultUrls')

        if m.get('Stage') is not None:
            self.stage = m.get('Stage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Timelines') is not None:
            self.timelines = m.get('Timelines')

        return self

