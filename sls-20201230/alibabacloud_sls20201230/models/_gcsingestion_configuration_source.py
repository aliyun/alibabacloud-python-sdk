# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class GCSIngestionConfigurationSource(DaraModel):
    def __init__(
        self,
        access_key_id: str = None,
        access_key_secret: str = None,
        advanced_parameters: Dict[str, Any] = None,
        bucket: str = None,
        compression_codec: str = None,
        encoding: str = None,
        end_time: int = None,
        endpoint: str = None,
        format: Dict[str, Any] = None,
        interval: str = None,
        pattern: str = None,
        prefix: str = None,
        processor_id: str = None,
        start_time: int = None,
        tag_pack_id: bool = None,
        time_field: str = None,
        time_format: str = None,
        time_pattern: str = None,
        time_zone: str = None,
    ):
        # gcs AccessKey ID
        # 
        # This parameter is required.
        self.access_key_id = access_key_id
        # gcs AccessKey Secret
        # 
        # This parameter is required.
        self.access_key_secret = access_key_secret
        # The advanced parameter settings.
        self.advanced_parameters = advanced_parameters
        # gcs bucket
        # 
        # This parameter is required.
        self.bucket = bucket
        # The compression type. Valid values: none, snappy, and gzip.
        # 
        # This parameter is required.
        self.compression_codec = compression_codec
        # The encoding type.
        # 
        # This parameter is required.
        self.encoding = encoding
        # The files modified before a specific time.
        self.end_time = end_time
        # The Google Cloud Storage (GCS) endpoint.
        # 
        # - By default, the global endpoint https://storage.googleapis.com is used. Enter a custom endpoint if you have special requirements.
        self.endpoint = endpoint
        # The format.
        # 
        # This parameter is required.
        self.format = format
        # The interval for checking new files.
        # 
        # This parameter is required.
        self.interval = interval
        # The regular expression filter for file paths.
        self.pattern = pattern
        # The prefix filter for file paths.
        self.prefix = prefix
        # The ID of the write processor.
        self.processor_id = processor_id
        # The files modified after a specific time.
        self.start_time = start_time
        # The configuration to enable contextual query.
        self.tag_pack_id = tag_pack_id
        # The time field to extract.
        self.time_field = time_field
        # The format of the time field.
        self.time_format = time_format
        # The regular expression for time extraction.
        self.time_pattern = time_pattern
        # The time zone of the time field.
        self.time_zone = time_zone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_key_id is not None:
            result['accessKeyId'] = self.access_key_id

        if self.access_key_secret is not None:
            result['accessKeySecret'] = self.access_key_secret

        if self.advanced_parameters is not None:
            result['advancedParameters'] = self.advanced_parameters

        if self.bucket is not None:
            result['bucket'] = self.bucket

        if self.compression_codec is not None:
            result['compressionCodec'] = self.compression_codec

        if self.encoding is not None:
            result['encoding'] = self.encoding

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint

        if self.format is not None:
            result['format'] = self.format

        if self.interval is not None:
            result['interval'] = self.interval

        if self.pattern is not None:
            result['pattern'] = self.pattern

        if self.prefix is not None:
            result['prefix'] = self.prefix

        if self.processor_id is not None:
            result['processorId'] = self.processor_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.tag_pack_id is not None:
            result['tagPackId'] = self.tag_pack_id

        if self.time_field is not None:
            result['timeField'] = self.time_field

        if self.time_format is not None:
            result['timeFormat'] = self.time_format

        if self.time_pattern is not None:
            result['timePattern'] = self.time_pattern

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessKeyId') is not None:
            self.access_key_id = m.get('accessKeyId')

        if m.get('accessKeySecret') is not None:
            self.access_key_secret = m.get('accessKeySecret')

        if m.get('advancedParameters') is not None:
            self.advanced_parameters = m.get('advancedParameters')

        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')

        if m.get('compressionCodec') is not None:
            self.compression_codec = m.get('compressionCodec')

        if m.get('encoding') is not None:
            self.encoding = m.get('encoding')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('format') is not None:
            self.format = m.get('format')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('pattern') is not None:
            self.pattern = m.get('pattern')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        if m.get('processorId') is not None:
            self.processor_id = m.get('processorId')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('tagPackId') is not None:
            self.tag_pack_id = m.get('tagPackId')

        if m.get('timeField') is not None:
            self.time_field = m.get('timeField')

        if m.get('timeFormat') is not None:
            self.time_format = m.get('timeFormat')

        if m.get('timePattern') is not None:
            self.time_pattern = m.get('timePattern')

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        return self

