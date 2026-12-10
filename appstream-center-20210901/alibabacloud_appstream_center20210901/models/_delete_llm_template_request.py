# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteLlmTemplateRequest(DaraModel):
    def __init__(
        self,
        llm_template_id: str = None,
        model_template_id: str = None,
    ):
        # The ID of the model to be deleted. You can call the [ListLlmTemplates](~~ListLlmTemplates~~) operation to obtain the ID. Use the `LlmTemplateId` of the specific model, and do not use the model group ID or provider template ID.
        # 
        # The model must exist and be manageable by the current account. If the model has been deleted or does not exist, `LlmTemplate.NotFound` is returned. For the procedure to handle default models, see the operation description.
        # 
        # This parameter is required.
        self.llm_template_id = llm_template_id
        # The ID of the target business group. This parameter is required when you remove an intelligent gear, and optional when you remove a Wuying directory model or intelligent routing. If specified, only model templates in the current group are matched.
        self.model_template_id = model_template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.llm_template_id is not None:
            result['LlmTemplateId'] = self.llm_template_id

        if self.model_template_id is not None:
            result['ModelTemplateId'] = self.model_template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LlmTemplateId') is not None:
            self.llm_template_id = m.get('LlmTemplateId')

        if m.get('ModelTemplateId') is not None:
            self.model_template_id = m.get('ModelTemplateId')

        return self

