# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class InputFile(DaraModel):
    def __init__(
        self,
        addresses: List[main_models.Address] = None,
        album: str = None,
        album_artist: str = None,
        artist: str = None,
        composer: str = None,
        content_type: str = None,
        custom_id: str = None,
        custom_labels: Dict[str, Any] = None,
        figures: List[main_models.InputFileFigures] = None,
        file_hash: str = None,
        labels: List[main_models.Label] = None,
        lat_long: str = None,
        media_type: str = None,
        ossuri: str = None,
        performer: str = None,
        produce_time: str = None,
        title: str = None,
        uri: str = None,
    ):
        # The list of address information.
        # >Notice: This field takes effect only for the UpdateFileMeta and BatchUpdateFileMeta operations.</notice>
        self.addresses = addresses
        # The album.
        self.album = album
        # The album artist.
        self.album_artist = album_artist
        # The artist.
        self.artist = artist
        # The composer.
        self.composer = composer
        # Optional. Leave this field empty in most cases. The content type (MIME type) of the file.
        self.content_type = content_type
        # Optional. The custom ID of the file. After the file is indexed into the dataset, this ID is stored as an attribute of the row metadata to associate and map the file with your business system. You can specify this value based on your business requirements, such as associating a URI with an ID in your system. Specify a globally unique value.
        # 
        # During queries, this field supports prefix queries and sorting. For more information, see [Supported fields and operators](https://help.aliyun.com/document_detail/2743991.html).
        self.custom_id = custom_id
        # Optional. The list of custom labels for the file. This field stores custom key names and key-value pairs for your business. You can use these labels as filters during queries. For more information, see [Supported fields and operators](https://help.aliyun.com/document_detail/2743991.html).
        self.custom_labels = custom_labels
        # Optional. The list of figures to be updated. This field is used to remove a figure from a figure group or modify a figure group. For more information, see [Face clustering](https://help.aliyun.com/document_detail/477175.html).
        # >Notice: This field takes effect only for the UpdateFileMeta and BatchUpdateFileMeta operations.</notice>
        self.figures = figures
        # Optional. Leave this field empty in most cases. The hash value of the file. This field is required only when the URI is a PDS URI.
        self.file_hash = file_hash
        # The list of intelligent labels.
        # >Notice: This field takes effect only for the UpdateFileMeta and BatchUpdateFileMeta operations.</notice>
        self.labels = labels
        # The GPS latitude and longitude information.
        self.lat_long = lat_long
        # Optional. Leave this field empty in most cases. The media type of the file.
        self.media_type = media_type
        # Optional. Leave this field empty in most cases. The path of the OSS file. This field is optional only when the URI is a PDS URI.
        self.ossuri = ossuri
        # The performer.
        self.performer = performer
        # The time when the photo was taken.
        self.produce_time = produce_time
        # The title of the file.
        self.title = title
        # Required. The URI of the file object to be indexed or whose metadata is to be updated in the current request. OSS and PDS URIs are supported.
        # 
        # The format of an OSS URI is `oss://${Bucket}/${Object}`, where `${Bucket}` is the name of the OSS bucket that resides in the same region as the current project, and `${Object}` is the full path of the file including the file name extension.
        # 
        # The format of a PDS URI is `pds://domains/${domain}/drives/${drive}/files/${file}/revisions/${revision}`.
        # 
        # >Notice: URIs that start with `HTTP` are not supported.</notice>
        self.uri = uri

    def validate(self):
        if self.addresses:
            for v1 in self.addresses:
                 if v1:
                    v1.validate()
        if self.figures:
            for v1 in self.figures:
                 if v1:
                    v1.validate()
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Addresses'] = []
        if self.addresses is not None:
            for k1 in self.addresses:
                result['Addresses'].append(k1.to_map() if k1 else None)

        if self.album is not None:
            result['Album'] = self.album

        if self.album_artist is not None:
            result['AlbumArtist'] = self.album_artist

        if self.artist is not None:
            result['Artist'] = self.artist

        if self.composer is not None:
            result['Composer'] = self.composer

        if self.content_type is not None:
            result['ContentType'] = self.content_type

        if self.custom_id is not None:
            result['CustomId'] = self.custom_id

        if self.custom_labels is not None:
            result['CustomLabels'] = self.custom_labels

        result['Figures'] = []
        if self.figures is not None:
            for k1 in self.figures:
                result['Figures'].append(k1.to_map() if k1 else None)

        if self.file_hash is not None:
            result['FileHash'] = self.file_hash

        result['Labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['Labels'].append(k1.to_map() if k1 else None)

        if self.lat_long is not None:
            result['LatLong'] = self.lat_long

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.ossuri is not None:
            result['OSSURI'] = self.ossuri

        if self.performer is not None:
            result['Performer'] = self.performer

        if self.produce_time is not None:
            result['ProduceTime'] = self.produce_time

        if self.title is not None:
            result['Title'] = self.title

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.addresses = []
        if m.get('Addresses') is not None:
            for k1 in m.get('Addresses'):
                temp_model = main_models.Address()
                self.addresses.append(temp_model.from_map(k1))

        if m.get('Album') is not None:
            self.album = m.get('Album')

        if m.get('AlbumArtist') is not None:
            self.album_artist = m.get('AlbumArtist')

        if m.get('Artist') is not None:
            self.artist = m.get('Artist')

        if m.get('Composer') is not None:
            self.composer = m.get('Composer')

        if m.get('ContentType') is not None:
            self.content_type = m.get('ContentType')

        if m.get('CustomId') is not None:
            self.custom_id = m.get('CustomId')

        if m.get('CustomLabels') is not None:
            self.custom_labels = m.get('CustomLabels')

        self.figures = []
        if m.get('Figures') is not None:
            for k1 in m.get('Figures'):
                temp_model = main_models.InputFileFigures()
                self.figures.append(temp_model.from_map(k1))

        if m.get('FileHash') is not None:
            self.file_hash = m.get('FileHash')

        self.labels = []
        if m.get('Labels') is not None:
            for k1 in m.get('Labels'):
                temp_model = main_models.Label()
                self.labels.append(temp_model.from_map(k1))

        if m.get('LatLong') is not None:
            self.lat_long = m.get('LatLong')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('OSSURI') is not None:
            self.ossuri = m.get('OSSURI')

        if m.get('Performer') is not None:
            self.performer = m.get('Performer')

        if m.get('ProduceTime') is not None:
            self.produce_time = m.get('ProduceTime')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

class InputFileFigures(DaraModel):
    def __init__(
        self,
        figure_cluster_id: str = None,
        figure_id: str = None,
        figure_type: str = None,
    ):
        # The ID of the figure cluster. This includes the following reserved special cluster ID names:
        # 
        # - figure-cluster-id-independent: The face does not have a suitable group at the moment. When new images are added to the dataset and face clustering is performed, this face may be assigned to a group.
        # 
        # - figure-cluster-id-unavailable: The face has not been clustered yet. That is, face clustering has not been performed after new images are added to the dataset.
        self.figure_cluster_id = figure_cluster_id
        # The ID of the figure object.
        self.figure_id = figure_id
        # The figure type. Set this field to the fixed value `face`.
        self.figure_type = figure_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.figure_cluster_id is not None:
            result['FigureClusterId'] = self.figure_cluster_id

        if self.figure_id is not None:
            result['FigureId'] = self.figure_id

        if self.figure_type is not None:
            result['FigureType'] = self.figure_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FigureClusterId') is not None:
            self.figure_cluster_id = m.get('FigureClusterId')

        if m.get('FigureId') is not None:
            self.figure_id = m.get('FigureId')

        if m.get('FigureType') is not None:
            self.figure_type = m.get('FigureType')

        return self

