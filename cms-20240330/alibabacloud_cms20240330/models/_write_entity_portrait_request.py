# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WriteEntityPortraitRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        dimension: str = None,
        doc_slug: str = None,
        kind: str = None,
        occurred_at: str = None,
        source: str = None,
        sync_ingest: bool = None,
        title: str = None,
    ):
        # The inspection raw text or architecture description.
        # 
        # This parameter is required.
        self.content = content
        # The cognitive dimension identifier. Valid values: user_input, infrastructure, compute, workload, delivery, dependency, security, resilience, and observability.
        # 
        # This parameter is required.
        self.dimension = dimension
        # The stable name of the architecture document within the dimension. This parameter is required for arch and returns a 422 error if missing. This parameter is ignored when inspection is passed.
        self.doc_slug = doc_slug
        # The material type. inspection indicates inspection raw text, and arch indicates architecture documents.
        # 
        # This parameter is required.
        self.kind = kind
        # The inspection occurrence time in UTC. This parameter is used only for inspection. If not specified, the current server time is used. This parameter is ignored when arch is passed.
        self.occurred_at = occurred_at
        # The source of the architecture document, such as gitops, wiki, or manual. This parameter is used only for arch. Default value: manual. This parameter is ignored when inspection is passed.
        self.source = source
        # Retained for compatibility. Architecture fact extraction is always completed before this call returns, and summary refresh starts immediately. This field no longer delays these two steps. Default value: false. When a 200 status code is returned, the summary is usually not yet fully written.
        self.sync_ingest = sync_ingest
        # The title of the architecture document. This parameter is used only for arch and is ignored when inspection is passed.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.doc_slug is not None:
            result['docSlug'] = self.doc_slug

        if self.kind is not None:
            result['kind'] = self.kind

        if self.occurred_at is not None:
            result['occurredAt'] = self.occurred_at

        if self.source is not None:
            result['source'] = self.source

        if self.sync_ingest is not None:
            result['syncIngest'] = self.sync_ingest

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('docSlug') is not None:
            self.doc_slug = m.get('docSlug')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('occurredAt') is not None:
            self.occurred_at = m.get('occurredAt')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('syncIngest') is not None:
            self.sync_ingest = m.get('syncIngest')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

