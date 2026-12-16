# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class CreateDesignLoginTicketForPartnerResponseBody(DaraModel):
    def __init__(
        self,
        module: main_models.CreateDesignLoginTicketForPartnerResponseBodyModule = None,
        request_id: str = None,
    ):
        # The short-term password-free login information for the designer returned when the link is successfully issued.
        self.module = module
        # The unique identifier of the current OpenAPI request. This ID is used for log troubleshooting and joint debugging.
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
            temp_model = main_models.CreateDesignLoginTicketForPartnerResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CreateDesignLoginTicketForPartnerResponseBodyModule(DaraModel):
    def __init__(
        self,
        login_url: str = None,
    ):
        # The complete HTTPS password-free login URL of the designer workbench, which includes a short-term ticket. This URL is used for direct browser redirection. Do not record the original URL in logs.
        self.login_url = login_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.login_url is not None:
            result['LoginUrl'] = self.login_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LoginUrl') is not None:
            self.login_url = m.get('LoginUrl')

        return self

