# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetEntityPortraitStatusResponseBody(DaraModel):
    def __init__(
        self,
        dimensions: List[main_models.GetEntityPortraitStatusResponseBodyDimensions] = None,
        failed_operations: int = None,
        has_refresh_alert: bool = None,
        initialized: bool = None,
        paused_mental_models: int = None,
        pending_consolidation: int = None,
        pending_operations: int = None,
        total_documents: int = None,
        total_nodes: int = None,
        workspace: str = None,
    ):
        # The refresh status of each cognitive dimension.
        self.dimensions = dimensions
        # The number of failed operations.
        self.failed_operations = failed_operations
        # Specifies whether a refresh failure alert exists.
        self.has_refresh_alert = has_refresh_alert
        # Specifies whether the portrait template is ready.
        self.initialized = initialized
        # The number of portraits with paused refresh.
        self.paused_mental_models = paused_mental_models
        # The number of updates pending consolidation.
        self.pending_consolidation = pending_consolidation
        # The number of pending operations.
        self.pending_operations = pending_operations
        # The number of documents.
        self.total_documents = total_documents
        # The number of fact nodes.
        self.total_nodes = total_nodes
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.dimensions:
            for v1 in self.dimensions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['dimensions'] = []
        if self.dimensions is not None:
            for k1 in self.dimensions:
                result['dimensions'].append(k1.to_map() if k1 else None)

        if self.failed_operations is not None:
            result['failedOperations'] = self.failed_operations

        if self.has_refresh_alert is not None:
            result['hasRefreshAlert'] = self.has_refresh_alert

        if self.initialized is not None:
            result['initialized'] = self.initialized

        if self.paused_mental_models is not None:
            result['pausedMentalModels'] = self.paused_mental_models

        if self.pending_consolidation is not None:
            result['pendingConsolidation'] = self.pending_consolidation

        if self.pending_operations is not None:
            result['pendingOperations'] = self.pending_operations

        if self.total_documents is not None:
            result['totalDocuments'] = self.total_documents

        if self.total_nodes is not None:
            result['totalNodes'] = self.total_nodes

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dimensions = []
        if m.get('dimensions') is not None:
            for k1 in m.get('dimensions'):
                temp_model = main_models.GetEntityPortraitStatusResponseBodyDimensions()
                self.dimensions.append(temp_model.from_map(k1))

        if m.get('failedOperations') is not None:
            self.failed_operations = m.get('failedOperations')

        if m.get('hasRefreshAlert') is not None:
            self.has_refresh_alert = m.get('hasRefreshAlert')

        if m.get('initialized') is not None:
            self.initialized = m.get('initialized')

        if m.get('pausedMentalModels') is not None:
            self.paused_mental_models = m.get('pausedMentalModels')

        if m.get('pendingConsolidation') is not None:
            self.pending_consolidation = m.get('pendingConsolidation')

        if m.get('pendingOperations') is not None:
            self.pending_operations = m.get('pendingOperations')

        if m.get('totalDocuments') is not None:
            self.total_documents = m.get('totalDocuments')

        if m.get('totalNodes') is not None:
            self.total_nodes = m.get('totalNodes')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class GetEntityPortraitStatusResponseBodyDimensions(DaraModel):
    def __init__(
        self,
        dimension: str = None,
        is_stale: bool = None,
        last_refresh_failed_at: str = None,
        last_refreshed_at: str = None,
    ):
        # The dimension identifier.
        self.dimension = dimension
        # Specifies whether the portrait is stale.
        self.is_stale = is_stale
        # The time of the last refresh failure. The value is null if there are no failure records.
        self.last_refresh_failed_at = last_refresh_failed_at
        # The time of the last refresh. The value is null if the portrait has not been refreshed.
        self.last_refreshed_at = last_refreshed_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.is_stale is not None:
            result['isStale'] = self.is_stale

        if self.last_refresh_failed_at is not None:
            result['lastRefreshFailedAt'] = self.last_refresh_failed_at

        if self.last_refreshed_at is not None:
            result['lastRefreshedAt'] = self.last_refreshed_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('isStale') is not None:
            self.is_stale = m.get('isStale')

        if m.get('lastRefreshFailedAt') is not None:
            self.last_refresh_failed_at = m.get('lastRefreshFailedAt')

        if m.get('lastRefreshedAt') is not None:
            self.last_refreshed_at = m.get('lastRefreshedAt')

        return self

