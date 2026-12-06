# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeMaterial(DaraModel):
    def __init__(
        self,
        current_document_id: str = None,
        enabled: bool = None,
        import_error_message: str = None,
        import_status: str = None,
        knowledge_base_id: str = None,
        material_id: str = None,
        name: str = None,
        pending_document_id: str = None,
        source_type: str = None,
        source_url: str = None,
        status: str = None,
        version: int = None,
        website_id: str = None,
    ):
        # The document ID of the current available version.
        self.current_document_id = current_document_id
        # Specifies whether the material is enabled for retrieval.
        self.enabled = enabled
        # The error message displayed when a single page fails to be imported.
        self.import_error_message = import_error_message
        # The import status of the web material.
        self.import_status = import_status
        # The ID of the brand knowledge base.
        self.knowledge_base_id = knowledge_base_id
        # The ID of the brand material.
        self.material_id = material_id
        # The name of the material.
        self.name = name
        # The document ID of the new version being processed.
        self.pending_document_id = pending_document_id
        # The source type of the material.
        self.source_type = source_type
        # The source web address of the material.
        self.source_url = source_url
        # The business status of the material.
        self.status = status
        # The version number of the record, which is used to detect concurrent modifications.
        self.version = version
        # The ID of the Wanxiaozhi site.
        self.website_id = website_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_document_id is not None:
            result['CurrentDocumentId'] = self.current_document_id

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.import_error_message is not None:
            result['ImportErrorMessage'] = self.import_error_message

        if self.import_status is not None:
            result['ImportStatus'] = self.import_status

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.material_id is not None:
            result['MaterialId'] = self.material_id

        if self.name is not None:
            result['Name'] = self.name

        if self.pending_document_id is not None:
            result['PendingDocumentId'] = self.pending_document_id

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.source_url is not None:
            result['SourceUrl'] = self.source_url

        if self.status is not None:
            result['Status'] = self.status

        if self.version is not None:
            result['Version'] = self.version

        if self.website_id is not None:
            result['WebsiteId'] = self.website_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentDocumentId') is not None:
            self.current_document_id = m.get('CurrentDocumentId')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('ImportErrorMessage') is not None:
            self.import_error_message = m.get('ImportErrorMessage')

        if m.get('ImportStatus') is not None:
            self.import_status = m.get('ImportStatus')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('MaterialId') is not None:
            self.material_id = m.get('MaterialId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PendingDocumentId') is not None:
            self.pending_document_id = m.get('PendingDocumentId')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('SourceUrl') is not None:
            self.source_url = m.get('SourceUrl')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        return self

