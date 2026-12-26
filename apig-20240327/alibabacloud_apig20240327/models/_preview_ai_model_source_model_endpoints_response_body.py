# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class PreviewAiModelSourceModelEndpointsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.PreviewAiModelSourceModelEndpointsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The result code for the request.
        self.code = code
        # The preview results. Previewing does not modify model cards or publish APIs.
        self.data = data
        # The description of the request processing result.
        self.message = message
        # The unique identifier of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.PreviewAiModelSourceModelEndpointsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class PreviewAiModelSourceModelEndpointsResponseBodyData(DaraModel):
    def __init__(
        self,
        draft: bool = None,
        items: List[main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItems] = None,
    ):
        # Indicates whether this is a draft preview. Draft results are for display only. Re-preview after binding the model source.
        self.draft = draft
        # The model endpoint preview results returned in the order of the request.
        self.items = items

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.draft is not None:
            result['draft'] = self.draft

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('draft') is not None:
            self.draft = m.get('draft')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        return self

class PreviewAiModelSourceModelEndpointsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        added: List[main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsAdded] = None,
        available_paths: List[main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsAvailablePaths] = None,
        endpoint_basis: str = None,
        endpoint_schema_version: int = None,
        messages_mode: str = None,
        messages_mode_changed: bool = None,
        messages_reason: str = None,
        model_card_id: str = None,
        model_name: str = None,
        references: List[main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsReferences] = None,
        removed: List[main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsRemoved] = None,
        version: int = None,
    ):
        # The candidate endpoints added compared to the current model card.
        self.added = added
        # The candidate endpoints available for the current model and connection. Only converted endpoints include convertTo.
        self.available_paths = available_paths
        # The basis for capability confirmation after binding the model source. Pass expectedEndpointBasis as is when saving the new declaration. Re-preview if it expires.
        self.endpoint_basis = endpoint_basis
        # The endpoint declaration version generated during preview. Version 2 distinguishes between native and converted calls.
        self.endpoint_schema_version = endpoint_schema_version
        # The invocation mode for Messages. native indicates native mode, and convert indicates conversion mode. Omitted when unavailable.
        self.messages_mode = messages_mode
        # Indicates whether a declaration version upgrade or invocation mode change occurred when both the old and new declarations include Messages.
        self.messages_mode_changed = messages_mode_changed
        # The reason why Messages is unavailable or connection information is pending confirmation.
        self.messages_reason = messages_reason
        # The ID of the existing model card. Omitted when previewing by model name.
        self.model_card_id = model_card_id
        # The name of the model.
        self.model_name = model_name
        # The API routes that reference this model card and their statuses, used to confirm the impact of changes.
        self.references = references
        # The endpoints declared in the current model card that are no longer available.
        self.removed = removed
        # The version number of the existing model card during preview. Used for concurrency validation during updates.
        self.version = version

    def validate(self):
        if self.added:
            for v1 in self.added:
                 if v1:
                    v1.validate()
        if self.available_paths:
            for v1 in self.available_paths:
                 if v1:
                    v1.validate()
        if self.references:
            for v1 in self.references:
                 if v1:
                    v1.validate()
        if self.removed:
            for v1 in self.removed:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['added'] = []
        if self.added is not None:
            for k1 in self.added:
                result['added'].append(k1.to_map() if k1 else None)

        result['availablePaths'] = []
        if self.available_paths is not None:
            for k1 in self.available_paths:
                result['availablePaths'].append(k1.to_map() if k1 else None)

        if self.endpoint_basis is not None:
            result['endpointBasis'] = self.endpoint_basis

        if self.endpoint_schema_version is not None:
            result['endpointSchemaVersion'] = self.endpoint_schema_version

        if self.messages_mode is not None:
            result['messagesMode'] = self.messages_mode

        if self.messages_mode_changed is not None:
            result['messagesModeChanged'] = self.messages_mode_changed

        if self.messages_reason is not None:
            result['messagesReason'] = self.messages_reason

        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.model_name is not None:
            result['modelName'] = self.model_name

        result['references'] = []
        if self.references is not None:
            for k1 in self.references:
                result['references'].append(k1.to_map() if k1 else None)

        result['removed'] = []
        if self.removed is not None:
            for k1 in self.removed:
                result['removed'].append(k1.to_map() if k1 else None)

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.added = []
        if m.get('added') is not None:
            for k1 in m.get('added'):
                temp_model = main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsAdded()
                self.added.append(temp_model.from_map(k1))

        self.available_paths = []
        if m.get('availablePaths') is not None:
            for k1 in m.get('availablePaths'):
                temp_model = main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsAvailablePaths()
                self.available_paths.append(temp_model.from_map(k1))

        if m.get('endpointBasis') is not None:
            self.endpoint_basis = m.get('endpointBasis')

        if m.get('endpointSchemaVersion') is not None:
            self.endpoint_schema_version = m.get('endpointSchemaVersion')

        if m.get('messagesMode') is not None:
            self.messages_mode = m.get('messagesMode')

        if m.get('messagesModeChanged') is not None:
            self.messages_mode_changed = m.get('messagesModeChanged')

        if m.get('messagesReason') is not None:
            self.messages_reason = m.get('messagesReason')

        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        self.references = []
        if m.get('references') is not None:
            for k1 in m.get('references'):
                temp_model = main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsReferences()
                self.references.append(temp_model.from_map(k1))

        self.removed = []
        if m.get('removed') is not None:
            for k1 in m.get('removed'):
                temp_model = main_models.PreviewAiModelSourceModelEndpointsResponseBodyDataItemsRemoved()
                self.removed.append(temp_model.from_map(k1))

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class PreviewAiModelSourceModelEndpointsResponseBodyDataItemsRemoved(DaraModel):
    def __init__(
        self,
        convert_to: str = None,
        path: str = None,
        type: str = None,
    ):
        # The conversion target path. Populated with /v1/chat/completions only during new Messages conversion.
        self.convert_to = convert_to
        # The request path declared in the model card that is no longer available.
        self.path = path
        # The client protocol type originally used by the endpoint that is no longer available.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.convert_to is not None:
            result['convertTo'] = self.convert_to

        if self.path is not None:
            result['path'] = self.path

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('convertTo') is not None:
            self.convert_to = m.get('convertTo')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class PreviewAiModelSourceModelEndpointsResponseBodyDataItemsReferences(DaraModel):
    def __init__(
        self,
        api_id: str = None,
        logical_model_id: str = None,
        model_card_id: str = None,
        object_id: str = None,
        object_type: str = None,
        role: str = None,
        route_id: str = None,
        service_id: str = None,
        state: str = None,
    ):
        # The ID of the API that references this model card.
        self.api_id = api_id
        # The ID of the logical model that references this model card.
        self.logical_model_id = logical_model_id
        # The ID of the referenced model card from the model source.
        self.model_card_id = model_card_id
        # The ID of the referenced object. When objectType is LogicalModel, the value is the logical model ID.
        self.object_id = object_id
        # The object type used to locate new LogicalModel references. Omitted for legacy API references.
        self.object_type = object_type
        # The role of the model card in the reference. SelectedModel indicates a directly selected model, Target indicates the target of a logical model, Fallback indicates a fallback model, and Service indicates a service reference.
        self.role = role
        # The ID of the publish route entry for the published routing that references this model card.
        self.route_id = route_id
        # The ID of the corresponding service when the model is referenced through a service.
        self.service_id = service_id
        # The configuration state of the reference. Draft indicates a draft state, and Published indicates a published state.
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_id is not None:
            result['apiId'] = self.api_id

        if self.logical_model_id is not None:
            result['logicalModelId'] = self.logical_model_id

        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.object_id is not None:
            result['objectId'] = self.object_id

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.role is not None:
            result['role'] = self.role

        if self.route_id is not None:
            result['routeId'] = self.route_id

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('apiId') is not None:
            self.api_id = m.get('apiId')

        if m.get('logicalModelId') is not None:
            self.logical_model_id = m.get('logicalModelId')

        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('objectId') is not None:
            self.object_id = m.get('objectId')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('routeId') is not None:
            self.route_id = m.get('routeId')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

class PreviewAiModelSourceModelEndpointsResponseBodyDataItemsAvailablePaths(DaraModel):
    def __init__(
        self,
        convert_to: str = None,
        path: str = None,
        type: str = None,
    ):
        # The conversion target path. Populated with /v1/chat/completions only during new Messages conversion.
        self.convert_to = convert_to
        # The request path supported by the current model and connection.
        self.path = path
        # The protocol type used by the client when calling this endpoint.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.convert_to is not None:
            result['convertTo'] = self.convert_to

        if self.path is not None:
            result['path'] = self.path

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('convertTo') is not None:
            self.convert_to = m.get('convertTo')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class PreviewAiModelSourceModelEndpointsResponseBodyDataItemsAdded(DaraModel):
    def __init__(
        self,
        convert_to: str = None,
        path: str = None,
        type: str = None,
    ):
        # The conversion target path. Populated with /v1/chat/completions only during new Messages conversion.
        self.convert_to = convert_to
        # The request path added relative to the current declaration of the model card.
        self.path = path
        # The client-facing protocol type of the added endpoint.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.convert_to is not None:
            result['convertTo'] = self.convert_to

        if self.path is not None:
            result['path'] = self.path

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('convertTo') is not None:
            self.convert_to = m.get('convertTo')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

