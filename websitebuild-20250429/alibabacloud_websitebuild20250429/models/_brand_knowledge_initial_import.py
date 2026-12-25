# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeInitialImport(DaraModel):
    def __init__(
        self,
        analysis: main_models.BrandKnowledgeProfileAnalysis = None,
        completed_count: int = None,
        document_ids: List[str] = None,
        error_code: str = None,
        error_message: str = None,
        expected_version: int = None,
        knowledge_base_id: str = None,
        phase: str = None,
        status: str = None,
        task_id: str = None,
        total_count: int = None,
        urls: List[str] = None,
        website_id: str = None,
    ):
        self.analysis = analysis
        self.completed_count = completed_count
        self.document_ids = document_ids
        self.error_code = error_code
        self.error_message = error_message
        self.expected_version = expected_version
        self.knowledge_base_id = knowledge_base_id
        self.phase = phase
        self.status = status
        self.task_id = task_id
        self.total_count = total_count
        self.urls = urls
        self.website_id = website_id

    def validate(self):
        if self.analysis:
            self.analysis.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis is not None:
            result['Analysis'] = self.analysis.to_map()

        if self.completed_count is not None:
            result['CompletedCount'] = self.completed_count

        if self.document_ids is not None:
            result['DocumentIds'] = self.document_ids

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.expected_version is not None:
            result['ExpectedVersion'] = self.expected_version

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.phase is not None:
            result['Phase'] = self.phase

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.urls is not None:
            result['Urls'] = self.urls

        if self.website_id is not None:
            result['WebsiteId'] = self.website_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Analysis') is not None:
            temp_model = main_models.BrandKnowledgeProfileAnalysis()
            self.analysis = temp_model.from_map(m.get('Analysis'))

        if m.get('CompletedCount') is not None:
            self.completed_count = m.get('CompletedCount')

        if m.get('DocumentIds') is not None:
            self.document_ids = m.get('DocumentIds')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ExpectedVersion') is not None:
            self.expected_version = m.get('ExpectedVersion')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('Phase') is not None:
            self.phase = m.get('Phase')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('Urls') is not None:
            self.urls = m.get('Urls')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        return self

