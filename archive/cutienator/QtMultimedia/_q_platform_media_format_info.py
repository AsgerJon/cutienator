"""
QPlatformMediaFormatInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qplatformmediaformatinfo_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QPlatformMediaFormatInfo to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QImageCapture, QMediaFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QDebug


class QPlatformMediaFormatInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformMediaFormatInfo: a plain Python object
  standing in front of one C++ QPlatformMediaFormatInfo.

  C++ hands a QPlatformMediaFormatInfo around as a copy, so every C++
  QPlatformMediaFormatInfo behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlatformMediaFormatInfo that has a ritual and that
  Python can call so far, 5 names in all: 'supportedFileFormats',
  'supportedAudioCodecs', 'supportedVideoCodecs', 'isSupported',
  'fixupCodecMaps'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QPlatformMediaFormatInfo that Python can read are
  attributes, 3 in all: 'encoders', 'decoders', 'imageFormats'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformMediaFormatInfo::~QPlatformMediaFormatInfo()': the
    destructor: Python removes its C++ QPlatformMediaFormatInfo by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QPlatformMediaFormatInfo is created at the first use, not by
    'QPlatformMediaFormatInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlatformMediaFormatInfo back gives a copy the ritual
    made for Python, in a new cute QPlatformMediaFormatInfo.
  """

  #  The classes Qt writes inside QPlatformMediaFormatInfo, each a class in
  #  here as in C++.

  class CodecMap(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPlatformMediaFormatInfo::CodecMap: a plain Python
    object standing in front of one C++ QPlatformMediaFormatInfo::CodecMap.

    C++ hands a QPlatformMediaFormatInfo::CodecMap around as a copy, so every
    C++ QPlatformMediaFormatInfo::CodecMap behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QPlatformMediaFormatInfo::CodecMap that has a
    ritual and that Python can call so far, 1 name in all: '__rlshift__'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QPlatformMediaFormatInfo::CodecMap that Python can read are
    attributes, 3 in all: 'format', 'audio', 'video'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPlatformMediaFormatInfo::CodecMap::~CodecMap()': the destructor:
      Python removes its C++ QPlatformMediaFormatInfo::CodecMap by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QPlatformMediaFormatInfo::CodecMap is created at the first use,
      not by 'QPlatformMediaFormatInfo::CodecMap(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPlatformMediaFormatInfo::CodecMap back gives a
      copy the ritual made for Python, in a new cute
      QPlatformMediaFormatInfo::CodecMap.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDebug = WAIT['QDebug']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPlatformMediaFormatInfo::CodecMap'

    #  Qt's '~QPlatformMediaFormatInfo::CodecMap()'. Naming it makes this a
    #  value class: Python owns every C++ QPlatformMediaFormatInfo::CodecMap
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QPlatformMediaFormatInfo8CodecMapD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPlatformMediaFormatInfo::CodecMap, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    format = Field()
    audio = Field()
    video = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.GET
    def _getFormat(self) -> QMediaFormat.FileFormat:
      """
      Reads Qt's data member 'QMediaFormat::FileFormat
      QPlatformMediaFormatInfo::CodecMap::format'.
      """
      #  reads the data member QMediaFormat::FileFormat
      #      QPlatformMediaFormatInfo::CodecMap::format
      return QMediaFormat.FileFormat(self.uglySide.call(
          'ritual_get_24QPlatformMediaFormatInfo8CodecMap6format',
      ))

    @audio.GET
    def _getAudio(self) -> QList[QMediaFormat.AudioCodec]:
      """
      Reads Qt's data member 'QList<QMediaFormat::AudioCodec>
      QPlatformMediaFormatInfo::CodecMap::audio' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QPlatformMediaFormatInfo::CodecMap. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QMediaFormat::AudioCodec>
      #      QPlatformMediaFormatInfo::CodecMap::audio
      address = self.uglySide.call(
          'ritual_get_24QPlatformMediaFormatInfo8CodecMap5audio',
      )
      return QList[QMediaFormat.AudioCodec]._cuteInside(address, self)

    @video.GET
    def _getVideo(self) -> QList[QMediaFormat.VideoCodec]:
      """
      Reads Qt's data member 'QList<QMediaFormat::VideoCodec>
      QPlatformMediaFormatInfo::CodecMap::video' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QPlatformMediaFormatInfo::CodecMap. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QMediaFormat::VideoCodec>
      #      QPlatformMediaFormatInfo::CodecMap::video
      address = self.uglySide.call(
          'ritual_get_24QPlatformMediaFormatInfo8CodecMap5video',
      )
      return QList[QMediaFormat.VideoCodec]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.SET
    def _setFormat(self, value: QMediaFormat.FileFormat) -> None:
      """
      Writes Qt's data member 'QMediaFormat::FileFormat
      QPlatformMediaFormatInfo::CodecMap::format'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMediaFormat.FileFormat):
        raise TypeException('format', value, QMediaFormat.FileFormat)
      #  writes the data member QMediaFormat::FileFormat
      #      QPlatformMediaFormatInfo::CodecMap::format
      self.uglySide.call(
          'ritual_set_24QPlatformMediaFormatInfo8CodecMap6format',
          value.value,
      )

    @audio.SET
    def _setAudio(self, value: QList[QMediaFormat.AudioCodec]) -> None:
      """
      Writes Qt's data member 'QList<QMediaFormat::AudioCodec>
      QPlatformMediaFormatInfo::CodecMap::audio'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QMediaFormat.AudioCodec](value)
      if not isinstance(value, QList[QMediaFormat.AudioCodec]):
        raise TypeException('audio', value, QList[QMediaFormat.AudioCodec])
      #  writes the data member QList<QMediaFormat::AudioCodec>
      #      QPlatformMediaFormatInfo::CodecMap::audio
      self.uglySide.call(
          'ritual_set_24QPlatformMediaFormatInfo8CodecMap5audio',
          self._valueOf(value),
      )

    @video.SET
    def _setVideo(self, value: QList[QMediaFormat.VideoCodec]) -> None:
      """
      Writes Qt's data member 'QList<QMediaFormat::VideoCodec>
      QPlatformMediaFormatInfo::CodecMap::video'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QMediaFormat.VideoCodec](value)
      if not isinstance(value, QList[QMediaFormat.VideoCodec]):
        raise TypeException('video', value, QList[QMediaFormat.VideoCodec])
      #  writes the data member QList<QMediaFormat::VideoCodec>
      #      QPlatformMediaFormatInfo::CodecMap::video
      self.uglySide.call(
          'ritual_set_24QPlatformMediaFormatInfo8CodecMap5video',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CodecMap:
      """
      Gives a new QPlatformMediaFormatInfo::CodecMap made by Qt's copy
      constructor: a C++ QPlatformMediaFormatInfo::CodecMap of its own, which
      Python owns, holding what this one holds.
      """
      return QPlatformMediaFormatInfo.CodecMap(self)

    def __deepcopy__(self, memo: dict) -> CodecMap:
      """As '__copy__': C++ copies a QPlatformMediaFormatInfo::CodecMap whole."""
      return QPlatformMediaFormatInfo.CodecMap(self)

    @overload(QDebug)
    def __rlshift__(self, dbg: QDebug) -> QDebug:
      """
      Calls Qt's 'QDebug operator<<(QDebug dbg, const CodecMap &m)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qplatformmediaformatinfo-codecmap.html

      Parameters
      ----------

      dbg : QDebug
        Passed on as a value: Qt reads the C++ QDebug, which stays Python's
        own.

      Returns
      -------

      QDebug
        A new cute QDebug around the copy Qt gave back. Python owns it.
      """
      #  QDebug operator<<(QDebug dbg, const CodecMap &m)
      address = Rituals.callFrom(
          'QtMultimedia',
          'ritual_Zls6QDebugRKN24QPlatformMediaFormatInfo8CodecMapE',
          CuteMixin._valueOf(dbg), CuteMixin._valueOf(self),
      )
      from ..QtCore import QDebug
      return QDebug._cuteOwning(address)

    @overload.fallback
    def __rlshift__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QPlatformMediaFormatInfo::CodecMap::CodecMap()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qplatformmediaformatinfo-codecmap.html#CodecMap
      """
      #  QPlatformMediaFormatInfo::CodecMap::CodecMap()
      self._noteCreation(
          QPlatformMediaFormatInfo.CodecMap, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN24QPlatformMediaFormatInfo8CodecMapC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QPlatformMediaFormatInfo.CodecMap) -> None:
      """
      Notes what was given, for Qt's
      'QPlatformMediaFormatInfo::CodecMap::CodecMap(const
      QPlatformMediaFormatInfo::CodecMap &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qplatformmediaformatinfo-codecmap.html#CodecMap

      Parameters
      ----------

      other : QPlatformMediaFormatInfo.CodecMap
        Passed on as a value: Qt reads the C++
        QPlatformMediaFormatInfo::CodecMap, which stays Python's own.
      """
      #  QPlatformMediaFormatInfo::CodecMap::CodecMap(const
      #      QPlatformMediaFormatInfo::CodecMap &other)
      self._noteCreation(
          QPlatformMediaFormatInfo.CodecMap, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN24QPlatformMediaFormatInfo8CodecMapC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QPlatformMediaFormatInfo::CodecMap>': the list of
  #  QPlatformMediaFormatInfo::CodecMap, which 'QList[CodecMap]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QPlatformMediaFormatInfo::CodecMap.
  QList.createSpecialization(
      CodecMap, 'value',
      make='ritual_list_make_QPlatformMediaFormatInfo__CodecMap',
      add='ritual_list_add_QPlatformMediaFormatInfo__CodecMap',
      size='ritual_list_size_QPlatformMediaFormatInfo__CodecMap',
      at='ritual_list_at_QPlatformMediaFormatInfo__CodecMap',
      drop='ritual_list_drop_QPlatformMediaFormatInfo__CodecMap',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformMediaFormatInfo'

  #  Qt's '~QPlatformMediaFormatInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QPlatformMediaFormatInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QPlatformMediaFormatInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformMediaFormatInfo, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  encoders = Field()
  decoders = Field()
  imageFormats = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @encoders.GET
  def _getEncoders(self) -> QList[CodecMap]:
    """
    Reads Qt's data member 'QList<QPlatformMediaFormatInfo::CodecMap>
    QPlatformMediaFormatInfo::encoders' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPlatformMediaFormatInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<CodecMap>
    #      QPlatformMediaFormatInfo::encoders
    address = self.uglySide.call(
        'ritual_get_24QPlatformMediaFormatInfo8encoders',
    )
    return QList[QPlatformMediaFormatInfo.CodecMap]._cuteInside(address, self)

  @decoders.GET
  def _getDecoders(self) -> QList[CodecMap]:
    """
    Reads Qt's data member 'QList<QPlatformMediaFormatInfo::CodecMap>
    QPlatformMediaFormatInfo::decoders' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPlatformMediaFormatInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<CodecMap>
    #      QPlatformMediaFormatInfo::decoders
    address = self.uglySide.call(
        'ritual_get_24QPlatformMediaFormatInfo8decoders',
    )
    return QList[QPlatformMediaFormatInfo.CodecMap]._cuteInside(address, self)

  @imageFormats.GET
  def _getImageFormats(self) -> QList[QImageCapture.FileFormat]:
    """
    Reads Qt's data member 'QList<QImageCapture::FileFormat>
    QPlatformMediaFormatInfo::imageFormats' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QPlatformMediaFormatInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QImageCapture::FileFormat>
    #      QPlatformMediaFormatInfo::imageFormats
    address = self.uglySide.call(
        'ritual_get_24QPlatformMediaFormatInfo12imageFormats',
    )
    return QList[QImageCapture.FileFormat]._cuteInside(address, self)

  @overload(QMediaFormat, QMediaFormat.ConversionMode)
  def supportedFileFormats(
      self,
      constraints: QMediaFormat,
      m: QMediaFormat.ConversionMode,
  ) -> QList[QMediaFormat.FileFormat]:
    """
    Calls Qt's 'QList<QMediaFormat::FileFormat>
    QPlatformMediaFormatInfo::supportedFileFormats(const QMediaFormat
    &constraints, QMediaFormat::ConversionMode m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html#supportedFileFormats

    Parameters
    ----------

    constraints : QMediaFormat
      Passed on as a value: Qt reads the C++ QMediaFormat, which stays
      Python's own.

    m : QMediaFormat.ConversionMode
      Passed on as its number.

    Returns
    -------

    QList[QMediaFormat.FileFormat]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMediaFormat::FileFormat>
    #      QPlatformMediaFormatInfo::supportedFileFormats(const QMediaFormat
    #      &constraints, QMediaFormat::ConversionMode m) const
    address = self.uglySide.call(
        'ritual_ZNK24QPlatformMediaFormatInfo20supportedFileFormatsERK12QMe'
        'diaFormatNS0_14ConversionModeE',
        self._valueOf(constraints), m.value,
    )
    return QList[QMediaFormat.FileFormat]._cuteOwning(address)

  @overload(QMediaFormat, QMediaFormat.ConversionMode)
  def supportedAudioCodecs(
      self,
      constraints: QMediaFormat,
      m: QMediaFormat.ConversionMode,
  ) -> QList[QMediaFormat.AudioCodec]:
    """
    Calls Qt's 'QList<QMediaFormat::AudioCodec>
    QPlatformMediaFormatInfo::supportedAudioCodecs(const QMediaFormat
    &constraints, QMediaFormat::ConversionMode m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html#supportedAudioCodecs

    Parameters
    ----------

    constraints : QMediaFormat
      Passed on as a value: Qt reads the C++ QMediaFormat, which stays
      Python's own.

    m : QMediaFormat.ConversionMode
      Passed on as its number.

    Returns
    -------

    QList[QMediaFormat.AudioCodec]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMediaFormat::AudioCodec>
    #      QPlatformMediaFormatInfo::supportedAudioCodecs(const QMediaFormat
    #      &constraints, QMediaFormat::ConversionMode m) const
    address = self.uglySide.call(
        'ritual_ZNK24QPlatformMediaFormatInfo20supportedAudioCodecsERK12QMe'
        'diaFormatNS0_14ConversionModeE',
        self._valueOf(constraints), m.value,
    )
    return QList[QMediaFormat.AudioCodec]._cuteOwning(address)

  @overload(QMediaFormat, QMediaFormat.ConversionMode)
  def supportedVideoCodecs(
      self,
      constraints: QMediaFormat,
      m: QMediaFormat.ConversionMode,
  ) -> QList[QMediaFormat.VideoCodec]:
    """
    Calls Qt's 'QList<QMediaFormat::VideoCodec>
    QPlatformMediaFormatInfo::supportedVideoCodecs(const QMediaFormat
    &constraints, QMediaFormat::ConversionMode m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html#supportedVideoCodecs

    Parameters
    ----------

    constraints : QMediaFormat
      Passed on as a value: Qt reads the C++ QMediaFormat, which stays
      Python's own.

    m : QMediaFormat.ConversionMode
      Passed on as its number.

    Returns
    -------

    QList[QMediaFormat.VideoCodec]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMediaFormat::VideoCodec>
    #      QPlatformMediaFormatInfo::supportedVideoCodecs(const QMediaFormat
    #      &constraints, QMediaFormat::ConversionMode m) const
    address = self.uglySide.call(
        'ritual_ZNK24QPlatformMediaFormatInfo20supportedVideoCodecsERK12QMe'
        'diaFormatNS0_14ConversionModeE',
        self._valueOf(constraints), m.value,
    )
    return QList[QMediaFormat.VideoCodec]._cuteOwning(address)

  @overload(QMediaFormat, QMediaFormat.ConversionMode)
  def isSupported(
      self,
      format: QMediaFormat,
      m: QMediaFormat.ConversionMode,
  ) -> bool:
    """
    Calls Qt's 'bool QPlatformMediaFormatInfo::isSupported(const QMediaFormat
    &format, QMediaFormat::ConversionMode m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html#isSupported

    Parameters
    ----------

    format : QMediaFormat
      Passed on as a value: Qt reads the C++ QMediaFormat, which stays
      Python's own.

    m : QMediaFormat.ConversionMode
      Passed on as its number.
    """
    #  bool QPlatformMediaFormatInfo::isSupported(const QMediaFormat &format,
    #      QMediaFormat::ConversionMode m) const
    return self.uglySide.call(
        'ritual_ZNK24QPlatformMediaFormatInfo11isSupportedERK12QMediaFormat'
        'NS0_14ConversionModeE',
        self._valueOf(format), m.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @encoders.SET
  def _setEncoders(self, value: QList[CodecMap]) -> None:
    """
    Writes Qt's data member 'QList<QPlatformMediaFormatInfo::CodecMap>
    QPlatformMediaFormatInfo::encoders'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPlatformMediaFormatInfo.CodecMap](value)
    if not isinstance(value, QList[QPlatformMediaFormatInfo.CodecMap]):
      raise TypeException(
          'encoders', value, QList[QPlatformMediaFormatInfo.CodecMap])
    #  writes the data member QList<CodecMap>
    #      QPlatformMediaFormatInfo::encoders
    self.uglySide.call(
        'ritual_set_24QPlatformMediaFormatInfo8encoders',
        self._valueOf(value),
    )

  @decoders.SET
  def _setDecoders(self, value: QList[CodecMap]) -> None:
    """
    Writes Qt's data member 'QList<QPlatformMediaFormatInfo::CodecMap>
    QPlatformMediaFormatInfo::decoders'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QPlatformMediaFormatInfo.CodecMap](value)
    if not isinstance(value, QList[QPlatformMediaFormatInfo.CodecMap]):
      raise TypeException(
          'decoders', value, QList[QPlatformMediaFormatInfo.CodecMap])
    #  writes the data member QList<CodecMap>
    #      QPlatformMediaFormatInfo::decoders
    self.uglySide.call(
        'ritual_set_24QPlatformMediaFormatInfo8decoders',
        self._valueOf(value),
    )

  @imageFormats.SET
  def _setImageFormats(self, value: QList[QImageCapture.FileFormat]) -> None:
    """
    Writes Qt's data member 'QList<QImageCapture::FileFormat>
    QPlatformMediaFormatInfo::imageFormats'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QImageCapture.FileFormat](value)
    if not isinstance(value, QList[QImageCapture.FileFormat]):
      raise TypeException(
          'imageFormats', value, QList[QImageCapture.FileFormat])
    #  writes the data member QList<QImageCapture::FileFormat>
    #      QPlatformMediaFormatInfo::imageFormats
    self.uglySide.call(
        'ritual_set_24QPlatformMediaFormatInfo12imageFormats',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlatformMediaFormatInfo:
    """
    Gives a new QPlatformMediaFormatInfo made by Qt's copy constructor: a C++
    QPlatformMediaFormatInfo of its own, which Python owns, holding what this
    one holds.
    """
    return QPlatformMediaFormatInfo(self)

  def __deepcopy__(self, memo: dict) -> QPlatformMediaFormatInfo:
    """As '__copy__': C++ copies a QPlatformMediaFormatInfo whole."""
    return QPlatformMediaFormatInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformMediaFormatInfo::QPlatformMediaFormatInfo()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html
    """
    #  QPlatformMediaFormatInfo::QPlatformMediaFormatInfo()
    self._noteCreation(QPlatformMediaFormatInfo, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN24QPlatformMediaFormatInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlatformMediaFormatInfo) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformMediaFormatInfo::QPlatformMediaFormatInfo(const
    QPlatformMediaFormatInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html

    Parameters
    ----------

    other : QPlatformMediaFormatInfo
      Passed on as a value: Qt reads the C++ QPlatformMediaFormatInfo, which
      stays Python's own.
    """
    #  QPlatformMediaFormatInfo::QPlatformMediaFormatInfo(const
    #      QPlatformMediaFormatInfo &other)
    self._noteCreation(QPlatformMediaFormatInfo, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN24QPlatformMediaFormatInfoC1ERKS_',
        self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def fixupCodecMaps(self) -> None:
    """
    Calls Qt's 'void QPlatformMediaFormatInfo::fixupCodecMaps()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformmediaformatinfo.html#fixupCodecMaps
    """
    #  void QPlatformMediaFormatInfo::fixupCodecMaps()
    self.uglySide.call(
        'ritual_ZN24QPlatformMediaFormatInfo14fixupCodecMapsEv',
    )
