# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListObjectScanEventRequest(DaraModel):
    def __init__(
        self,
        ai_detect: bool = None,
        batch_type: str = None,
        bucket_name: str = None,
        current_page: int = None,
        deep_analyze_status: str = None,
        event_id: int = None,
        event_name: str = None,
        lang: str = None,
        md_5: str = None,
        oss_key: str = None,
        page_size: int = None,
        parent_event_id: int = None,
        resource_directory_account_id: int = None,
        risk_level: str = None,
        source: str = None,
        status: int = None,
        time_end: int = None,
        time_start: int = None,
    ):
        # Specifies whether AI detection is used. Valid values:
        # - true: yes
        # - false: no
        self.ai_detect = ai_detect
        # The type of batch operation. Valid values:
        # 
        # - **sha256**: same file content
        # 
        # - **eventName**: same alerting type
        self.batch_type = batch_type
        # The name of the bucket.
        self.bucket_name = bucket_name
        # The page number of the current page in a paging query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The deep analysis status of the file, subject to the Chinese report. Valid values: NONE (no accepted analysis), ANALYZING (analysis in progress), ANALYSIS_FAILED (analysis failed), EXPORTING (report generation in progress), EXPORT_FAILED (report generation failed), and READY (the report is ready). If this parameter is not specified, no filter is applied. To filter for reports analyzed by the agent, set this parameter to READY.
        self.deep_analyze_status = deep_analyze_status
        # The event ID.
        self.event_id = event_id
        # The name of the alert.
        self.event_name = event_name
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The MD5 hash value of the file.
        self.md_5 = md_5
        # The storage key of the file in the OSS bucket.
        self.oss_key = oss_key
        # The maximum number of entries to return on each page in a paging query.
        # 
        # This parameter is required.
        self.page_size = page_size
        # If the file is a subfile in a compressed package, **ParentEventId** indicates the event ID of the alert for the compressed package itself.
        # 
        # Procedure to obtain and query alert events for subfiles in a compressed package:
        # 
        # 1. Call this operation first and check the **HasSubEvent** response parameter. If the value is **true**, the corresponding **EventId** is the event ID of the alert for the compressed package itself.
        # 2. Call this operation again and pass the **EventId** value to **ParentEventId** to view the alert events for the subfiles in the compressed package.
        self.parent_event_id = parent_event_id
        self.resource_directory_account_id = resource_directory_account_id
        # The risk level. Valid values:
        # 
        # - **high**: high risk
        # 
        # - **medium**: medium risk
        # 
        # - **low**: low risk
        self.risk_level = risk_level
        # The data source. Valid values:
        # - **API**: API detection
        # - **OSS**: OSS detection
        self.source = source
        # The status of the event. Valid values:
        # 
        # - 0: unhandled 
        # - 1: manually handled
        # - 2: whitelisted
        # - 3: ignored
        # - 4: access denied
        self.status = status
        # The end time of the anomalous event. The value is a UNIX timestamp in milliseconds.
        self.time_end = time_end
        # The start time of the anomalous event. The value is a UNIX timestamp in milliseconds.
        self.time_start = time_start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_detect is not None:
            result['AiDetect'] = self.ai_detect

        if self.batch_type is not None:
            result['BatchType'] = self.batch_type

        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.deep_analyze_status is not None:
            result['DeepAnalyzeStatus'] = self.deep_analyze_status

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.md_5 is not None:
            result['Md5'] = self.md_5

        if self.oss_key is not None:
            result['OssKey'] = self.oss_key

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.parent_event_id is not None:
            result['ParentEventId'] = self.parent_event_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        if self.time_end is not None:
            result['TimeEnd'] = self.time_end

        if self.time_start is not None:
            result['TimeStart'] = self.time_start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AiDetect') is not None:
            self.ai_detect = m.get('AiDetect')

        if m.get('BatchType') is not None:
            self.batch_type = m.get('BatchType')

        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('DeepAnalyzeStatus') is not None:
            self.deep_analyze_status = m.get('DeepAnalyzeStatus')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Md5') is not None:
            self.md_5 = m.get('Md5')

        if m.get('OssKey') is not None:
            self.oss_key = m.get('OssKey')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ParentEventId') is not None:
            self.parent_event_id = m.get('ParentEventId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TimeEnd') is not None:
            self.time_end = m.get('TimeEnd')

        if m.get('TimeStart') is not None:
            self.time_start = m.get('TimeStart')

        return self

