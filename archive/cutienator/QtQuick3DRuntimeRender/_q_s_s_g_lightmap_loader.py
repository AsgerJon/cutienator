"""
QSSGLightmapLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapio_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLightmapLoader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap
from . import QSSGLightmapIODataTag

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QIODevice, QVariant
  from ..QtQuick3DUtils import QSSGRenderTextureFormat
  from . import QSSGLoadedTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QSSGRenderTextureFormat = WAIT['QSSGRenderTextureFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGLightmapLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapLoader: a plain Python object standing in
  front of one C++ QSSGLightmapLoader.

  What exists
  -----------

  Every function of Qt's QSSGLightmapLoader that has a ritual and that Python
  can call so far, 6 names in all: 'open', 'readF32Image', 'readU32Image',
  'readData', 'readMap', 'createTexture'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSSGLightmapLoader that
  Python can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLightmapLoader::~QSSGLightmapLoader()': the destructor: Python
    never removes a C++ QSSGLightmapLoader.
  - Qt's 'QList<std::pair<QString, QSSGLightmapIODataTag>>
    QSSGLightmapLoader::getKeys() const': gives a type Python has no way to
    take yet.
  - Qt's 'writes the data member struct QSSGLightmapIOPrivate *
    QSSGLightmapLoader::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGLightmapLoader is created at the first use, not by
    'QSSGLightmapLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGLightmapLoader.
  - Each name of Qt's QSSGLightmapLoader that has no cute function yet,
    'getKeys', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QIODevice)
  @overload(NoneType)
  def open(stream: Optional[QIODevice]) -> Optional[QSSGLightmapLoader]:
    """
    Calls Qt's 'QSharedPointer<QSSGLightmapLoader>
    QSSGLightmapLoader::open(const QSharedPointer<QIODevice> &stream)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmaploader.html#open

    Parameters
    ----------

    stream : Optional[QIODevice]
      Passed on as a QSharedPointer<QIODevice> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    Returns
    -------

    Optional[QSSGLightmapLoader]
      The cute object the QSharedPointer<QSSGLightmapLoader> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QSSGLightmapLoader> QSSGLightmapLoader::open(const
    #      QSharedPointer<QIODevice> &stream)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGLightmapLoader4openERK14QSharedPointerI9QIODeviceE',
        CuteMixin._sharedOf(stream, 'QtQuick3DRuntimeRender',
        'QSSGLightmapLoader__qsp_QIODevice'),
    )
    return QSSGLightmapLoader._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLightmapLoader__qsp_QSSGLightmapLoader')

  @staticmethod
  @overload(str)
  def open(path: str) -> Optional[QSSGLightmapLoader]:
    """
    Calls Qt's 'QSharedPointer<QSSGLightmapLoader>
    QSSGLightmapLoader::open(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmaploader.html#open

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QSSGLightmapLoader]
      The cute object the QSharedPointer<QSSGLightmapLoader> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QSSGLightmapLoader> QSSGLightmapLoader::open(const
    #      QString &path)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGLightmapLoader4openERK7QString',
        path,
    )
    return QSSGLightmapLoader._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGLightmapLoader__qsp_QSSGLightmapLoader')

  @staticmethod
  @overload(QIODevice, QSSGRenderTextureFormat, str)
  @overload(NoneType, QSSGRenderTextureFormat, str)
  def createTexture(
      stream: Optional[QIODevice],
      format: QSSGRenderTextureFormat,
      key: str,
  ) -> Optional[QSSGLoadedTexture]:
    """
    Calls Qt's 'QSSGLoadedTexture
    *QSSGLightmapLoader::createTexture(QSharedPointer<QIODevice> stream,
    const QSSGRenderTextureFormat &format, const QString &key)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmaploader.html#createTexture

    Parameters
    ----------

    stream : Optional[QIODevice]
      Passed on as a QSharedPointer<QIODevice> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    format : QSSGRenderTextureFormat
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
    #  QSSGLoadedTexture
    #      *QSSGLightmapLoader::createTexture(QSharedPointer<QIODevice>
    #      stream, const QSSGRenderTextureFormat &format, const QString &key)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN18QSSGLightmapLoader13createTextureE14QSharedPointerI9QIO'
        'DeviceERK23QSSGRenderTextureFormatRK7QString',
        CuteMixin._sharedOf(stream, 'QtQuick3DRuntimeRender',
        'QSSGLightmapLoader__qsp_QIODevice'), CuteMixin._valueOf(format),
        key,
    )
    from . import QSSGLoadedTexture
    return QSSGLoadedTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapLoader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLightmapLoader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct QSSGLightmapIOPrivate *
    QSSGLightmapLoader::d'.
    """
    #  reads the data member struct QSSGLightmapIOPrivate *
    #      QSSGLightmapLoader::d
    return self.uglySide.call('ritual_get_18QSSGLightmapLoader1d')

  @overload(str, QSSGLightmapIODataTag)
  def readF32Image(self, key: str, tag: QSSGLightmapIODataTag) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGLightmapLoader::readF32Image(const QString
    &key, QSSGLightmapIODataTag tag) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmaploader.html#readF32Image

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGLightmapLoader::readF32Image(const QString &key,
    #      QSSGLightmapIODataTag tag) const
    address = self.uglySide.call(
        'ritual_ZNK18QSSGLightmapLoader12readF32ImageERK7QString21QSSGLight'
        'mapIODataTag',
        key, tag.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(str, QSSGLightmapIODataTag)
  def readU32Image(self, key: str, tag: QSSGLightmapIODataTag) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGLightmapLoader::readU32Image(const QString
    &key, QSSGLightmapIODataTag tag) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmaploader.html#readU32Image

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGLightmapLoader::readU32Image(const QString &key,
    #      QSSGLightmapIODataTag tag) const
    address = self.uglySide.call(
        'ritual_ZNK18QSSGLightmapLoader12readU32ImageERK7QString21QSSGLight'
        'mapIODataTag',
        key, tag.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(str, QSSGLightmapIODataTag)
  def readData(self, key: str, tag: QSSGLightmapIODataTag) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGLightmapLoader::readData(const QString &key,
    QSSGLightmapIODataTag tag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmaploader.html#readData

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGLightmapLoader::readData(const QString &key,
    #      QSSGLightmapIODataTag tag) const
    address = self.uglySide.call(
        'ritual_ZNK18QSSGLightmapLoader8readDataERK7QString21QSSGLightmapIO'
        'DataTag',
        key, tag.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(str, QSSGLightmapIODataTag)
  def readMap(
      self,
      key: str,
      tag: QSSGLightmapIODataTag,
  ) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QSSGLightmapLoader::readMap(const QString &key,
    QSSGLightmapIODataTag tag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmaploader.html#readMap

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    tag : QSSGLightmapIODataTag
      Passed on as its number.

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QSSGLightmapLoader::readMap(const QString &key,
    #      QSSGLightmapIODataTag tag) const
    address = self.uglySide.call(
        'ritual_ZNK18QSSGLightmapLoader7readMapERK7QString21QSSGLightmapIOD'
        'ataTag',
        key, tag.value,
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapLoader::QSSGLightmapLoader()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmaploader.html#QSSGLightmapLoader
    """
    #  QSSGLightmapLoader::QSSGLightmapLoader()
    self._noteCreation(QSSGLightmapLoader, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN18QSSGLightmapLoaderC1Ev',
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

  @staticmethod
  def getKeys(*__, **_) -> Never:
    """
    Qt's 'QList<std::pair<QString, QSSGLightmapIODataTag>>
    QSSGLightmapLoader::getKeys() const': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QSSGLightmapLoader.getKeys' has no cute function yet. Qt's "
        "'QList<std::pair<QString, QSSGLightmapIODataTag>> "
        "QSSGLightmapLoader::getKeys() const': gives a type Python has no "
        "way to take yet.")
