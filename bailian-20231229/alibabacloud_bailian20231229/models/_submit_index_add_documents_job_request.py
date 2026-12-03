# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bailian20231229 import models as main_models
from darabonba.model import DaraModel

class SubmitIndexAddDocumentsJobRequest(DaraModel):
    def __init__(
        self,
        category_ids: List[str] = None,
        chunk_mode: str = None,
        chunk_size: int = None,
        document_ids: List[str] = None,
        enable_headers: bool = None,
        extra: main_models.SubmitIndexAddDocumentsJobRequestExtra = None,
        index_id: str = None,
        overlap_size: int = None,
        separator: str = None,
        source_type: str = None,
    ):
        # The list of category IDs.
        self.category_ids = category_ids
        # <props="china">
        # Specifies whether to enable custom chunking. This setting applies only to the files that you append in this request. For more information, see [Knowledge base](https://help.aliyun.com/document_detail/2807740.html). Valid values (you cannot specify multiple values at the same time):
        # 
        # - **length**: chunk by length. The text is strictly chunked based on the ChunkSize and OverlapSize values that you specify. If you do not specify these two parameters, the system uses the default values (ChunkSize is 500 and OverlapSize is 100). Chunking by length does not support the Separator parameter. Even if you specify it, it does not take effect.
        # - **page**: chunk by page. If you specify ChunkSize, it is taken into account during chunking. If you do not specify it, the default value 500 is used. Chunking by page does not support the OverlapSize and Separator parameters. Even if you specify them, they do not take effect.
        # - **h1** to **h5**: chunk by heading of the corresponding level (h1 is the first-level heading, and so on. The deepest supported level is h5, which is the fifth-level heading). If you specify ChunkSize, it is taken into account during chunking. If you do not specify it, the default value 500 is used. Chunking by heading does not support the OverlapSize and Separator parameters. Even if you specify them, they do not take effect.
        # - **regex**: chunk by regular expression. In this case, you must specify the Separator parameter. If you specify ChunkSize, it is taken into account during chunking. If you do not specify it, the default value 500 is used. Chunking by regular expression does not support the OverlapSize parameter. Even if you specify it, it does not take effect.
        # 
        # The default value is empty, which indicates intelligent chunking.
        # 
        # 
        # 
        # 
        # <props="intl">
        # 
        # > This parameter is not available. Do not specify this parameter.
        self.chunk_mode = chunk_mode
        # <props="china">
        # The chunk size, which is the maximum number of characters that you want each text chunk to contain. This setting applies only to the files that you append in this request. If the text exceeds this length:
        # 
        # - **Intelligent chunking** (you do not specify chunkMode): the text is likely to be truncated.
        # - **Custom chunking** (you specify chunkMode): the text is forcibly split.
        # 
        # Valid values: 1 to 6000. If you do not specify this parameter, the default value 500 is used.
        # 
        # For more information, see [Knowledge base](https://help.aliyun.com/document_detail/2807740.html).
        # 
        # > Note that if you specify the ChunkSize parameter and set it to a value less than 100, you must specify the OverlapSize parameter. You can also choose not to specify these two parameters, and the system uses the default values.
        # 
        # 
        # 
        # <props="intl">
        # 
        # > This parameter is not available. Do not specify this parameter.
        self.chunk_size = chunk_size
        # The list of file IDs.
        self.document_ids = document_ids
        # Specifies whether to enable header concatenation for Excel files. After this feature is enabled, the knowledge base treats the first row of data in all XLSX and XLS files as the header and automatically concatenates it to each text chunk (data row). This prevents the large language model from mistakenly treating the header as a normal data row.
        # 
        # 
        # > We recommend that you enable this feature only when all imported files are in XLSX or XLS format and contain headers. Otherwise, do not enable this feature.
        # >
        # 
        # Valid values:
        # - true: enabled
        # - false: disabled
        # 
        # Default value: false.
        self.enable_headers = enable_headers
        # The optional extended information, which contains the uniqueId string field.
        self.extra = extra
        # The ID of the knowledge base, which is the Data.Id value returned by the **CreateIndex** operation.
        # 
        # This parameter is required.
        self.index_id = index_id
        # <props="china">
        # The chunk overlap size. This setting applies only to the files that you append in this request. It specifies the number of overlapping characters between the current text chunk and the previous text chunk. For more information, see [Knowledge base](https://help.aliyun.com/document_detail/2807740.html). Valid values: 0 to 1024.
        # 
        # If you do not specify this parameter, the default value 100 is used.
        # > Note that the value of OverlapSize must be less than the value of ChunkSize. Otherwise, chunking exceptions occur.
        # 
        # 
        # 
        # <props="intl">
        # 
        # > This parameter is not available. Do not specify this parameter.
        self.overlap_size = overlap_size
        # <props="china">
        # The sentence separator. This parameter takes effect only when chunkMode is set to **regex**. Otherwise, it does not take effect even if you specify it. You can specify a regular expression (only one is supported) to split the file into small text chunks. For more information, see [Knowledge base](https://help.aliyun.com/document_detail/2807740.html).
        # 
        # If you use intelligent chunking (you do not specify chunkMode), keep the default empty value.
        # 
        # 
        # 
        # <props="intl">
        # 
        # > This parameter is not available. Do not specify this parameter.
        self.separator = separator
        # The type of the data source. Valid values:
        # - DATA_CENTER_CATEGORY: category. This value indicates that all documents under a specified category in <props="china">[Application Data](https://bailian.console.aliyun.com/?tab=app#/data-center)<props="intl">[Application Data](https://modelstudio.console.alibabacloud.com/?tab=app#/data-center) are imported. You can import documents from multiple categories.
        # - DATA_CENTER_FILE: document. This value indicates that specified files in <props="china">[Application Data](https://bailian.console.aliyun.com/?tab=app#/data-center)<props="intl">[Application Data](https://modelstudio.console.alibabacloud.com/?tab=app#/data-center) are imported. You can import multiple files.
        # 
        # > If you set this parameter to DATA_CENTER_CATEGORY, you must specify the CategoryIds parameter. If you set this parameter to DATA_CENTER_FILE, you must specify the DocumentIds parameter.
        # >
        # 
        # This parameter is required.
        self.source_type = source_type

    def validate(self):
        if self.extra:
            self.extra.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_ids is not None:
            result['CategoryIds'] = self.category_ids

        if self.chunk_mode is not None:
            result['ChunkMode'] = self.chunk_mode

        if self.chunk_size is not None:
            result['ChunkSize'] = self.chunk_size

        if self.document_ids is not None:
            result['DocumentIds'] = self.document_ids

        if self.enable_headers is not None:
            result['EnableHeaders'] = self.enable_headers

        if self.extra is not None:
            result['Extra'] = self.extra.to_map()

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.overlap_size is not None:
            result['OverlapSize'] = self.overlap_size

        if self.separator is not None:
            result['Separator'] = self.separator

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryIds') is not None:
            self.category_ids = m.get('CategoryIds')

        if m.get('ChunkMode') is not None:
            self.chunk_mode = m.get('ChunkMode')

        if m.get('ChunkSize') is not None:
            self.chunk_size = m.get('ChunkSize')

        if m.get('DocumentIds') is not None:
            self.document_ids = m.get('DocumentIds')

        if m.get('EnableHeaders') is not None:
            self.enable_headers = m.get('EnableHeaders')

        if m.get('Extra') is not None:
            temp_model = main_models.SubmitIndexAddDocumentsJobRequestExtra()
            self.extra = temp_model.from_map(m.get('Extra'))

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('OverlapSize') is not None:
            self.overlap_size = m.get('OverlapSize')

        if m.get('Separator') is not None:
            self.separator = m.get('Separator')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

class SubmitIndexAddDocumentsJobRequestExtra(DaraModel):
    def __init__(
        self,
        unique_id: str = None,
    ):
        # The custom unique identifier of the caller in the extended information.
        self.unique_id = unique_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.unique_id is not None:
            result['uniqueId'] = self.unique_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('uniqueId') is not None:
            self.unique_id = m.get('uniqueId')

        return self

