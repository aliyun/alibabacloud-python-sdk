# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DownloadControlHintText(DaraModel):
    def __init__(
        self,
        alert_content: str = None,
        alert_title: str = None,
    ):
        self.alert_content = alert_content
        self.alert_title = alert_title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_content is not None:
            result['AlertContent'] = self.alert_content

        if self.alert_title is not None:
            result['AlertTitle'] = self.alert_title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertContent') is not None:
            self.alert_content = m.get('AlertContent')

        if m.get('AlertTitle') is not None:
            self.alert_title = m.get('AlertTitle')

        return self

