"""
QSSGLoadedTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLoadedTexture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
  from . import QSSGRenderTextureData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QSSGRenderTextureData = WAIT['QSSGRenderTextureData']
  QSSGRenderTextureFormat = WAIT['QSSGRenderTextureFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGLoadedTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLoadedTexture: a plain Python object standing in
  front of one C++ QSSGLoadedTexture.

  C++ hands a QSSGLoadedTexture around as a copy, so every C++
  QSSGLoadedTexture behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGLoadedTexture that has a ritual and that Python
  can call so far, 8 names in all: 'setFormatFromComponents',
  'scanForTransparency', 'load', 'loadQImage', 'loadCompressedImage',
  'loadHdrImage', 'loadTextureData', 'loadLightmapImage'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGLoadedTexture that Python can read are attributes, 11 in all: 'width',
  'height', 'depth', 'components', 'data', 'ownsData', 'textureFileData',
  'image', 'dataSizeInBytes', 'format', 'isSRGB'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLoadedTexture::~QSSGLoadedTexture()': the destructor: Python
    removes its C++ QSSGLoadedTexture by it, and has no other use for it.
  - Qt's 'writes the data member void * QSSGLoadedTexture::data': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGLoadedTexture is created at the first use, not by
    'QSSGLoadedTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGLoadedTexture back gives a copy the ritual made
    for Python, in a new cute QSSGLoadedTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, QSSGRenderTextureFormat)
  @overload(str, QSSGRenderTextureFormat, bool)
  def load(
      inPath: str,
      inFormat: QSSGRenderTextureFormat,
      inFlipY: bool = True,
  ) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture *QSSGLoadedTexture::load(const QString
    &inPath, const QSSGRenderTextureFormat &inFormat, bool inFlipY)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgloadedtexture.html#load

    Parameters
    ----------

    inPath : str
      Passed on as it is: a QString is made of it for the call.

    inFormat : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.

    inFlipY : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Optional[QSSGLoadedTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLoadedTexture *QSSGLoadedTexture::load(const QString &inPath,
    #      const QSSGRenderTextureFormat &inFormat, bool inFlipY)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGLoadedTexture4loadERK7QStringRK23QSSGRenderTextureF'
        'ormatb',
        inPath, CuteMixin._valueOf(inFormat), inFlipY,
    )
    return QSSGLoadedTexture._cuteAt(address)

  @staticmethod
  @overload(str, int)
  def loadQImage(
      inPath: str,
      flipVertical: int,
  ) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture *QSSGLoadedTexture::loadQImage(const
    QString &inPath, qint32 flipVertical)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgloadedtexture.html#loadQImage

    Parameters
    ----------

    inPath : str
      Passed on as it is: a QString is made of it for the call.

    flipVertical : int
      Passed on as it is.

    Returns
    -------

    Optional[QSSGLoadedTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLoadedTexture *QSSGLoadedTexture::loadQImage(const QString
    #      &inPath, qint32 flipVertical)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGLoadedTexture10loadQImageERK7QStringi',
        inPath, flipVertical,
    )
    return QSSGLoadedTexture._cuteAt(address)

  @staticmethod
  @overload(str)
  def loadCompressedImage(inPath: str) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture
    *QSSGLoadedTexture::loadCompressedImage(const QString &inPath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#loadCompressedImage

    Parameters
    ----------

    inPath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSSGLoadedTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLoadedTexture *QSSGLoadedTexture::loadCompressedImage(const
    #      QString &inPath)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGLoadedTexture19loadCompressedImageERK7QString',
        inPath,
    )
    return QSSGLoadedTexture._cuteAt(address)

  @staticmethod
  @overload(QIODevice, QSSGRenderTextureFormat)
  @overload(NoneType, QSSGRenderTextureFormat)
  def loadHdrImage(
      source: Optional[QIODevice],
      inFormat: QSSGRenderTextureFormat,
  ) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture *QSSGLoadedTexture::loadHdrImage(const
    QSharedPointer<QIODevice> &source, const QSSGRenderTextureFormat
    &inFormat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#loadHdrImage

    Parameters
    ----------

    source : Optional[QIODevice]
      Passed on as a QSharedPointer<QIODevice> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    inFormat : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.

    Returns
    -------

    Optional[QSSGLoadedTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLoadedTexture *QSSGLoadedTexture::loadHdrImage(const
    #      QSharedPointer<QIODevice> &source, const QSSGRenderTextureFormat
    #      &inFormat)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGLoadedTexture12loadHdrImageERK14QSharedPointerI9QIO'
        'DeviceERK23QSSGRenderTextureFormat',
        CuteMixin._sharedOf(source, 'QtQuick3DRuntimeRender',
        'QSSGLoadedTexture__qsp_QIODevice'), CuteMixin._valueOf(inFormat),
    )
    return QSSGLoadedTexture._cuteAt(address)

  @staticmethod
  @overload(QSSGRenderTextureData)
  @overload(NoneType)
  def loadTextureData(
      textureData: Optional[QSSGRenderTextureData],
  ) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture
    *QSSGLoadedTexture::loadTextureData(QSSGRenderTextureData *textureData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#loadTextureData

    Parameters
    ----------

    textureData : Optional[QSSGRenderTextureData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGLoadedTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLoadedTexture
    #      *QSSGLoadedTexture::loadTextureData(QSSGRenderTextureData
    #      *textureData)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGLoadedTexture15loadTextureDataEP21QSSGRenderTexture'
        'Data',
        CuteMixin._addressOf(textureData),
    )
    return QSSGLoadedTexture._cuteAt(address)

  @staticmethod
  @overload(str, QSSGRenderTextureFormat, str)
  def loadLightmapImage(
      inPath: str,
      inFormat: QSSGRenderTextureFormat,
      key: str,
  ) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture *QSSGLoadedTexture::loadLightmapImage(const
    QString &inPath, const QSSGRenderTextureFormat &inFormat, const QString
    &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#loadLightmapImage

    Parameters
    ----------

    inPath : str
      Passed on as it is: a QString is made of it for the call.

    inFormat : QSSGRenderTextureFormat
      Passed on as a value: Qt reads the C++ QSSGRenderTextureFormat, which
      stays Python's own.

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSSGLoadedTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLoadedTexture *QSSGLoadedTexture::loadLightmapImage(const QString
    #      &inPath, const QSSGRenderTextureFormat &inFormat, const QString
    #      &key)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGLoadedTexture17loadLightmapImageERK7QStringRK23QSSG'
        'RenderTextureFormatS2_',
        inPath, CuteMixin._valueOf(inFormat), key,
    )
    return QSSGLoadedTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLoadedTexture'

  #  Qt's '~QSSGLoadedTexture()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGLoadedTexture behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSSGLoadedTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLoadedTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  width = Field()
  height = Field()
  depth = Field()
  components = Field()
  data = Field()
  ownsData = Field()
  textureFileData = Field()
  image = Field()
  dataSizeInBytes = Field()
  format = Field()
  isSRGB = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'qint32 QSSGLoadedTexture::width'.
    """
    #  reads the data member qint32 QSSGLoadedTexture::width
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'qint32 QSSGLoadedTexture::height'.
    """
    #  reads the data member qint32 QSSGLoadedTexture::height
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture6height')

  @depth.GET
  def _getDepth(self) -> int:
    """
    Reads Qt's data member 'qint32 QSSGLoadedTexture::depth'.
    """
    #  reads the data member qint32 QSSGLoadedTexture::depth
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture5depth')

  @components.GET
  def _getComponents(self) -> int:
    """
    Reads Qt's data member 'qint32 QSSGLoadedTexture::components'.
    """
    #  reads the data member qint32 QSSGLoadedTexture::components
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture10components')

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QSSGLoadedTexture::data'.
    """
    #  reads the data member void * QSSGLoadedTexture::data
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture4data')

  @ownsData.GET
  def _getOwnsData(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLoadedTexture::ownsData'.
    """
    #  reads the data member bool QSSGLoadedTexture::ownsData
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture8ownsData')

  @textureFileData.GET
  def _getTextureFileData(self) -> QTextureFileData:
    """
    Reads Qt's data member 'QTextureFileData
    QSSGLoadedTexture::textureFileData' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGLoadedTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QTextureFileData
    #      QSSGLoadedTexture::textureFileData
    address = self.uglySide.call(
        'ritual_get_17QSSGLoadedTexture15textureFileData',
    )
    from ..QtGui import QTextureFileData
    return QTextureFileData._cuteInside(address, self)

  @image.GET
  def _getImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QSSGLoadedTexture::image' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGLoadedTexture. It keeps this object alive while it is
    held.
    """
    #  reads the data member QImage QSSGLoadedTexture::image
    address = self.uglySide.call('ritual_get_17QSSGLoadedTexture5image')
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @dataSizeInBytes.GET
  def _getDataSizeInBytes(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGLoadedTexture::dataSizeInBytes'.
    """
    #  reads the data member quint32 QSSGLoadedTexture::dataSizeInBytes
    return self.uglySide.call(
        'ritual_get_17QSSGLoadedTexture15dataSizeInBytes',
    )

  @format.GET
  def _getFormat(self) -> QSSGRenderTextureFormat:
    """
    Reads Qt's data member 'QSSGRenderTextureFormat
    QSSGLoadedTexture::format' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGLoadedTexture. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderTextureFormat
    #      QSSGLoadedTexture::format
    address = self.uglySide.call('ritual_get_17QSSGLoadedTexture6format')
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    return QSSGRenderTextureFormat._cuteInside(address, self)

  @isSRGB.GET
  def _getIsSRGB(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLoadedTexture::isSRGB'.
    """
    #  reads the data member bool QSSGLoadedTexture::isSRGB
    return self.uglySide.call('ritual_get_17QSSGLoadedTexture6isSRGB')

  def scanForTransparency(self) -> bool:
    """
    Calls Qt's 'bool QSSGLoadedTexture::scanForTransparency() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#scanForTransparency
    """
    #  bool QSSGLoadedTexture::scanForTransparency() const
    return self.uglySide.call(
        'ritual_ZNK17QSSGLoadedTexture19scanForTransparencyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSSGLoadedTexture::width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member qint32 QSSGLoadedTexture::width
    self.uglySide.call('ritual_set_17QSSGLoadedTexture5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSSGLoadedTexture::height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member qint32 QSSGLoadedTexture::height
    self.uglySide.call('ritual_set_17QSSGLoadedTexture6height', value)

  @depth.SET
  def _setDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSSGLoadedTexture::depth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depth', value, int)
    #  writes the data member qint32 QSSGLoadedTexture::depth
    self.uglySide.call('ritual_set_17QSSGLoadedTexture5depth', value)

  @components.SET
  def _setComponents(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSSGLoadedTexture::components'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('components', value, int)
    #  writes the data member qint32 QSSGLoadedTexture::components
    self.uglySide.call('ritual_set_17QSSGLoadedTexture10components', value)

  @ownsData.SET
  def _setOwnsData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLoadedTexture::ownsData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownsData', value, bool)
    #  writes the data member bool QSSGLoadedTexture::ownsData
    self.uglySide.call('ritual_set_17QSSGLoadedTexture8ownsData', value)

  @textureFileData.SET
  def _setTextureFileData(self, value: QTextureFileData) -> None:
    """
    Writes Qt's data member 'QTextureFileData
    QSSGLoadedTexture::textureFileData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QTextureFileData
    if not isinstance(value, QTextureFileData):
      raise TypeException('textureFileData', value, QTextureFileData)
    #  writes the data member QTextureFileData
    #      QSSGLoadedTexture::textureFileData
    self.uglySide.call(
        'ritual_set_17QSSGLoadedTexture15textureFileData',
        self._valueOf(value),
    )

  @image.SET
  def _setImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QSSGLoadedTexture::image'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('image', value, QImage)
    #  writes the data member QImage QSSGLoadedTexture::image
    self.uglySide.call(
        'ritual_set_17QSSGLoadedTexture5image', self._valueOf(value),
    )

  @dataSizeInBytes.SET
  def _setDataSizeInBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGLoadedTexture::dataSizeInBytes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataSizeInBytes', value, int)
    #  writes the data member quint32 QSSGLoadedTexture::dataSizeInBytes
    self.uglySide.call(
        'ritual_set_17QSSGLoadedTexture15dataSizeInBytes', value,
    )

  @format.SET
  def _setFormat(self, value: QSSGRenderTextureFormat) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureFormat
    QSSGLoadedTexture::format'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGRenderTextureFormat
    if not isinstance(value, QSSGRenderTextureFormat):
      raise TypeException('format', value, QSSGRenderTextureFormat)
    #  writes the data member QSSGRenderTextureFormat
    #      QSSGLoadedTexture::format
    self.uglySide.call(
        'ritual_set_17QSSGLoadedTexture6format', self._valueOf(value),
    )

  @isSRGB.SET
  def _setIsSRGB(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLoadedTexture::isSRGB'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSRGB', value, bool)
    #  writes the data member bool QSSGLoadedTexture::isSRGB
    self.uglySide.call('ritual_set_17QSSGLoadedTexture6isSRGB', value)

  def setFormatFromComponents(self) -> None:
    """
    Calls Qt's 'void QSSGLoadedTexture::setFormatFromComponents()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#setFormatFromComponents
    """
    #  void QSSGLoadedTexture::setFormatFromComponents()
    self.uglySide.call(
        'ritual_ZN17QSSGLoadedTexture23setFormatFromComponentsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLoadedTexture:
    """
    Gives a new QSSGLoadedTexture made by Qt's copy constructor: a C++
    QSSGLoadedTexture of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGLoadedTexture(self)

  def __deepcopy__(self, memo: dict) -> QSSGLoadedTexture:
    """As '__copy__': C++ copies a QSSGLoadedTexture whole."""
    return QSSGLoadedTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGLoadedTexture::QSSGLoadedTexture()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#QSSGLoadedTexture
    """
    #  QSSGLoadedTexture::QSSGLoadedTexture()
    self._noteCreation(QSSGLoadedTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGLoadedTextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGLoadedTexture) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLoadedTexture::QSSGLoadedTexture(const QSSGLoadedTexture &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgloadedtexture.html#QSSGLoadedTexture

    Parameters
    ----------

    other : QSSGLoadedTexture
      Passed on as a value: Qt reads the C++ QSSGLoadedTexture, which stays
      Python's own.
    """
    #  QSSGLoadedTexture::QSSGLoadedTexture(const QSSGLoadedTexture &other)
    self._noteCreation(QSSGLoadedTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGLoadedTextureC1ERKS_',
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
