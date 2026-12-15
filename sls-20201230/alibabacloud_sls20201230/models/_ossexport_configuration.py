# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class OSSExportConfiguration(DaraModel):
    def __init__(
        self,
        from_time: int = None,
        logstore: str = None,
        role_arn: str = None,
        sink: main_models.OSSExportConfigurationSink = None,
        source_secure_transport: bool = None,
        to_time: int = None,
    ):
        # The start time of the time range. If the value is set to 1, the shipping starts from the first entry of data in the Logstore.
        self.from_time = from_time
        # The name of the Logstore.
        self.logstore = logstore
        # The ARN of the RAM role used to read Simple Log Service data. Specify the ARN of your RAM role.
        self.role_arn = role_arn
        # The configuration for shipping data to OSS.
        self.sink = sink
        # Specifies whether to use secure transport.
        self.source_secure_transport = source_secure_transport
        # The end time of the time range. If the value is set to 0, the task runs continuously until it is manually stopped.
        self.to_time = to_time

    def validate(self):
        if self.sink:
            self.sink.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.sink is not None:
            result['sink'] = self.sink.to_map()

        if self.source_secure_transport is not None:
            result['sourceSecureTransport'] = self.source_secure_transport

        if self.to_time is not None:
            result['toTime'] = self.to_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('sink') is not None:
            temp_model = main_models.OSSExportConfigurationSink()
            self.sink = temp_model.from_map(m.get('sink'))

        if m.get('sourceSecureTransport') is not None:
            self.source_secure_transport = m.get('sourceSecureTransport')

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        return self

class OSSExportConfigurationSink(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        buffer_interval: int = None,
        buffer_size: int = None,
        compression_type: str = None,
        content_detail: Dict[str, Any] = None,
        content_type: str = None,
        delay_sec: int = None,
        delay_seconds: int = None,
        enable_dynamic_partition: bool = None,
        endpoint: str = None,
        error_output_prefix: str = None,
        path_format: str = None,
        path_format_type: str = None,
        prefix: str = None,
        role_arn: str = None,
        suffix: str = None,
        time_zone: str = None,
    ):
        # OSS Bucket
        # 
        # This parameter is required.
        self.bucket = bucket
        # The shipping interval. Valid values: 300 to 900. Unit: seconds.
        self.buffer_interval = buffer_interval
        # The size of the shipped object. Valid values: 5 to 256. Unit: MB.
        self.buffer_size = buffer_size
        # The compression type. Four compression types are supported: snappy, gzip, zstd, and none.
        self.compression_type = compression_type
        # The content details of the OSS object. Note: The value of this parameter is in JSON format and must be updated based on the value of the contentType parameter.
        self.content_detail = content_detail
        # The storage format of the OSS object. Four formats are supported: json, parquet, csv, and orc.
        self.content_type = content_type
        # The delayed shipping time.
        # > - This field is deprecated.
        self.delay_sec = delay_sec
        # The delayed shipping time. The specified time cannot exceed the data retention period of the destination Logstore.
        self.delay_seconds = delay_seconds
        # Specifies whether to enable dynamic partitioning. This parameter takes effect only for OSS data shipping.
        self.enable_dynamic_partition = enable_dynamic_partition
        # - The OSS endpoint. Only internal OSS endpoints in the same region are supported. For more information, see [OSS regions and endpoints](https://help.aliyun.com/document_detail/31837.html). The value format is `http://+OSS endpoint`.
        # - The OSS-HDFS endpoint. Only internal OSS-HDFS endpoints in the same region are supported.
        # 
        # This parameter is required.
        self.endpoint = endpoint
        # The directory for failed data. This parameter takes effect only for OSS data shipping.
        self.error_output_prefix = error_output_prefix
        # The partition format. For more information, see [Partition format](https://help.aliyun.com/document_detail/371934.html).
        # 
        # This parameter is required.
        self.path_format = path_format
        # The type of the partition format.
        # 
        # This parameter is required.
        self.path_format_type = path_format_type
        # The prefix of the OSS object.
        self.prefix = prefix
        # The ARN of the RAM role used to write data to OSS. Specify the ARN of your RAM role.
        # 
        # This parameter is required.
        self.role_arn = role_arn
        # The suffix of the OSS object.
        self.suffix = suffix
        # The time zone. For more information, see [Time zone list](https://help.aliyun.com/document_detail/375323.html).
        self.time_zone = time_zone

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['bucket'] = self.bucket

        if self.buffer_interval is not None:
            result['bufferInterval'] = self.buffer_interval

        if self.buffer_size is not None:
            result['bufferSize'] = self.buffer_size

        if self.compression_type is not None:
            result['compressionType'] = self.compression_type

        if self.content_detail is not None:
            result['contentDetail'] = self.content_detail

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.delay_sec is not None:
            result['delaySec'] = self.delay_sec

        if self.delay_seconds is not None:
            result['delaySeconds'] = self.delay_seconds

        if self.enable_dynamic_partition is not None:
            result['enableDynamicPartition'] = self.enable_dynamic_partition

        if self.endpoint is not None:
            result['endpoint'] = self.endpoint

        if self.error_output_prefix is not None:
            result['errorOutputPrefix'] = self.error_output_prefix

        if self.path_format is not None:
            result['pathFormat'] = self.path_format

        if self.path_format_type is not None:
            result['pathFormatType'] = self.path_format_type

        if self.prefix is not None:
            result['prefix'] = self.prefix

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.suffix is not None:
            result['suffix'] = self.suffix

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bucket') is not None:
            self.bucket = m.get('bucket')

        if m.get('bufferInterval') is not None:
            self.buffer_interval = m.get('bufferInterval')

        if m.get('bufferSize') is not None:
            self.buffer_size = m.get('bufferSize')

        if m.get('compressionType') is not None:
            self.compression_type = m.get('compressionType')

        if m.get('contentDetail') is not None:
            self.content_detail = m.get('contentDetail')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('delaySec') is not None:
            self.delay_sec = m.get('delaySec')

        if m.get('delaySeconds') is not None:
            self.delay_seconds = m.get('delaySeconds')

        if m.get('enableDynamicPartition') is not None:
            self.enable_dynamic_partition = m.get('enableDynamicPartition')

        if m.get('endpoint') is not None:
            self.endpoint = m.get('endpoint')

        if m.get('errorOutputPrefix') is not None:
            self.error_output_prefix = m.get('errorOutputPrefix')

        if m.get('pathFormat') is not None:
            self.path_format = m.get('pathFormat')

        if m.get('pathFormatType') is not None:
            self.path_format_type = m.get('pathFormatType')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('suffix') is not None:
            self.suffix = m.get('suffix')

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        return self

