# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CacheTranslateRequest(DaraModel):
    def __init__(
        self,
        model: str = None,
        operation: str = None,
        src_text: str = None,
        tgt_lang: str = None,
        tgt_text: str = None,
        workspace_id: str = None,
    ):
        self.model = model
        self.operation = operation
        self.src_text = src_text
        self.tgt_lang = tgt_lang
        self.tgt_text = tgt_text
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model is not None:
            result['model'] = self.model

        if self.operation is not None:
            result['operation'] = self.operation

        if self.src_text is not None:
            result['srcText'] = self.src_text

        if self.tgt_lang is not None:
            result['tgtLang'] = self.tgt_lang

        if self.tgt_text is not None:
            result['tgtText'] = self.tgt_text

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('model') is not None:
            self.model = m.get('model')

        if m.get('operation') is not None:
            self.operation = m.get('operation')

        if m.get('srcText') is not None:
            self.src_text = m.get('srcText')

        if m.get('tgtLang') is not None:
            self.tgt_lang = m.get('tgtLang')

        if m.get('tgtText') is not None:
            self.tgt_text = m.get('tgtText')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

