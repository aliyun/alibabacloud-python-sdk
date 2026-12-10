# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddProviderTemplateToModelTemplateRequest(DaraModel):
    def __init__(
        self,
        model_template_id: str = None,
        provider_template_id: str = None,
    ):
        # The ID of the target model group. If the configuration has already been added, repeated calls return a success response.
        # 
        # This parameter is required.
        self.model_template_id = model_template_id
        # The ID of the third-party provider configuration selected by the current tenant, which is obtained from ListModelProviderTemplates.
        # 
        # This parameter is required.
        self.provider_template_id = provider_template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_template_id is not None:
            result['ModelTemplateId'] = self.model_template_id

        if self.provider_template_id is not None:
            result['ProviderTemplateId'] = self.provider_template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModelTemplateId') is not None:
            self.model_template_id = m.get('ModelTemplateId')

        if m.get('ProviderTemplateId') is not None:
            self.provider_template_id = m.get('ProviderTemplateId')

        return self

