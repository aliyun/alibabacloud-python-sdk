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
        # Addresses
        self.addresses = addresses
        # Album
        self.album = album
        # AlbumArtist
        self.album_artist = album_artist
        # Artist
        self.artist = artist
        # Composer
        self.composer = composer
        # ContentType
        self.content_type = content_type
        # CustomId
        self.custom_id = custom_id
        # CustomLabels
        self.custom_labels = custom_labels
        # Figures
        self.figures = figures
        # FileHash
        self.file_hash = file_hash
        # Labels
        self.labels = labels
        # LatLong
        self.lat_long = lat_long
        # MediaType
        self.media_type = media_type
        # OSSURI
        self.ossuri = ossuri
        # Performer
        self.performer = performer
        # ProduceTime
        self.produce_time = produce_time
        # Title
        self.title = title
        # URI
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
        # FigureClusterId
        self.figure_cluster_id = figure_cluster_id
        # FigureId
        self.figure_id = figure_id
        # FigureType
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

