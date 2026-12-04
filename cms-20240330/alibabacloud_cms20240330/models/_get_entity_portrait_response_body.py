# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetEntityPortraitResponseBody(DaraModel):
    def __init__(
        self,
        entity_id: str = None,
        entity_type: str = None,
        sections: List[main_models.GetEntityPortraitResponseBodySections] = None,
        workspace: str = None,
    ):
        # The entity identifier.
        self.entity_id = entity_id
        # The entity type.
        self.entity_type = entity_type
        # The profile sections returned by cognitive dimension. Each section includes the original architecture text, extraction progress, and summary context. The original inspection text is not included here and can be obtained by querying evidence or reasoning.
        self.sections = sections
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.sections:
            for v1 in self.sections:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entity_id is not None:
            result['entityId'] = self.entity_id

        if self.entity_type is not None:
            result['entityType'] = self.entity_type

        result['sections'] = []
        if self.sections is not None:
            for k1 in self.sections:
                result['sections'].append(k1.to_map() if k1 else None)

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entityId') is not None:
            self.entity_id = m.get('entityId')

        if m.get('entityType') is not None:
            self.entity_type = m.get('entityType')

        self.sections = []
        if m.get('sections') is not None:
            for k1 in m.get('sections'):
                temp_model = main_models.GetEntityPortraitResponseBodySections()
                self.sections.append(temp_model.from_map(k1))

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class GetEntityPortraitResponseBodySections(DaraModel):
    def __init__(
        self,
        content: str = None,
        context: str = None,
        dimension: str = None,
        extraction_status: str = None,
        fact_types: List[str] = None,
        is_stale: bool = None,
        last_memory_seen_at: str = None,
        last_refreshed_at: str = None,
        name: str = None,
        refresh_paused: bool = None,
        source_documents: List[main_models.GetEntityPortraitResponseBodySectionsSourceDocuments] = None,
        structured_output: Dict[str, Any] = None,
        tags: List[str] = None,
        unconsolidated_updates: List[str] = None,
    ):
        # The profile content, which is the same text as the context.
        self.content = content
        # The profile context after extraction and summarization. This is an empty string if the summary has not been generated.
        self.context = context
        # The dimension identifier.
        self.dimension = dimension
        # The extraction progress. Valid values:
        # - none: No original architecture text is available.
        # - pending: The original text is saved, but fact extraction is not complete.
        # - extracting: Facts are extracted, but the summary is not up to date.
        # - ready: The summary is up to date.
        # - failed: The most recent summary refresh failed.
        self.extraction_status = extraction_status
        # The fact types read for this dimension.
        self.fact_types = fact_types
        # Specifies whether the profile is stale.
        self.is_stale = is_stale
        # The memory watermark read by the profile. This is null if the profile has not been refreshed.
        self.last_memory_seen_at = last_memory_seen_at
        # The time of the last refresh. This is null if the profile has not been refreshed.
        self.last_refreshed_at = last_refreshed_at
        # The dimension name.
        self.name = name
        # Specifies whether the profile refresh is paused.
        self.refresh_paused = refresh_paused
        # The original architecture documents written for this dimension. Multiple documents can exist for the same dimension. Inspection notes are not included here.
        self.source_documents = source_documents
        # The structured output. This is null if no structured results are available.
        self.structured_output = structured_output
        # The mental model tags, such as layer:arch and dim:security.
        self.tags = tags
        # The updates that have not been consolidated into the profile.
        self.unconsolidated_updates = unconsolidated_updates

    def validate(self):
        if self.source_documents:
            for v1 in self.source_documents:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.context is not None:
            result['context'] = self.context

        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.extraction_status is not None:
            result['extractionStatus'] = self.extraction_status

        if self.fact_types is not None:
            result['factTypes'] = self.fact_types

        if self.is_stale is not None:
            result['isStale'] = self.is_stale

        if self.last_memory_seen_at is not None:
            result['lastMemorySeenAt'] = self.last_memory_seen_at

        if self.last_refreshed_at is not None:
            result['lastRefreshedAt'] = self.last_refreshed_at

        if self.name is not None:
            result['name'] = self.name

        if self.refresh_paused is not None:
            result['refreshPaused'] = self.refresh_paused

        result['sourceDocuments'] = []
        if self.source_documents is not None:
            for k1 in self.source_documents:
                result['sourceDocuments'].append(k1.to_map() if k1 else None)

        if self.structured_output is not None:
            result['structuredOutput'] = self.structured_output

        if self.tags is not None:
            result['tags'] = self.tags

        if self.unconsolidated_updates is not None:
            result['unconsolidatedUpdates'] = self.unconsolidated_updates

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('context') is not None:
            self.context = m.get('context')

        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('extractionStatus') is not None:
            self.extraction_status = m.get('extractionStatus')

        if m.get('factTypes') is not None:
            self.fact_types = m.get('factTypes')

        if m.get('isStale') is not None:
            self.is_stale = m.get('isStale')

        if m.get('lastMemorySeenAt') is not None:
            self.last_memory_seen_at = m.get('lastMemorySeenAt')

        if m.get('lastRefreshedAt') is not None:
            self.last_refreshed_at = m.get('lastRefreshedAt')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('refreshPaused') is not None:
            self.refresh_paused = m.get('refreshPaused')

        self.source_documents = []
        if m.get('sourceDocuments') is not None:
            for k1 in m.get('sourceDocuments'):
                temp_model = main_models.GetEntityPortraitResponseBodySectionsSourceDocuments()
                self.source_documents.append(temp_model.from_map(k1))

        if m.get('structuredOutput') is not None:
            self.structured_output = m.get('structuredOutput')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('unconsolidatedUpdates') is not None:
            self.unconsolidated_updates = m.get('unconsolidatedUpdates')

        return self

class GetEntityPortraitResponseBodySectionsSourceDocuments(DaraModel):
    def __init__(
        self,
        content: str = None,
        doc_slug: str = None,
        source: str = None,
        title: str = None,
    ):
        # The original architecture text at the time of writing.
        self.content = content
        # The stable name of the architecture document within the dimension.
        self.doc_slug = doc_slug
        # The source of the architecture document. This is null if no source is provided.
        self.source = source
        # The title of the architecture document. This is null if no title is provided.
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

        if self.doc_slug is not None:
            result['docSlug'] = self.doc_slug

        if self.source is not None:
            result['source'] = self.source

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('docSlug') is not None:
            self.doc_slug = m.get('docSlug')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

