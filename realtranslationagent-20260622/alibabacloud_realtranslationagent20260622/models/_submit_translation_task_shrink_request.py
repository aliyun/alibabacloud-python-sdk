# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitTranslationTaskShrinkRequest(DaraModel):
    def __init__(
        self,
        apikey: str = None,
        base_task_id: str = None,
        config_shrink: str = None,
        custom_terms_shrink: str = None,
        task_id: str = None,
        use_new_commercial_flow: bool = None,
    ):
        # The API key that represents the identity of member accounts. You can obtain the API key from the Machine Translation console.
        self.apikey = apikey
        # The ID of a previously submitted translation task. Pass this parameter when you resubmit a translation task.
        # - You must specify either this parameter or TaskId.
        self.base_task_id = base_task_id
        # The translation configuration.
        # 
        # This parameter is required.
        self.config_shrink = config_shrink
        # The custom terms.
        # >Notice: Custom terms are for reference only. The actual translation results may vary. The final output shall prevail.</notice>
        self.custom_terms_shrink = custom_terms_shrink
        # The translation task ID.
        # - The task ID obtained from the UploadTranslationFile operation.
        # - You must specify either this parameter or BaseTaskId.
        self.task_id = task_id
        # Specifies whether to use the new commercial billing. If you set this parameter to true, members without bound seats are allowed to submit translations, and billing occurs when the download link for the translated text is obtained for the first time. If you set this parameter to false or do not pass this parameter, the legacy billing method is used.
        self.use_new_commercial_flow = use_new_commercial_flow

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apikey is not None:
            result['APIKey'] = self.apikey

        if self.base_task_id is not None:
            result['BaseTaskId'] = self.base_task_id

        if self.config_shrink is not None:
            result['Config'] = self.config_shrink

        if self.custom_terms_shrink is not None:
            result['CustomTerms'] = self.custom_terms_shrink

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.use_new_commercial_flow is not None:
            result['UseNewCommercialFlow'] = self.use_new_commercial_flow

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('APIKey') is not None:
            self.apikey = m.get('APIKey')

        if m.get('BaseTaskId') is not None:
            self.base_task_id = m.get('BaseTaskId')

        if m.get('Config') is not None:
            self.config_shrink = m.get('Config')

        if m.get('CustomTerms') is not None:
            self.custom_terms_shrink = m.get('CustomTerms')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UseNewCommercialFlow') is not None:
            self.use_new_commercial_flow = m.get('UseNewCommercialFlow')

        return self

