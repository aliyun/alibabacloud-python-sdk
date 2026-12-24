# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class CreateLocationDateClusteringTaskRequest(DaraModel):
    def __init__(
        self,
        dataset_name: str = None,
        date_options: main_models.CreateLocationDateClusteringTaskRequestDateOptions = None,
        location_options: main_models.CreateLocationDateClusteringTaskRequestLocationOptions = None,
        notification: main_models.Notification = None,
        project_name: str = None,
        tags: Dict[str, Any] = None,
        user_data: str = None,
    ):
        # The name of the dataset. For more information about how to obtain the dataset name, see [Create a dataset](https://help.aliyun.com/document_detail/478160.html).
        # 
        # This parameter is required.
        self.dataset_name = dataset_name
        # The date clustering settings.
        # >Notice: Adjusting these settings also affects existing spatiotemporal clusters in your dataset.
        # 
        # This parameter is required.
        self.date_options = date_options
        # The location clustering settings.
        # >Notice: Adjusting these settings also affects existing spatiotemporal clusters in your dataset.
        # 
        # This parameter is required.
        self.location_options = location_options
        # The message notification configuration. For more information, see Notification. For more information about the format of asynchronous notification messages, see [Asynchronous notification message format](https://help.aliyun.com/document_detail/2743997.html).
        self.notification = notification
        # The name of the project. For more information about how to obtain the project name, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # 
        # This parameter is required.
        self.project_name = project_name
        # The custom tags used to search for and filter asynchronous tasks.
        self.tags = tags
        # The custom user information. This information is returned in asynchronous message notifications to help you associate and process message notifications in your system. The maximum length is 2,048 bytes.
        self.user_data = user_data

    def validate(self):
        if self.date_options:
            self.date_options.validate()
        if self.location_options:
            self.location_options.validate()
        if self.notification:
            self.notification.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset_name is not None:
            result['DatasetName'] = self.dataset_name

        if self.date_options is not None:
            result['DateOptions'] = self.date_options.to_map()

        if self.location_options is not None:
            result['LocationOptions'] = self.location_options.to_map()

        if self.notification is not None:
            result['Notification'] = self.notification.to_map()

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatasetName') is not None:
            self.dataset_name = m.get('DatasetName')

        if m.get('DateOptions') is not None:
            temp_model = main_models.CreateLocationDateClusteringTaskRequestDateOptions()
            self.date_options = temp_model.from_map(m.get('DateOptions'))

        if m.get('LocationOptions') is not None:
            temp_model = main_models.CreateLocationDateClusteringTaskRequestLocationOptions()
            self.location_options = temp_model.from_map(m.get('LocationOptions'))

        if m.get('Notification') is not None:
            temp_model = main_models.Notification()
            self.notification = temp_model.from_map(m.get('Notification'))

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class CreateLocationDateClusteringTaskRequestLocationOptions(DaraModel):
    def __init__(
        self,
        location_date_cluster_levels: List[str] = None,
    ):
        # The list of administrative levels for clustering. Multiple values are supported.
        # 
        # For example, a user uploads photos taken in Hangzhou from March 3 to March 5 and photos taken in Jiaxing from March 6 to March 8. If this parameter is set to `["city", "province"]`, the generated spatiotemporal clusters include:
        # 
        # - March 3 to March 5, Hangzhou
        # - March 6 to March 8, Jiaxing
        # - March 3 to March 8, Zhejiang
        # 
        # This parameter is required.
        self.location_date_cluster_levels = location_date_cluster_levels

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.location_date_cluster_levels is not None:
            result['LocationDateClusterLevels'] = self.location_date_cluster_levels

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LocationDateClusterLevels') is not None:
            self.location_date_cluster_levels = m.get('LocationDateClusterLevels')

        return self

class CreateLocationDateClusteringTaskRequestDateOptions(DaraModel):
    def __init__(
        self,
        gap_days: int = None,
        max_days: int = None,
        min_days: int = None,
    ):
        # The maximum allowed interval in days within a single spatiotemporal cluster. Valid values: 0 to 99999.
        # 
        # For example, a user has photos taken on March 4 to 5 and March 7, but no photos on March 6. If you assume that March 4 to 7 should belong to the same trip, set this field to 1. This allows a 1-day gap such as March 6 to be classified into the same spatiotemporal cluster.
        # 
        # Recommended values: 0 to 3.
        # 
        # This parameter is required.
        self.gap_days = gap_days
        # The maximum number of days contained in a single spatiotemporal cluster. Valid values: 1 to 99999. Clusters with more days than this value are not detected or stored.
        # 
        # For example, if a user takes photos in a place for more than 15 consecutive days, the place is likely a residence rather than a travel destination. If you do not want this period and location to be included in the spatiotemporal clusters, set this parameter to 15.
        # 
        # This parameter is required.
        self.max_days = max_days
        # The minimum number of days contained in a single spatiotemporal cluster. Valid values: 1 to 99999. Clusters with fewer days than this value are not detected or stored.
        # 
        # For example, if you do not want the generated clusters to include one-day trips, set this parameter to 2.
        # 
        # This parameter is required.
        self.min_days = min_days

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gap_days is not None:
            result['GapDays'] = self.gap_days

        if self.max_days is not None:
            result['MaxDays'] = self.max_days

        if self.min_days is not None:
            result['MinDays'] = self.min_days

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GapDays') is not None:
            self.gap_days = m.get('GapDays')

        if m.get('MaxDays') is not None:
            self.max_days = m.get('MaxDays')

        if m.get('MinDays') is not None:
            self.min_days = m.get('MinDays')

        return self

