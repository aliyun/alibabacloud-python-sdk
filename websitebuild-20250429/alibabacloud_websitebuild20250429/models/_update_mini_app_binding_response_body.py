# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class UpdateMiniAppBindingResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.UpdateMiniAppBindingResponseBodyData = None,
        request_id: str = None,
    ):
        # The request result.
        self.data = data
        # Id of the request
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.UpdateMiniAppBindingResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class UpdateMiniAppBindingResponseBodyData(DaraModel):
    def __init__(
        self,
        privacy_draft_id: str = None,
        privacy_revision: str = None,
        readback_status: str = None,
        revision: int = None,
        status: str = None,
        success: bool = None,
    ):
        # The ID of the privacy statement draft associated with the current candidate.
        self.privacy_draft_id = privacy_draft_id
        # The version check value of the current privacy statement, which is used to check whether the corresponding privacy statement has changed upon confirmation.
        self.privacy_revision = privacy_revision
        # The readback status of the WeChat privacy statement. A value of READY indicates that the readback is ready.
        self.readback_status = readback_status
        # The incrementing revision number of the privacy statement draft.
        self.revision = revision
        # The processing status of the privacy statement draft. A value of CONFIRMED indicates that the draft is confirmed.
        self.status = status
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.privacy_draft_id is not None:
            result['PrivacyDraftId'] = self.privacy_draft_id

        if self.privacy_revision is not None:
            result['PrivacyRevision'] = self.privacy_revision

        if self.readback_status is not None:
            result['ReadbackStatus'] = self.readback_status

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrivacyDraftId') is not None:
            self.privacy_draft_id = m.get('PrivacyDraftId')

        if m.get('PrivacyRevision') is not None:
            self.privacy_revision = m.get('PrivacyRevision')

        if m.get('ReadbackStatus') is not None:
            self.readback_status = m.get('ReadbackStatus')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

