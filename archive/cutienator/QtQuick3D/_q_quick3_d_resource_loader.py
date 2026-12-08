"""
QQuick3DResourceLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dresourceloader_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DResourceLoader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QUrl
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from . import QQuick3DGeometry, QQuick3DSceneManager, QQuick3DTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DGeometry = WAIT['QQuick3DGeometry']
  QQuick3DSceneManager = WAIT['QQuick3DSceneManager']
  QQuick3DTexture = WAIT['QQuick3DTexture']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DResourceLoader(QQuick3DObject):
  """
  The cute side of Qt's QQuick3DResourceLoader: a plain Python object
  standing in front of one C++ QQuick3DResourceLoader.

  It is built on the cute 'QQuick3DObject', as Qt's QQuick3DResourceLoader is
  built on Qt's QQuick3DObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DResourceLoader that has a ritual and that
  Python can call so far, 20 names in all: 'metaObject', 'tr', 'meshSources',
  'setMeshSources', 'meshSourcesChanged', 'onGeometryDestroyed',
  'onTextureDestroyed', 'updateSpatialNode', 'markAllDirty', 'itemChange',
  'qmlAppendGeometry', 'qmlGeometryAt', 'qmlGeometriesCount',
  'qmlClearGeometries', 'qmlAppendTexture', 'qmlTextureAt',
  'qmlTexturesCount', 'qmlClearTextures', 'markDirty', 'updateSceneManager'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQuick3DResourceLoader that Python can read are attributes, 4 in all:
  'm_dirtyAttributes', 'm_meshSources', 'm_geometries', 'm_textures'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DResourceLoader::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DResourceLoader::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlListProperty<QQuick3DGeometry>
    QQuick3DResourceLoader::geometries()': gives a type Python has no way to
    take yet.
  - Qt's 'QQmlListProperty<QQuick3DTexture>
    QQuick3DResourceLoader::textures()': gives a type Python has no way to
    take yet.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DResourceLoader is created at the first use, not by
    'QQuick3DResourceLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DResourceLoader.
  - Qt tells when it has removed the C++ QQuick3DResourceLoader. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuick3DResourceLoader that has no cute function yet,
    'geometries', 'textures', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuick3DResourceLoader, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ResourceLoaderDirtyType(CuteNum):
    """
    The enum 'QQuick3DResourceLoader::ResourceLoaderDirtyType' of Qt, with
    the 3 names Qt gives in it.
    """

    MeshesDirty = Kee[int](1)
    TexturesDirty = Kee[int](2)
    GeometriesDirty = Kee[int](4)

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
    Calls Qt's 'QString QQuick3DResourceLoader::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dresourceloader.html#tr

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
    #  QString QQuick3DResourceLoader::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN22QQuick3DResourceLoader2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QQuick3DGeometry)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DGeometry)
  @overload(NoneType, NoneType)
  def qmlAppendGeometry(
      list: Optional[int],
      geometry: Optional[QQuick3DGeometry],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::qmlAppendGeometry(
    QQmlListProperty<QQuick3DGeometry> *list, QQuick3DGeometry *geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlAppendGeometry

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DGeometry>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    geometry : Optional[QQuick3DGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DResourceLoader::qmlAppendGeometry(
    #      QQmlListProperty<QQuick3DGeometry> *list, QQuick3DGeometry
    #      *geometry)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader17qmlAppendGeometryEP16QQmlListPr'
        'opertyI16QQuick3DGeometryEPS1_',
        list, CuteMixin._addressOf(geometry),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlGeometryAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DGeometry]:
    """
    Calls Qt's 'QQuick3DGeometry
    *QQuick3DResourceLoader::qmlGeometryAt(QQmlListProperty<QQuick3DGeometry>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlGeometryAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DGeometry>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DGeometry *QQuick3DResourceLoader::qmlGeometryAt(
    #      QQmlListProperty<QQuick3DGeometry> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader13qmlGeometryAtEP16QQmlListProper'
        'tyI16QQuick3DGeometryEx',
        list, index,
    )
    from . import QQuick3DGeometry
    return QQuick3DGeometry._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlGeometriesCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DResourceLoader::qmlGeometriesCount(
    QQmlListProperty<QQuick3DGeometry> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlGeometriesCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DGeometry>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DResourceLoader::qmlGeometriesCount(
    #      QQmlListProperty<QQuick3DGeometry> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader18qmlGeometriesCountEP16QQmlListP'
        'ropertyI16QQuick3DGeometryE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearGeometries(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::qmlClearGeometries(
    QQmlListProperty<QQuick3DGeometry> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlClearGeometries

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DGeometry>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DResourceLoader::qmlClearGeometries(
    #      QQmlListProperty<QQuick3DGeometry> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader18qmlClearGeometriesEP16QQmlListP'
        'ropertyI16QQuick3DGeometryE',
        list,
    )

  @staticmethod
  @overload(int, QQuick3DTexture)
  @overload(int, NoneType)
  @overload(NoneType, QQuick3DTexture)
  @overload(NoneType, NoneType)
  def qmlAppendTexture(
      list: Optional[int],
      texture: Optional[QQuick3DTexture],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::qmlAppendTexture(
    QQmlListProperty<QQuick3DTexture> *list, QQuick3DTexture *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlAppendTexture

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DTexture>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    texture : Optional[QQuick3DTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DResourceLoader::qmlAppendTexture(
    #      QQmlListProperty<QQuick3DTexture> *list, QQuick3DTexture *texture)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader16qmlAppendTextureEP16QQmlListPro'
        'pertyI15QQuick3DTextureEPS1_',
        list, CuteMixin._addressOf(texture),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def qmlTextureAt(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuick3DTexture]:
    """
    Calls Qt's 'QQuick3DTexture
    *QQuick3DResourceLoader::qmlTextureAt(QQmlListProperty<QQuick3DTexture>
    *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlTextureAt

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DTexture>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuick3DTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DTexture *QQuick3DResourceLoader::qmlTextureAt(
    #      QQmlListProperty<QQuick3DTexture> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader12qmlTextureAtEP16QQmlListPropert'
        'yI15QQuick3DTextureEx',
        list, index,
    )
    from . import QQuick3DTexture
    return QQuick3DTexture._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlTexturesCount(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuick3DResourceLoader::qmlTexturesCount(
    QQmlListProperty<QQuick3DTexture> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlTexturesCount

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DTexture>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuick3DResourceLoader::qmlTexturesCount(
    #      QQmlListProperty<QQuick3DTexture> *list)
    return Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader16qmlTexturesCountEP16QQmlListPro'
        'pertyI15QQuick3DTextureE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def qmlClearTextures(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::qmlClearTextures(
    QQmlListProperty<QQuick3DTexture> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#qmlClearTextures

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuick3DTexture>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuick3DResourceLoader::qmlClearTextures(
    #      QQmlListProperty<QQuick3DTexture> *list)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN22QQuick3DResourceLoader16qmlClearTexturesEP16QQmlListPro'
        'pertyI15QQuick3DTextureE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DResourceLoader'
  #  The signals Qt declares in QQuick3DResourceLoader, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('meshSourcesChanged',)

  #  What C++ makes a QQuick3DResourceLoader of, unasked, where a
  #  QQuick3DResourceLoader is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuick3DResourceLoader is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuick3DObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DResourceLoader, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dirtyAttributes = Field()
  m_meshSources = Field()
  m_geometries = Field()
  m_textures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyAttributes.GET
  def _getM_dirtyAttributes(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuick3DResourceLoader::m_dirtyAttributes'.
    """
    #  reads the data member quint32
    #      QQuick3DResourceLoader::m_dirtyAttributes
    return self.uglySide.call(
        'ritual_get_22QQuick3DResourceLoader17m_dirtyAttributes',
    )

  @m_meshSources.GET
  def _getM_meshSources(self) -> QList[QUrl]:
    """
    Reads Qt's data member 'QList<QUrl>
    QQuick3DResourceLoader::m_meshSources' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DResourceLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QUrl>
    #      QQuick3DResourceLoader::m_meshSources
    address = self.uglySide.call(
        'ritual_get_22QQuick3DResourceLoader13m_meshSources',
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteInside(address, self)

  @m_geometries.GET
  def _getM_geometries(self) -> QList[QQuick3DGeometry]:
    """
    Reads Qt's data member 'QList<QQuick3DGeometry *>
    QQuick3DResourceLoader::m_geometries' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DResourceLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DGeometry *>
    #      QQuick3DResourceLoader::m_geometries
    address = self.uglySide.call(
        'ritual_get_22QQuick3DResourceLoader12m_geometries',
    )
    from . import QQuick3DGeometry
    return QList[QQuick3DGeometry]._cuteInside(address, self)

  @m_textures.GET
  def _getM_textures(self) -> QList[QQuick3DTexture]:
    """
    Reads Qt's data member 'QList<QQuick3DTexture *>
    QQuick3DResourceLoader::m_textures' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuick3DResourceLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuick3DTexture *>
    #      QQuick3DResourceLoader::m_textures
    address = self.uglySide.call(
        'ritual_get_22QQuick3DResourceLoader10m_textures',
    )
    from . import QQuick3DTexture
    return QList[QQuick3DTexture]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DResourceLoader::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DResourceLoader::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuick3DResourceLoader10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def meshSources(self) -> QList[QUrl]:
    """
    Calls Qt's 'const QList<QUrl> &QQuick3DResourceLoader::meshSources()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#meshSources

    Returns
    -------

    QList[QUrl]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QUrl> &QQuick3DResourceLoader::meshSources() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuick3DResourceLoader11meshSourcesEv',
    )
    from ..QtCore import QUrl
    return QList[QUrl]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyAttributes.SET
  def _setM_dirtyAttributes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuick3DResourceLoader::m_dirtyAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyAttributes', value, int)
    #  writes the data member quint32
    #      QQuick3DResourceLoader::m_dirtyAttributes
    self.uglySide.call(
        'ritual_set_22QQuick3DResourceLoader17m_dirtyAttributes', value,
    )

  @m_meshSources.SET
  def _setM_meshSources(self, value: QList[QUrl]) -> None:
    """
    Writes Qt's data member 'QList<QUrl>
    QQuick3DResourceLoader::m_meshSources'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if isinstance(value, (list, tuple)):
      value = QList[QUrl](value)
    if not isinstance(value, QList[QUrl]):
      raise TypeException('m_meshSources', value, QList[QUrl])
    #  writes the data member QList<QUrl>
    #      QQuick3DResourceLoader::m_meshSources
    self.uglySide.call(
        'ritual_set_22QQuick3DResourceLoader13m_meshSources',
        self._valueOf(value),
    )

  @m_geometries.SET
  def _setM_geometries(self, value: QList[QQuick3DGeometry]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DGeometry *>
    QQuick3DResourceLoader::m_geometries'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DGeometry
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DGeometry](value)
    if not isinstance(value, QList[QQuick3DGeometry]):
      raise TypeException('m_geometries', value, QList[QQuick3DGeometry])
    #  writes the data member QList<QQuick3DGeometry *>
    #      QQuick3DResourceLoader::m_geometries
    self.uglySide.call(
        'ritual_set_22QQuick3DResourceLoader12m_geometries',
        self._valueOf(value),
    )

  @m_textures.SET
  def _setM_textures(self, value: QList[QQuick3DTexture]) -> None:
    """
    Writes Qt's data member 'QList<QQuick3DTexture *>
    QQuick3DResourceLoader::m_textures'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuick3DTexture
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DTexture](value)
    if not isinstance(value, QList[QQuick3DTexture]):
      raise TypeException('m_textures', value, QList[QQuick3DTexture])
    #  writes the data member QList<QQuick3DTexture *>
    #      QQuick3DResourceLoader::m_textures
    self.uglySide.call(
        'ritual_set_22QQuick3DResourceLoader10m_textures',
        self._valueOf(value),
    )

  @overload(QList[QUrl])
  def setMeshSources(self, newMeshSources: QList[QUrl]) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::setMeshSources(const QList<QUrl>
    &newMeshSources)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#setMeshSources

    Parameters
    ----------

    newMeshSources : QList[QUrl]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuick3DResourceLoader::setMeshSources(const QList<QUrl>
    #      &newMeshSources)
    self.uglySide.call(
        'ritual_ZN22QQuick3DResourceLoader14setMeshSourcesERK5QListI4QUrlE',
        self._valueOf(newMeshSources),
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
  @overload(QQuick3DObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DResourceLoader::QQuick3DResourceLoader(QQuick3DObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#QQuick3DResourceLoader

    Parameters
    ----------

    parent : Optional[QQuick3DObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DResourceLoader::QQuick3DResourceLoader(QQuick3DObject *parent)
    self._noteCreation(QQuick3DResourceLoader, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN22QQuick3DResourceLoaderC1EP14QQuick3DObject',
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

  def meshSourcesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::meshSourcesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#meshSourcesChanged
    """
    #  void QQuick3DResourceLoader::meshSourcesChanged()
    self.uglySide.call(
        'ritual_ZN22QQuick3DResourceLoader18meshSourcesChangedEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def onGeometryDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::onGeometryDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#onGeometryDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DResourceLoader::onGeometryDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN22QQuick3DResourceLoader19onGeometryDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def onTextureDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::onTextureDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#onTextureDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DResourceLoader::onTextureDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN22QQuick3DResourceLoader18onTextureDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateSpatialNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DResourceLoader::updateSpatialNode(QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#updateSpatialNode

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
    #      *QQuick3DResourceLoader::updateSpatialNode(QSSGRenderGraphObject
    #      *node)
    ritual = (
        'ritual_ZN22QQuick3DResourceLoader17updateSpatialNodeEP21QSSGRender'
        'GraphObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuick3DResourceLoader17updateSpatialNodeEP21QSSG'
          'RenderGraphObject')
    address = self.uglySide.call(ritual, self._addressOf(node))
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def markAllDirty(self) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::markAllDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#markAllDirty
    """
    #  void QQuick3DResourceLoader::markAllDirty()
    ritual = 'ritual_ZN22QQuick3DResourceLoader12markAllDirtyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuick3DResourceLoader12markAllDirtyEv'
    self.uglySide.call(ritual)

  @overload(QQuick3DObject.ItemChange, QQuick3DObject.ItemChangeData)
  def itemChange(
      self,
      change: QQuick3DObject.ItemChange,
      value: QQuick3DObject.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DResourceLoader::itemChange(ItemChange change,
    const ItemChangeData &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#itemChange

    Parameters
    ----------

    change : QQuick3DObject.ItemChange
      Passed on as its number.

    value : QQuick3DObject.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuick3DObject::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuick3DResourceLoader::itemChange(ItemChange change, const
    #      ItemChangeData &value)
    ritual = (
        'ritual_ZN22QQuick3DResourceLoader10itemChangeEN14QQuick3DObject10I'
        'temChangeERKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuick3DResourceLoader10itemChangeEN14QQuick3DObj'
          'ect10ItemChangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  @overload(ResourceLoaderDirtyType)
  def markDirty(self, type: ResourceLoaderDirtyType) -> None:
    """
    Calls Qt's 'void
    QQuick3DResourceLoader::markDirty(ResourceLoaderDirtyType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#markDirty

    Parameters
    ----------

    type : ResourceLoaderDirtyType
      Passed on as its number.
    """
    #  void QQuick3DResourceLoader::markDirty(ResourceLoaderDirtyType type)
    self.uglySide.call(
        'ritual_ZN22QQuick3DResourceLoader9markDirtyENS_23ResourceLoaderDir'
        'tyTypeE',
        type.value,
    )

  @overload(QQuick3DSceneManager)
  @overload(NoneType)
  def updateSceneManager(
      self,
      sceneManager: Optional[QQuick3DSceneManager],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DResourceLoader::updateSceneManager(QQuick3DSceneManager
    *sceneManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dresourceloader.html#updateSceneManager

    Parameters
    ----------

    sceneManager : Optional[QQuick3DSceneManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DResourceLoader::updateSceneManager(QQuick3DSceneManager
    #      *sceneManager)
    self.uglySide.call(
        'ritual_ZN22QQuick3DResourceLoader18updateSceneManagerEP20QQuick3DS'
        'ceneManager',
        self._addressOf(sceneManager),
    )

  @staticmethod
  def geometries(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DGeometry>
    QQuick3DResourceLoader::geometries()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DResourceLoader.geometries' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DGeometry> "
        "QQuick3DResourceLoader::geometries()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def textures(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuick3DTexture>
    QQuick3DResourceLoader::textures()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQuick3DResourceLoader.textures' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuick3DTexture> "
        "QQuick3DResourceLoader::textures()': gives a type Python has no "
        "way to take yet.")
