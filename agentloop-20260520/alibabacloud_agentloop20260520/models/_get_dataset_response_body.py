# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class GetDatasetResponseBody(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        attribution: main_models.GetDatasetResponseBodyAttribution = None,
        create_time: str = None,
        dataset_name: str = None,
        description: str = None,
        is_favorite: bool = None,
        labels: Dict[str, List[str]] = None,
        region_id: str = None,
        request_id: str = None,
        schema: Dict[str, main_models.IndexKey] = None,
        ttl_days: int = None,
        update_time: str = None,
    ):
        # The name of the agent space.
        self.agent_space = agent_space
        # The snapshot information of the open-source license and source attribution when copied from the data marketplace.
        self.attribution = attribution
        # The time when the resource was created, in RFC 3339 format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.create_time = create_time
        # The name of the dataset.
        self.dataset_name = dataset_name
        # The description of the dataset.
        self.description = description
        # Indicates whether the dataset is added to favorites.
        self.is_favorite = is_favorite
        # The labels of the dataset.
        self.labels = labels
        # The region ID.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The table schema of the dataset.
        self.schema = schema
        # The data retention period in days.
        self.ttl_days = ttl_days
        # The time when the resource was last updated, in RFC 3339 format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.update_time = update_time

    def validate(self):
        if self.attribution:
            self.attribution.validate()
        if self.schema:
            for v1 in self.schema.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.attribution is not None:
            result['attribution'] = self.attribution.to_map()

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.dataset_name is not None:
            result['datasetName'] = self.dataset_name

        if self.description is not None:
            result['description'] = self.description

        if self.is_favorite is not None:
            result['isFavorite'] = self.is_favorite

        if self.labels is not None:
            result['labels'] = self.labels

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['schema'] = {}
        if self.schema is not None:
            for k1, v1 in self.schema.items():
                result['schema'][k1] = v1.to_map() if v1 else None

        if self.ttl_days is not None:
            result['ttlDays'] = self.ttl_days

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('attribution') is not None:
            temp_model = main_models.GetDatasetResponseBodyAttribution()
            self.attribution = temp_model.from_map(m.get('attribution'))

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('datasetName') is not None:
            self.dataset_name = m.get('datasetName')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('isFavorite') is not None:
            self.is_favorite = m.get('isFavorite')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.schema = {}
        if m.get('schema') is not None:
            for k1, v1 in m.get('schema').items():
                temp_model = main_models.IndexKey()
                self.schema[k1] = temp_model.from_map(v1)

        if m.get('ttlDays') is not None:
            self.ttl_days = m.get('ttlDays')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class GetDatasetResponseBodyAttribution(DaraModel):
    def __init__(
        self,
        author: str = None,
        catalog_id: str = None,
        license: str = None,
        license_text: str = None,
        name: str = None,
        notice: str = None,
        release_id: str = None,
        sha_256: str = None,
        source_url: str = None,
        variant_id: str = None,
    ):
        # The author or publisher of the dataset.
        self.author = author
        # The ID of the source entry in the data marketplace.
        self.catalog_id = catalog_id
        # The SPDX identifier of the open-source license.
        self.license = license
        # The full text of the open-source license.
        self.license_text = license_text
        # The name of the source dataset.
        self.name = name
        # The content of the open-source attribution notice.
        self.notice = notice
        # The version identifier of the source dataset.
        self.release_id = release_id
        # The SHA-256 checksum of the source data package.
        self.sha_256 = sha_256
        # The URL of the upstream open-source repository.
        self.source_url = source_url
        # The variant identifier of the source dataset.
        self.variant_id = variant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.author is not None:
            result['author'] = self.author

        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.license is not None:
            result['license'] = self.license

        if self.license_text is not None:
            result['licenseText'] = self.license_text

        if self.name is not None:
            result['name'] = self.name

        if self.notice is not None:
            result['notice'] = self.notice

        if self.release_id is not None:
            result['releaseId'] = self.release_id

        if self.sha_256 is not None:
            result['sha256'] = self.sha_256

        if self.source_url is not None:
            result['sourceUrl'] = self.source_url

        if self.variant_id is not None:
            result['variantId'] = self.variant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('author') is not None:
            self.author = m.get('author')

        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('license') is not None:
            self.license = m.get('license')

        if m.get('licenseText') is not None:
            self.license_text = m.get('licenseText')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('notice') is not None:
            self.notice = m.get('notice')

        if m.get('releaseId') is not None:
            self.release_id = m.get('releaseId')

        if m.get('sha256') is not None:
            self.sha_256 = m.get('sha256')

        if m.get('sourceUrl') is not None:
            self.source_url = m.get('sourceUrl')

        if m.get('variantId') is not None:
            self.variant_id = m.get('variantId')

        return self

