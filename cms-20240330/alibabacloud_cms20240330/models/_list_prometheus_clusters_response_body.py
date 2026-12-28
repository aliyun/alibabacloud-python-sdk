# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListPrometheusClustersResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        prometheus_clusters: List[main_models.ListPrometheusClustersResponseBodyPrometheusClusters] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The maximum number of records to return.
        self.max_results = max_results
        # The token for the next query.
        self.next_token = next_token
        # The list of Prometheus clusters.
        self.prometheus_clusters = prometheus_clusters
        # Id of the request
        self.request_id = request_id
        # The total number of instances.
        self.total_count = total_count

    def validate(self):
        if self.prometheus_clusters:
            for v1 in self.prometheus_clusters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        result['prometheusClusters'] = []
        if self.prometheus_clusters is not None:
            for k1 in self.prometheus_clusters:
                result['prometheusClusters'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        self.prometheus_clusters = []
        if m.get('prometheusClusters') is not None:
            for k1 in m.get('prometheusClusters'):
                temp_model = main_models.ListPrometheusClustersResponseBodyPrometheusClusters()
                self.prometheus_clusters.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListPrometheusClustersResponseBodyPrometheusClusters(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        etl_version: str = None,
        payment_type: str = None,
        prometheus_cluster_name: str = None,
        region_id: str = None,
        replicas: int = None,
        user_id: str = None,
    ):
        # The time when the instance was created. The time is in UTC+0 and formatted as yyyy-MM-ddTHH:mmZ.
        self.create_time = create_time
        # The ETL hash algorithm.
        self.etl_version = etl_version
        # The billing method. Valid values:
        # - POSTPAY: Pay-as-you-go based on the number of metrics.
        # - POSTPAY_GB: Pay-as-you-go based on the amount of written data.
        self.payment_type = payment_type
        # The name of the Prometheus cluster.
        self.prometheus_cluster_name = prometheus_cluster_name
        # The region ID.
        self.region_id = region_id
        # The number of replicas.
        self.replicas = replicas
        # The user ID.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.etl_version is not None:
            result['etlVersion'] = self.etl_version

        if self.payment_type is not None:
            result['paymentType'] = self.payment_type

        if self.prometheus_cluster_name is not None:
            result['prometheusClusterName'] = self.prometheus_cluster_name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.replicas is not None:
            result['replicas'] = self.replicas

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('etlVersion') is not None:
            self.etl_version = m.get('etlVersion')

        if m.get('paymentType') is not None:
            self.payment_type = m.get('paymentType')

        if m.get('prometheusClusterName') is not None:
            self.prometheus_cluster_name = m.get('prometheusClusterName')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('replicas') is not None:
            self.replicas = m.get('replicas')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

