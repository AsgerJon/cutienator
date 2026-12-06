"""
QQuick3DRuntimeLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qquick3druntimeloader_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DRuntimeLoader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QMimeType, QUrl
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from ..QtQuick3D import QQuick3DBounds3, QQuick3DInstancing, QQuick3DNode
  from ..QtQuick3D import QQuick3DObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DInstancing = WAIT['QQuick3DInstancing']
  QQuick3DNode = WAIT['QQuick3DNode']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DRuntimeLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DRuntimeLoader: a plain Python object standing
  in front of one C++ QQuick3DRuntimeLoader.

  What exists
  -----------

  Every function of Qt's QQuick3DRuntimeLoader that has a ritual and that
  Python can call so far, 23 names in all: 'metaObject', 'tr', 'source',
  'setSource', 'componentComplete', 'supportedExtensions',
  'supportedMimeTypes', 'status', 'errorString', 'bounds', 'instancing',
  'setInstancing', 'query', 'queryAll', 'sourceChanged', 'statusChanged',
  'errorStringChanged', 'boundsChanged', 'instancingChanged',
  'updateSpatialNode', 'calculateBounds', 'loadSource', 'updateModels'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DRuntimeLoader that Python can read are attributes, 10 in all:
  'm_root', 'm_imported', 'm_assetId', 'm_source', 'm_status',
  'm_errorString', 'm_boundsDirty', 'm_bounds', 'm_instancing',
  'm_instancingChanged'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DRuntimeLoader::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DRuntimeLoader::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QPointer<QQuick3DNode>
    QQuick3DRuntimeLoader::m_root': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QQuick3DNode>
    QQuick3DRuntimeLoader::m_imported': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DRuntimeLoader is created at the first use, not by
    'QQuick3DRuntimeLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DRuntimeLoader.
  - Qt tells when it has removed the C++ QQuick3DRuntimeLoader. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DRuntimeLoader, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QueryFilter(CuteNum, scoped=True):
    """
    The enum 'QQuick3DRuntimeLoader::QueryFilter' of Qt, with the 6 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Textures = Kee[int](0)
    Materials = Kee[int](1)
    Nodes = Kee[int](2)
    Cameras = Kee[int](3)
    Lights = Kee[int](4)
    Models = Kee[int](5)

  class Status(CuteNum, scoped=True):
    """
    The enum 'QQuick3DRuntimeLoader::Status' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Empty = Kee[int](0)
    Success = Kee[int](1)
    Error = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DRuntimeLoader::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3druntimeloader.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DRuntimeLoader::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN21QQuick3DRuntimeLoader2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def supportedExtensions() -> QStringList:
    """
    Calls Qt's 'QStringList QQuick3DRuntimeLoader::supportedExtensions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#supportedExtensions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuick3DRuntimeLoader::supportedExtensions()
    address = Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN21QQuick3DRuntimeLoader19supportedExtensionsEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  def supportedMimeTypes() -> QList[QMimeType]:
    """
    Calls Qt's 'QList<QMimeType>
    QQuick3DRuntimeLoader::supportedMimeTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#supportedMimeTypes

    Returns
    -------

    QList[QMimeType]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QMimeType> QQuick3DRuntimeLoader::supportedMimeTypes()
    address = Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN21QQuick3DRuntimeLoader18supportedMimeTypesEv',
    )
    from ..QtCore import QMimeType
    return QList[QMimeType]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DRuntimeLoader'
  #  The signals Qt declares in QQuick3DRuntimeLoader, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'sourceChanged', 'statusChanged', 'errorStringChanged',
      'boundsChanged', 'instancingChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DRuntimeLoader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_root = Field()
  m_imported = Field()
  m_assetId = Field()
  m_source = Field()
  m_status = Field()
  m_errorString = Field()
  m_boundsDirty = Field()
  m_bounds = Field()
  m_instancing = Field()
  m_instancingChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_root.GET
  def _getM_root(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QPointer<QQuick3DNode>
    QQuick3DRuntimeLoader::m_root'.
    """
    #  reads the data member QPointer<QQuick3DNode>
    #      QQuick3DRuntimeLoader::m_root
    address = self.uglySide.call('ritual_get_21QQuick3DRuntimeLoader6m_root')
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_imported.GET
  def _getM_imported(self) -> Optional[QQuick3DNode]:
    """
    Reads Qt's data member 'QPointer<QQuick3DNode>
    QQuick3DRuntimeLoader::m_imported'.
    """
    #  reads the data member QPointer<QQuick3DNode>
    #      QQuick3DRuntimeLoader::m_imported
    address = self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader10m_imported',
    )
    from ..QtQuick3D import QQuick3DNode
    return QQuick3DNode._cuteAt(address)

  @m_assetId.GET
  def _getM_assetId(self) -> str:
    """
    Reads Qt's data member 'QString QQuick3DRuntimeLoader::m_assetId'.
    """
    #  reads the data member QString QQuick3DRuntimeLoader::m_assetId
    return self.uglySide.call('ritual_get_21QQuick3DRuntimeLoader9m_assetId')

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuick3DRuntimeLoader::m_source' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DRuntimeLoader. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QQuick3DRuntimeLoader::m_source
    address = self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'QQuick3DRuntimeLoader::Status
    QQuick3DRuntimeLoader::m_status'.
    """
    #  reads the data member Status QQuick3DRuntimeLoader::m_status
    return QQuick3DRuntimeLoader.Status(self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader8m_status',
    ))

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QQuick3DRuntimeLoader::m_errorString'.
    """
    #  reads the data member QString QQuick3DRuntimeLoader::m_errorString
    return self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader13m_errorString',
    )

  @m_boundsDirty.GET
  def _getM_boundsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DRuntimeLoader::m_boundsDirty'.
    """
    #  reads the data member bool QQuick3DRuntimeLoader::m_boundsDirty
    return self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader13m_boundsDirty',
    )

  @m_bounds.GET
  def _getM_bounds(self) -> QQuick3DBounds3:
    """
    Reads Qt's data member 'QQuick3DBounds3 QQuick3DRuntimeLoader::m_bounds'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DRuntimeLoader. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuick3DBounds3 QQuick3DRuntimeLoader::m_bounds
    address = self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader8m_bounds',
    )
    from ..QtQuick3D import QQuick3DBounds3
    return QQuick3DBounds3._cuteInside(address, self)

  @m_instancing.GET
  def _getM_instancing(self) -> Optional[QQuick3DInstancing]:
    """
    Reads Qt's data member 'QQuick3DInstancing *
    QQuick3DRuntimeLoader::m_instancing'.
    """
    #  reads the data member QQuick3DInstancing *
    #      QQuick3DRuntimeLoader::m_instancing
    address = self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader12m_instancing',
    )
    from ..QtQuick3D import QQuick3DInstancing
    return QQuick3DInstancing._cuteAt(address)

  @m_instancingChanged.GET
  def _getM_instancingChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DRuntimeLoader::m_instancingChanged'.
    """
    #  reads the data member bool QQuick3DRuntimeLoader::m_instancingChanged
    return self.uglySide.call(
        'ritual_get_21QQuick3DRuntimeLoader19m_instancingChanged',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DRuntimeLoader::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DRuntimeLoader::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuick3DRuntimeLoader::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3druntimeloader.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuick3DRuntimeLoader::source() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader6sourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def status(self) -> Status:
    """
    Calls Qt's 'Status QQuick3DRuntimeLoader::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3druntimeloader.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QQuick3DRuntimeLoader::status() const
    return QQuick3DRuntimeLoader.Status(self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader6statusEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QQuick3DRuntimeLoader::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DRuntimeLoader::errorString() const
    return self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader11errorStringEv',
    )

  def bounds(self) -> QQuick3DBounds3:
    """
    Calls Qt's 'const QQuick3DBounds3 &QQuick3DRuntimeLoader::bounds()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3druntimeloader.html#bounds

    Returns
    -------

    QQuick3DBounds3
      A new cute QQuick3DBounds3 around the copy Qt gave back. Python owns
      it.
    """
    #  const QQuick3DBounds3 &QQuick3DRuntimeLoader::bounds() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader6boundsEv',
    )
    from ..QtQuick3D import QQuick3DBounds3
    return QQuick3DBounds3._cuteOwning(address)

  def instancing(self) -> Optional[QQuick3DInstancing]:
    """
    Calls Qt's 'QQuick3DInstancing *QQuick3DRuntimeLoader::instancing()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#instancing

    Returns
    -------

    Optional[QQuick3DInstancing]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DInstancing *QQuick3DRuntimeLoader::instancing() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader10instancingEv',
    )
    from ..QtQuick3D import QQuick3DInstancing
    return QQuick3DInstancing._cuteAt(address)

  @overload(str)
  def query(self, name: str) -> Optional[QQuick3DObject]:
    """
    Calls Qt's 'QQuick3DObject *QQuick3DRuntimeLoader::query(const QString
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3druntimeloader.html#query

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QQuick3DObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DObject *QQuick3DRuntimeLoader::query(const QString &name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader5queryERK7QString', name,
    )
    from ..QtQuick3D import QQuick3DObject
    return QQuick3DObject._cuteAt(address)

  @overload(QueryFilter)
  def queryAll(self, filter: QueryFilter) -> QList[QQuick3DObject]:
    """
    Calls Qt's 'QList<QQuick3DObject *>
    QQuick3DRuntimeLoader::queryAll(QueryFilter filter) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#queryAll

    Parameters
    ----------

    filter : QueryFilter
      Passed on as its number.

    Returns
    -------

    QList[QQuick3DObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuick3DObject *> QQuick3DRuntimeLoader::queryAll(QueryFilter
    #      filter) const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DRuntimeLoader8queryAllENS_11QueryFilterE',
        filter.value,
    )
    from ..QtQuick3D import QQuick3DObject
    return QList[QQuick3DObject]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_assetId.SET
  def _setM_assetId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuick3DRuntimeLoader::m_assetId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_assetId', value, str)
    #  writes the data member QString QQuick3DRuntimeLoader::m_assetId
    self.uglySide.call('ritual_set_21QQuick3DRuntimeLoader9m_assetId', value)

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuick3DRuntimeLoader::m_source'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQuick3DRuntimeLoader::m_source
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader8m_source', self._valueOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'QQuick3DRuntimeLoader::Status
    QQuick3DRuntimeLoader::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DRuntimeLoader.Status):
      raise TypeException('m_status', value, QQuick3DRuntimeLoader.Status)
    #  writes the data member Status QQuick3DRuntimeLoader::m_status
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader8m_status', value.value,
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuick3DRuntimeLoader::m_errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QQuick3DRuntimeLoader::m_errorString
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader13m_errorString', value,
    )

  @m_boundsDirty.SET
  def _setM_boundsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DRuntimeLoader::m_boundsDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_boundsDirty', value, bool)
    #  writes the data member bool QQuick3DRuntimeLoader::m_boundsDirty
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader13m_boundsDirty', value,
    )

  @m_bounds.SET
  def _setM_bounds(self, value: QQuick3DBounds3) -> None:
    """
    Writes Qt's data member 'QQuick3DBounds3
    QQuick3DRuntimeLoader::m_bounds'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DBounds3
    if not isinstance(value, QQuick3DBounds3):
      raise TypeException('m_bounds', value, QQuick3DBounds3)
    #  writes the data member QQuick3DBounds3 QQuick3DRuntimeLoader::m_bounds
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader8m_bounds', self._valueOf(value),
    )

  @m_instancing.SET
  def _setM_instancing(self, value: QQuick3DInstancing) -> None:
    """
    Writes Qt's data member 'QQuick3DInstancing *
    QQuick3DRuntimeLoader::m_instancing'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DInstancing
    if not isinstance(value, (QQuick3DInstancing, NoneType)):
      raise TypeException(
          'm_instancing', value, QQuick3DInstancing, NoneType)
    #  writes the data member QQuick3DInstancing *
    #      QQuick3DRuntimeLoader::m_instancing
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader12m_instancing',
        self._addressOf(value),
    )

  @m_instancingChanged.SET
  def _setM_instancingChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DRuntimeLoader::m_instancingChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_instancingChanged', value, bool)
    #  writes the data member bool QQuick3DRuntimeLoader::m_instancingChanged
    self.uglySide.call(
        'ritual_set_21QQuick3DRuntimeLoader19m_instancingChanged', value,
    )

  @overload(QUrl)
  def setSource(self, newSource: QUrl) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::setSource(const QUrl
    &newSource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#setSource

    Parameters
    ----------

    newSource : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuick3DRuntimeLoader::setSource(const QUrl &newSource)
    self.uglySide.call(
        'ritual_ZN21QQuick3DRuntimeLoader9setSourceERK4QUrl',
        self._valueOf(newSource),
    )

  @overload(QQuick3DInstancing)
  @overload(NoneType)
  def setInstancing(
      self,
      newInstancing: Optional[QQuick3DInstancing],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::setInstancing(QQuick3DInstancing
    *newInstancing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#setInstancing

    Parameters
    ----------

    newInstancing : Optional[QQuick3DInstancing]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DRuntimeLoader::setInstancing(QQuick3DInstancing
    #      *newInstancing)
    self.uglySide.call(
        'ritual_ZN21QQuick3DRuntimeLoader13setInstancingEP18QQuick3DInstanc'
        'ing',
        self._addressOf(newInstancing),
    )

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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRuntimeLoader::QQuick3DRuntimeLoader(QQuick3DNode *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#QQuick3DRuntimeLoader

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DRuntimeLoader::QQuick3DRuntimeLoader(QQuick3DNode *parent)
    self._noteCreation(QQuick3DRuntimeLoader, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN21QQuick3DRuntimeLoaderC1EP12QQuick3DNode',
        self._addressOf(parent),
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

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#componentComplete
    """
    #  void QQuick3DRuntimeLoader::componentComplete()
    ritual = 'ritual_ZN21QQuick3DRuntimeLoader17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuick3DRuntimeLoader17componentCompleteEv'
    self.uglySide.call(ritual)

  def sourceChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::sourceChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#sourceChanged
    """
    #  void QQuick3DRuntimeLoader::sourceChanged()
    self.uglySide.call('ritual_ZN21QQuick3DRuntimeLoader13sourceChangedEv')

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::statusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#statusChanged
    """
    #  void QQuick3DRuntimeLoader::statusChanged()
    self.uglySide.call('ritual_ZN21QQuick3DRuntimeLoader13statusChangedEv')

  def errorStringChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::errorStringChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#errorStringChanged
    """
    #  void QQuick3DRuntimeLoader::errorStringChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DRuntimeLoader18errorStringChangedEv',
    )

  def boundsChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::boundsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#boundsChanged
    """
    #  void QQuick3DRuntimeLoader::boundsChanged()
    self.uglySide.call('ritual_ZN21QQuick3DRuntimeLoader13boundsChangedEv')

  def instancingChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::instancingChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#instancingChanged
    """
    #  void QQuick3DRuntimeLoader::instancingChanged()
    self.uglySide.call(
        'ritual_ZN21QQuick3DRuntimeLoader17instancingChangedEv',
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DRuntimeLoader::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#updateSpatialNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject
    #      *QQuick3DRuntimeLoader::updateSpatialNode(QSSGRenderGraphObject
    #      *node)
    ritual = (
        'ritual_ZN21QQuick3DRuntimeLoader17updateSpatialNodeEP21QSSGRenderG'
        'raphObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuick3DRuntimeLoader17updateSpatialNodeEP21QSSGR'
          'enderGraphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def calculateBounds(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::calculateBounds()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#calculateBounds
    """
    #  void QQuick3DRuntimeLoader::calculateBounds()
    self.uglySide.call('ritual_ZN21QQuick3DRuntimeLoader15calculateBoundsEv')

  def loadSource(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::loadSource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#loadSource
    """
    #  void QQuick3DRuntimeLoader::loadSource()
    self.uglySide.call('ritual_ZN21QQuick3DRuntimeLoader10loadSourceEv')

  def updateModels(self) -> None:
    """
    Calls Qt's 'void QQuick3DRuntimeLoader::updateModels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3druntimeloader.html#updateModels
    """
    #  void QQuick3DRuntimeLoader::updateModels()
    self.uglySide.call('ritual_ZN21QQuick3DRuntimeLoader12updateModelsEv')
