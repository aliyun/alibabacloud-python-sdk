# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeWebsiteTask(DaraModel):
    def __init__(
        self,
        analysis: main_models.BrandKnowledgeProfileAnalysis = None,
        analysis_status: str = None,
        brand_name: str = None,
        capture_scope: str = None,
        deadline_at: str = None,
        description: str = None,
        error_code: str = None,
        error_message: str = None,
        evidence: List[main_models.BrandKnowledgeProfileEvidence] = None,
        identifier_list: List[str] = None,
        import_status: str = None,
        knowledge_base_id: str = None,
        latest_analysis_status: str = None,
        latest_fetch_status: str = None,
        latest_import_status: str = None,
        pages: List[main_models.BrandKnowledgeWebsitePage] = None,
        phase: str = None,
        platform_fallback: bool = None,
        refresh_material_id: str = None,
        research_json: str = None,
        research_reason: str = None,
        research_status: str = None,
        source_domain_type: str = None,
        source_url: str = None,
        status: str = None,
        task_id: str = None,
    ):
        self.analysis = analysis
        self.analysis_status = analysis_status
        self.brand_name = brand_name
        self.capture_scope = capture_scope
        self.deadline_at = deadline_at
        self.description = description
        self.error_code = error_code
        self.error_message = error_message
        self.evidence = evidence
        self.identifier_list = identifier_list
        self.import_status = import_status
        self.knowledge_base_id = knowledge_base_id
        self.latest_analysis_status = latest_analysis_status
        self.latest_fetch_status = latest_fetch_status
        self.latest_import_status = latest_import_status
        self.pages = pages
        self.phase = phase
        self.platform_fallback = platform_fallback
        self.refresh_material_id = refresh_material_id
        self.research_json = research_json
        self.research_reason = research_reason
        self.research_status = research_status
        self.source_domain_type = source_domain_type
        self.source_url = source_url
        self.status = status
        self.task_id = task_id

    def validate(self):
        if self.analysis:
            self.analysis.validate()
        if self.evidence:
            for v1 in self.evidence:
                 if v1:
                    v1.validate()
        if self.pages:
            for v1 in self.pages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis is not None:
            result['Analysis'] = self.analysis.to_map()

        if self.analysis_status is not None:
            result['AnalysisStatus'] = self.analysis_status

        if self.brand_name is not None:
            result['BrandName'] = self.brand_name

        if self.capture_scope is not None:
            result['CaptureScope'] = self.capture_scope

        if self.deadline_at is not None:
            result['DeadlineAt'] = self.deadline_at

        if self.description is not None:
            result['Description'] = self.description

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        result['Evidence'] = []
        if self.evidence is not None:
            for k1 in self.evidence:
                result['Evidence'].append(k1.to_map() if k1 else None)

        if self.identifier_list is not None:
            result['IdentifierList'] = self.identifier_list

        if self.import_status is not None:
            result['ImportStatus'] = self.import_status

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.latest_analysis_status is not None:
            result['LatestAnalysisStatus'] = self.latest_analysis_status

        if self.latest_fetch_status is not None:
            result['LatestFetchStatus'] = self.latest_fetch_status

        if self.latest_import_status is not None:
            result['LatestImportStatus'] = self.latest_import_status

        result['Pages'] = []
        if self.pages is not None:
            for k1 in self.pages:
                result['Pages'].append(k1.to_map() if k1 else None)

        if self.phase is not None:
            result['Phase'] = self.phase

        if self.platform_fallback is not None:
            result['PlatformFallback'] = self.platform_fallback

        if self.refresh_material_id is not None:
            result['RefreshMaterialId'] = self.refresh_material_id

        if self.research_json is not None:
            result['ResearchJson'] = self.research_json

        if self.research_reason is not None:
            result['ResearchReason'] = self.research_reason

        if self.research_status is not None:
            result['ResearchStatus'] = self.research_status

        if self.source_domain_type is not None:
            result['SourceDomainType'] = self.source_domain_type

        if self.source_url is not None:
            result['SourceUrl'] = self.source_url

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Analysis') is not None:
            temp_model = main_models.BrandKnowledgeProfileAnalysis()
            self.analysis = temp_model.from_map(m.get('Analysis'))

        if m.get('AnalysisStatus') is not None:
            self.analysis_status = m.get('AnalysisStatus')

        if m.get('BrandName') is not None:
            self.brand_name = m.get('BrandName')

        if m.get('CaptureScope') is not None:
            self.capture_scope = m.get('CaptureScope')

        if m.get('DeadlineAt') is not None:
            self.deadline_at = m.get('DeadlineAt')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        self.evidence = []
        if m.get('Evidence') is not None:
            for k1 in m.get('Evidence'):
                temp_model = main_models.BrandKnowledgeProfileEvidence()
                self.evidence.append(temp_model.from_map(k1))

        if m.get('IdentifierList') is not None:
            self.identifier_list = m.get('IdentifierList')

        if m.get('ImportStatus') is not None:
            self.import_status = m.get('ImportStatus')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('LatestAnalysisStatus') is not None:
            self.latest_analysis_status = m.get('LatestAnalysisStatus')

        if m.get('LatestFetchStatus') is not None:
            self.latest_fetch_status = m.get('LatestFetchStatus')

        if m.get('LatestImportStatus') is not None:
            self.latest_import_status = m.get('LatestImportStatus')

        self.pages = []
        if m.get('Pages') is not None:
            for k1 in m.get('Pages'):
                temp_model = main_models.BrandKnowledgeWebsitePage()
                self.pages.append(temp_model.from_map(k1))

        if m.get('Phase') is not None:
            self.phase = m.get('Phase')

        if m.get('PlatformFallback') is not None:
            self.platform_fallback = m.get('PlatformFallback')

        if m.get('RefreshMaterialId') is not None:
            self.refresh_material_id = m.get('RefreshMaterialId')

        if m.get('ResearchJson') is not None:
            self.research_json = m.get('ResearchJson')

        if m.get('ResearchReason') is not None:
            self.research_reason = m.get('ResearchReason')

        if m.get('ResearchStatus') is not None:
            self.research_status = m.get('ResearchStatus')

        if m.get('SourceDomainType') is not None:
            self.source_domain_type = m.get('SourceDomainType')

        if m.get('SourceUrl') is not None:
            self.source_url = m.get('SourceUrl')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

