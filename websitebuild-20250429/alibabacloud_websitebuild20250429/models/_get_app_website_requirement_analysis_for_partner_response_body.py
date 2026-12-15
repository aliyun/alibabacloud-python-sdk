# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class GetAppWebsiteRequirementAnalysisForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        module: main_models.GetAppWebsiteRequirementAnalysisForPartnerResponseBodyModule = None,
        request_id: str = None,
    ):
        # The website requirement analysis result, which includes the analysis status. When the analysis is complete, the requirement analysis content and input revision identifier are returned.
        self.module = module
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Module') is not None:
            temp_model = main_models.GetAppWebsiteRequirementAnalysisForPartnerResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAppWebsiteRequirementAnalysisForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        analysis_detail: str = None,
        analysis_status: str = None,
        input_revision: str = None,
    ):
        # The Markdown content of the website requirement analysis for the original customer website building conversation. This field is returned only when the status is READY.
        self.analysis_detail = analysis_detail
        # The analysis status. Valid values:
        # - READY: The analysis is completed.
        # - EMPTY: No customer history is available.
        # - PENDING: The analysis is in progress. You can query the same instance later.
        # - FAILED: The analysis failed.
        self.analysis_status = analysis_status
        # The customer input revision identifier. This field is returned only when the status is READY.
        self.input_revision = input_revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_detail is not None:
            result['AnalysisDetail'] = self.analysis_detail

        if self.analysis_status is not None:
            result['AnalysisStatus'] = self.analysis_status

        if self.input_revision is not None:
            result['InputRevision'] = self.input_revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalysisDetail') is not None:
            self.analysis_detail = m.get('AnalysisDetail')

        if m.get('AnalysisStatus') is not None:
            self.analysis_status = m.get('AnalysisStatus')

        if m.get('InputRevision') is not None:
            self.input_revision = m.get('InputRevision')

        return self

