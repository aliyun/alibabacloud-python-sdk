# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListIntegrationPolicyResourcesResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        resources: List[main_models.ListIntegrationPolicyResourcesResponseBodyResources] = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The resource information.
        self.resources = resources

    def validate(self):
        if self.resources:
            for v1 in self.resources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['resources'] = []
        if self.resources is not None:
            for k1 in self.resources:
                result['resources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.resources = []
        if m.get('resources') is not None:
            for k1 in m.get('resources'):
                temp_model = main_models.ListIntegrationPolicyResourcesResponseBodyResources()
                self.resources.append(temp_model.from_map(k1))

        return self

class ListIntegrationPolicyResourcesResponseBodyResources(DaraModel):
    def __init__(
        self,
        api_version: str = None,
        kind: str = None,
        metadata: main_models.ListIntegrationPolicyResourcesResponseBodyResourcesMetadata = None,
        spec: Any = None,
        status: Any = None,
    ):
        # The API version.
        self.api_version = api_version
        # The name of the current resource. This field is read-only.
        self.kind = kind
        # The resource metadata.
        self.metadata = metadata
        # The resource specification.
        self.spec = spec
        # The resource status.
        self.status = status

    def validate(self):
        if self.metadata:
            self.metadata.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_version is not None:
            result['apiVersion'] = self.api_version

        if self.kind is not None:
            result['kind'] = self.kind

        if self.metadata is not None:
            result['metadata'] = self.metadata.to_map()

        if self.spec is not None:
            result['spec'] = self.spec

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiVersion') is not None:
            self.api_version = m.get('apiVersion')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('metadata') is not None:
            temp_model = main_models.ListIntegrationPolicyResourcesResponseBodyResourcesMetadata()
            self.metadata = temp_model.from_map(m.get('metadata'))

        if m.get('spec') is not None:
            self.spec = m.get('spec')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class ListIntegrationPolicyResourcesResponseBodyResourcesMetadata(DaraModel):
    def __init__(
        self,
        annotations: Dict[str, str] = None,
        labels: Dict[str, str] = None,
        name: str = None,
        namespace: str = None,
    ):
        # The annotations.
        self.annotations = annotations
        # The labels of the resource.
        self.labels = labels
        # The name of the resource.
        self.name = name
        # The namespace of the resource.
        self.namespace = namespace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.annotations is not None:
            result['annotations'] = self.annotations

        if self.labels is not None:
            result['labels'] = self.labels

        if self.name is not None:
            result['name'] = self.name

        if self.namespace is not None:
            result['namespace'] = self.namespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        return self

