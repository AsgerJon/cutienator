"""
QQuickShaderEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickshadereffect_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShaderEffectPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QHash, QMetaObject
from . import QQuickItem, QQuickItemPrivate, QQuickShaderEffect
from . import QSGShaderEffectNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QEvent, QObject, QRectF, QUrl, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QEvent = WAIT['QEvent']
  QObject = WAIT['QObject']
  QRectF = WAIT['QRectF']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShaderEffectPrivate(QQuickItemPrivate):
  """
  The cute side of Qt's QQuickShaderEffectPrivate: a plain Python object
  standing in front of one C++ QQuickShaderEffectPrivate.

  It is built on the cute 'QQuickItemPrivate', as Qt's
  QQuickShaderEffectPrivate is built on Qt's QQuickItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickShaderEffectPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'q_func', 'updatePolish',
  'fragmentShader', 'vertexShader', 'blending', 'setBlending', 'mesh',
  'setMesh', 'cullMode', 'setCullMode', 'supportsAtlasTextures',
  'setSupportsAtlasTextures', 'handleEvent', 'handleGeometryChanged',
  'handleItemChange', 'updateUniformValue', 'propertyChanged',
  'sourceDestroyed', 'markGeometryDirtyAndUpdate',
  'markGeometryDirtyAndUpdateIfSupportsAtlas', 'disconnectSignals',
  'clearMappers', 'findMappedShaderVariableId', 'sourceIsUnique'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QQuickShaderEffectPrivate that Python
  can read are attributes, 15 in all: 'inDestructor', 'm_itemMetaObject',
  'm_meshResolution', 'm_mesh', 'm_meshConnection', 'm_cullMode',
  'm_blending', 'm_supportsAtlasTextures', 'm_mgr', 'm_fragShader',
  'm_fragNeedsUpdate', 'm_vertShader', 'm_vertNeedsUpdate', 'm_dirty',
  'm_destroyedConnections'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickShaderEffect *QQuickShaderEffectPrivate::q_func()
    const': takes in Python what 'QQuickShaderEffect
    *QQuickShaderEffectPrivate::q_func()' takes.
  - Qt's 'QQuickShaderEffectPrivate::~QQuickShaderEffectPrivate()': the
    destructor: Python never removes a C++ QQuickShaderEffectPrivate.

  What has no ritual
  ------------------

  13 of the 40 functions Qt declares: 10 leans on 'QQuickShaderEffectPrivate;
  2 Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickShaderEffectPrivate is created at the first use, not by
    'QQuickShaderEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShaderEffectPrivate.
  - Each name of Qt's QQuickShaderEffectPrivate that has no cute function
    yet, '__init__', 'handleComponentComplete', 'handleUpdatePaintNode',
    'log', 'maybeUpdateShaders', 'parseLog', 'setFragmentShader',
    'setVertexShader', 'shaderCodePrepared', 'shaderEffectManager', 'status',
    'updateShader', 'updateShaderVars', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickShaderEffectPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Shader(CuteNum):
    """
    The enum 'QQuickShaderEffectPrivate::Shader' of Qt, with the 3 names Qt
    gives in it.
    """

    Vertex = Kee[int](0)
    Fragment = Kee[int](1)
    NShader = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShaderEffectPrivate'

  #  A C++ QQuickShaderEffectPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShaderEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShaderEffectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  inDestructor = Field()
  m_itemMetaObject = Field()
  m_meshResolution = Field()
  m_mesh = Field()
  m_meshConnection = Field()
  m_cullMode = Field()
  m_blending = Field()
  m_supportsAtlasTextures = Field()
  m_mgr = Field()
  m_fragShader = Field()
  m_fragNeedsUpdate = Field()
  m_vertShader = Field()
  m_vertNeedsUpdate = Field()
  m_dirty = Field()
  m_destroyedConnections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inDestructor.GET
  def _getInDestructor(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShaderEffectPrivate::inDestructor'.
    """
    #  reads the data member bool QQuickShaderEffectPrivate::inDestructor
    return self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate12inDestructor',
    )

  @m_itemMetaObject.GET
  def _getM_itemMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQuickShaderEffectPrivate::m_itemMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQuickShaderEffectPrivate::m_itemMetaObject
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate16m_itemMetaObject',
    )
    return QMetaObject._cuteAt(address)

  @m_meshResolution.GET
  def _getM_meshResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QQuickShaderEffectPrivate::m_meshResolution' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickShaderEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize
    #      QQuickShaderEffectPrivate::m_meshResolution
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate16m_meshResolution',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_mesh.GET
  def _getM_mesh(self) -> Optional[QQuickShaderEffectMesh]:
    """
    Reads Qt's data member 'QQuickShaderEffectMesh *
    QQuickShaderEffectPrivate::m_mesh'.
    """
    #  reads the data member QQuickShaderEffectMesh *
    #      QQuickShaderEffectPrivate::m_mesh
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate6m_mesh',
    )
    from . import QQuickShaderEffectMesh
    return QQuickShaderEffectMesh._cuteAt(address)

  @m_meshConnection.GET
  def _getM_meshConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQuickShaderEffectPrivate::m_meshConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickShaderEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQuickShaderEffectPrivate::m_meshConnection
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate16m_meshConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_cullMode.GET
  def _getM_cullMode(self) -> QQuickShaderEffect.CullMode:
    """
    Reads Qt's data member 'QQuickShaderEffect::CullMode
    QQuickShaderEffectPrivate::m_cullMode'.
    """
    #  reads the data member QQuickShaderEffect::CullMode
    #      QQuickShaderEffectPrivate::m_cullMode
    return QQuickShaderEffect.CullMode(self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate10m_cullMode',
    ))

  @m_blending.GET
  def _getM_blending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShaderEffectPrivate::m_blending'.
    """
    #  reads the data member bool QQuickShaderEffectPrivate::m_blending
    return self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate10m_blending',
    )

  @m_supportsAtlasTextures.GET
  def _getM_supportsAtlasTextures(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShaderEffectPrivate::m_supportsAtlasTextures'.
    """
    #  reads the data member bool
    #      QQuickShaderEffectPrivate::m_supportsAtlasTextures
    return self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate23m_supportsAtlasTextures',
    )

  @m_mgr.GET
  def _getM_mgr(self) -> Optional[QSGGuiThreadShaderEffectManager]:
    """
    Reads Qt's data member 'QSGGuiThreadShaderEffectManager *
    QQuickShaderEffectPrivate::m_mgr'.
    """
    #  reads the data member QSGGuiThreadShaderEffectManager *
    #      QQuickShaderEffectPrivate::m_mgr
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate5m_mgr',
    )
    from . import QSGGuiThreadShaderEffectManager
    return QSGGuiThreadShaderEffectManager._cuteAt(address)

  @m_fragShader.GET
  def _getM_fragShader(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickShaderEffectPrivate::m_fragShader' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShaderEffectPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QQuickShaderEffectPrivate::m_fragShader
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate12m_fragShader',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_fragNeedsUpdate.GET
  def _getM_fragNeedsUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShaderEffectPrivate::m_fragNeedsUpdate'.
    """
    #  reads the data member bool
    #      QQuickShaderEffectPrivate::m_fragNeedsUpdate
    return self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate17m_fragNeedsUpdate',
    )

  @m_vertShader.GET
  def _getM_vertShader(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickShaderEffectPrivate::m_vertShader' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShaderEffectPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QQuickShaderEffectPrivate::m_vertShader
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate12m_vertShader',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_vertNeedsUpdate.GET
  def _getM_vertNeedsUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickShaderEffectPrivate::m_vertNeedsUpdate'.
    """
    #  reads the data member bool
    #      QQuickShaderEffectPrivate::m_vertNeedsUpdate
    return self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate17m_vertNeedsUpdate',
    )

  @m_dirty.GET
  def _getM_dirty(self) -> QSGShaderEffectNode.DirtyShaderFlags:
    """
    Reads Qt's data member 'QSGShaderEffectNode::DirtyShaderFlags
    QQuickShaderEffectPrivate::m_dirty'.
    """
    #  reads the data member QSGShaderEffectNode::DirtyShaderFlags
    #      QQuickShaderEffectPrivate::m_dirty
    return QSGShaderEffectNode.DirtyShaderFlags(self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate7m_dirty',
    ))

  @m_destroyedConnections.GET
  def _getM_destroyedConnections(
      self,
  ) -> QHash[QQuickItem, QMetaObject.Connection]:
    """
    Reads Qt's data member 'QHash<QQuickItem *, QMetaObject::Connection>
    QQuickShaderEffectPrivate::m_destroyedConnections' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickShaderEffectPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QQuickItem *, QMetaObject::Connection>
    #      QQuickShaderEffectPrivate::m_destroyedConnections
    address = self.uglySide.call(
        'ritual_get_25QQuickShaderEffectPrivate22m_destroyedConnections',
    )
    return QHash[QQuickItem, QMetaObject.Connection]._cuteInside(address, self)

  def fragmentShader(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickShaderEffectPrivate::fragmentShader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#fragmentShader

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickShaderEffectPrivate::fragmentShader() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate14fragmentShaderEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def vertexShader(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickShaderEffectPrivate::vertexShader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#vertexShader

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickShaderEffectPrivate::vertexShader() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate12vertexShaderEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def blending(self) -> bool:
    """
    Calls Qt's 'bool QQuickShaderEffectPrivate::blending() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#blending
    """
    #  bool QQuickShaderEffectPrivate::blending() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate8blendingEv',
    )

  def mesh(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickShaderEffectPrivate::mesh() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#mesh

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickShaderEffectPrivate::mesh() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate4meshEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def cullMode(self) -> QQuickShaderEffect.CullMode:
    """
    Calls Qt's 'QQuickShaderEffect::CullMode
    QQuickShaderEffectPrivate::cullMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#cullMode

    Returns
    -------

    QQuickShaderEffect.CullMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickShaderEffect.CullMode(number)' gives.
    """
    #  QQuickShaderEffect::CullMode QQuickShaderEffectPrivate::cullMode()
    #      const
    return QQuickShaderEffect.CullMode(self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate8cullModeEv',
    ))

  def supportsAtlasTextures(self) -> bool:
    """
    Calls Qt's 'bool QQuickShaderEffectPrivate::supportsAtlasTextures()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html
    """
    #  bool QQuickShaderEffectPrivate::supportsAtlasTextures() const
    return self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate21supportsAtlasTexturesEv',
    )

  @overload(QByteArray)
  def findMappedShaderVariableId(self, name: QByteArray) -> Optional[int]:
    """
    Calls Qt's 'std::optional<int>
    QQuickShaderEffectPrivate::findMappedShaderVariableId(const QByteArray
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<int>
    #      QQuickShaderEffectPrivate::findMappedShaderVariableId(const
    #      QByteArray &name) const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate26findMappedShaderVariableIdE'
        'RK10QByteArray',
        self._valueOf(name),
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload(QByteArray, Shader)
  def findMappedShaderVariableId(
      self,
      name: QByteArray,
      shaderType: Shader,
  ) -> Optional[int]:
    """
    Calls Qt's 'std::optional<int>
    QQuickShaderEffectPrivate::findMappedShaderVariableId(const QByteArray
    &name, Shader shaderType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    shaderType : Shader
      Passed on as its number.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<int>
    #      QQuickShaderEffectPrivate::findMappedShaderVariableId(const
    #      QByteArray &name, Shader shaderType) const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate26findMappedShaderVariableIdE'
        'RK10QByteArrayNS_6ShaderE',
        self._valueOf(name), shaderType.value,
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @overload(QQuickItem, Shader, int)
  @overload(NoneType, Shader, int)
  def sourceIsUnique(
      self,
      source: Optional[QQuickItem],
      typeToSkip: Shader,
      indexToSkip: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickShaderEffectPrivate::sourceIsUnique(QQuickItem
    *source, Shader typeToSkip, int indexToSkip) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#sourceIsUnique

    Parameters
    ----------

    source : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeToSkip : Shader
      Passed on as its number.

    indexToSkip : int
      Passed on as it is.
    """
    #  bool QQuickShaderEffectPrivate::sourceIsUnique(QQuickItem *source,
    #      Shader typeToSkip, int indexToSkip) const
    return self.uglySide.call(
        'ritual_ZNK25QQuickShaderEffectPrivate14sourceIsUniqueEP10QQuickIte'
        'mNS_6ShaderEi',
        self._addressOf(source), typeToSkip.value, indexToSkip,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inDestructor.SET
  def _setInDestructor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShaderEffectPrivate::inDestructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inDestructor', value, bool)
    #  writes the data member bool QQuickShaderEffectPrivate::inDestructor
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate12inDestructor', value,
    )

  @m_itemMetaObject.SET
  def _setM_itemMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQuickShaderEffectPrivate::m_itemMetaObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('m_itemMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQuickShaderEffectPrivate::m_itemMetaObject
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate16m_itemMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @m_meshResolution.SET
  def _setM_meshResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QQuickShaderEffectPrivate::m_meshResolution'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_meshResolution', value, QSize)
    #  writes the data member QSize
    #      QQuickShaderEffectPrivate::m_meshResolution
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate16m_meshResolution',
        self._valueOf(value),
    )

  @m_mesh.SET
  def _setM_mesh(self, value: QQuickShaderEffectMesh) -> None:
    """
    Writes Qt's data member 'QQuickShaderEffectMesh *
    QQuickShaderEffectPrivate::m_mesh'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickShaderEffectMesh
    if not isinstance(value, (QQuickShaderEffectMesh, NoneType)):
      raise TypeException('m_mesh', value, QQuickShaderEffectMesh, NoneType)
    #  writes the data member QQuickShaderEffectMesh *
    #      QQuickShaderEffectPrivate::m_mesh
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate6m_mesh',
        self._addressOf(value),
    )

  @m_meshConnection.SET
  def _setM_meshConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQuickShaderEffectPrivate::m_meshConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException('m_meshConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQuickShaderEffectPrivate::m_meshConnection
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate16m_meshConnection',
        self._valueOf(value),
    )

  @m_cullMode.SET
  def _setM_cullMode(self, value: QQuickShaderEffect.CullMode) -> None:
    """
    Writes Qt's data member 'QQuickShaderEffect::CullMode
    QQuickShaderEffectPrivate::m_cullMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShaderEffect.CullMode):
      raise TypeException('m_cullMode', value, QQuickShaderEffect.CullMode)
    #  writes the data member QQuickShaderEffect::CullMode
    #      QQuickShaderEffectPrivate::m_cullMode
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate10m_cullMode', value.value,
    )

  @m_blending.SET
  def _setM_blending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShaderEffectPrivate::m_blending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blending', value, bool)
    #  writes the data member bool QQuickShaderEffectPrivate::m_blending
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate10m_blending', value,
    )

  @m_supportsAtlasTextures.SET
  def _setM_supportsAtlasTextures(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShaderEffectPrivate::m_supportsAtlasTextures'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportsAtlasTextures', value, bool)
    #  writes the data member bool
    #      QQuickShaderEffectPrivate::m_supportsAtlasTextures
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate23m_supportsAtlasTextures',
        value,
    )

  @m_mgr.SET
  def _setM_mgr(self, value: QSGGuiThreadShaderEffectManager) -> None:
    """
    Writes Qt's data member 'QSGGuiThreadShaderEffectManager *
    QQuickShaderEffectPrivate::m_mgr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGGuiThreadShaderEffectManager
    if not isinstance(value, (QSGGuiThreadShaderEffectManager, NoneType)):
      raise TypeException(
          'm_mgr', value, QSGGuiThreadShaderEffectManager, NoneType)
    #  writes the data member QSGGuiThreadShaderEffectManager *
    #      QQuickShaderEffectPrivate::m_mgr
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate5m_mgr',
        self._addressOf(value),
    )

  @m_fragShader.SET
  def _setM_fragShader(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickShaderEffectPrivate::m_fragShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_fragShader', value, QUrl)
    #  writes the data member QUrl QQuickShaderEffectPrivate::m_fragShader
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate12m_fragShader',
        self._valueOf(value),
    )

  @m_fragNeedsUpdate.SET
  def _setM_fragNeedsUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShaderEffectPrivate::m_fragNeedsUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fragNeedsUpdate', value, bool)
    #  writes the data member bool
    #      QQuickShaderEffectPrivate::m_fragNeedsUpdate
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate17m_fragNeedsUpdate', value,
    )

  @m_vertShader.SET
  def _setM_vertShader(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickShaderEffectPrivate::m_vertShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_vertShader', value, QUrl)
    #  writes the data member QUrl QQuickShaderEffectPrivate::m_vertShader
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate12m_vertShader',
        self._valueOf(value),
    )

  @m_vertNeedsUpdate.SET
  def _setM_vertNeedsUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickShaderEffectPrivate::m_vertNeedsUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_vertNeedsUpdate', value, bool)
    #  writes the data member bool
    #      QQuickShaderEffectPrivate::m_vertNeedsUpdate
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate17m_vertNeedsUpdate', value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: QSGShaderEffectNode.DirtyShaderFlags) -> None:
    """
    Writes Qt's data member 'QSGShaderEffectNode::DirtyShaderFlags
    QQuickShaderEffectPrivate::m_dirty'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGShaderEffectNode.DirtyShaderFlags):
      raise TypeException(
          'm_dirty', value, QSGShaderEffectNode.DirtyShaderFlags)
    #  writes the data member QSGShaderEffectNode::DirtyShaderFlags
    #      QQuickShaderEffectPrivate::m_dirty
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate7m_dirty', value.value,
    )

  @m_destroyedConnections.SET
  def _setM_destroyedConnections(
      self,
      value: QHash[QQuickItem, QMetaObject.Connection],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQuickItem *, QMetaObject::Connection>
    QQuickShaderEffectPrivate::m_destroyedConnections'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[QQuickItem, QMetaObject.Connection](value)
    if not isinstance(value, QHash[QQuickItem, QMetaObject.Connection]):
      raise TypeException(
          'm_destroyedConnections', value, QHash[QQuickItem, QMetaObject.Connection])
    #  writes the data member QHash<QQuickItem *, QMetaObject::Connection>
    #      QQuickShaderEffectPrivate::m_destroyedConnections
    self.uglySide.call(
        'ritual_set_25QQuickShaderEffectPrivate22m_destroyedConnections',
        self._valueOf(value),
    )

  @overload(bool)
  def setBlending(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::setBlending(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#setBlending

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickShaderEffectPrivate::setBlending(bool enable)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate11setBlendingEb', enable,
    )

  @overload(QVariant)
  def setMesh(self, mesh: QVariant) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::setMesh(const QVariant
    &mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#setMesh

    Parameters
    ----------

    mesh : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQuickShaderEffectPrivate::setMesh(const QVariant &mesh)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate7setMeshERK8QVariant',
        self._valueOf(mesh),
    )

  @overload(QQuickShaderEffect.CullMode)
  def setCullMode(self, face: QQuickShaderEffect.CullMode) -> None:
    """
    Calls Qt's 'void
    QQuickShaderEffectPrivate::setCullMode(QQuickShaderEffect::CullMode
    face)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#setCullMode

    Parameters
    ----------

    face : QQuickShaderEffect.CullMode
      Passed on as its number.
    """
    #  void QQuickShaderEffectPrivate::setCullMode(QQuickShaderEffect::
    #      CullMode face)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate11setCullModeEN18QQuickShaderE'
        'ffect8CullModeE',
        face.value,
    )

  @overload(bool)
  def setSupportsAtlasTextures(self, supports: bool) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::setSupportsAtlasTextures(bool
    supports)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html

    Parameters
    ----------

    supports : bool
      Passed on as it is.
    """
    #  void QQuickShaderEffectPrivate::setSupportsAtlasTextures(bool
    #      supports)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate24setSupportsAtlasTexturesEb',
        supports,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickShaderEffectPrivate::QQuickShaderEffectPrivate()': leans on
    'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate::
    Shader, QUrl const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.__init__' has no cute function yet. "
        "Qt's 'QQuickShaderEffectPrivate::QQuickShaderEffectPrivate()': "
        "leans on "
        "'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate:"
        ":Shader, QUrl const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QQuickShaderEffect]:
    """
    Calls Qt's 'QQuickShaderEffect *QQuickShaderEffectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#q_func

    Returns
    -------

    Optional[QQuickShaderEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickShaderEffect *QQuickShaderEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate6q_funcEv',
    )
    return QQuickShaderEffect._cuteAt(address)

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::updatePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#updatePolish
    """
    #  void QQuickShaderEffectPrivate::updatePolish()
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate12updatePolishEv',
    )

  @overload(QEvent)
  @overload(NoneType)
  def handleEvent(self, event: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::handleEvent(QEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#handleEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShaderEffectPrivate::handleEvent(QEvent *a0)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate11handleEventEP6QEvent',
        self._addressOf(event),
    )

  @overload(QRectF, QRectF)
  def handleGeometryChanged(
      self,
      newGeometry: QRectF,
      oldGeometry: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::handleGeometryChanged(const
    QRectF &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickShaderEffectPrivate::handleGeometryChanged(const QRectF
    #      &newGeometry, const QRectF &oldGeometry)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate21handleGeometryChangedERK6QRe'
        'ctFS2_',
        self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def handleItemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickShaderEffectPrivate::handleItemChange(QQuickItem::ItemChange
    change, const QQuickItem::ItemChangeData &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#handleItemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void
    #      QQuickShaderEffectPrivate::handleItemChange(QQuickItem::ItemChange
    #      change, const QQuickItem::ItemChangeData &value)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate16handleItemChangeEN10QQuickIt'
        'em10ItemChangeERKNS0_14ItemChangeDataE',
        change.value, self._valueOf(value),
    )

  @overload(QByteArray, QVariant, QSGShaderEffectNode)
  @overload(QByteArray, QVariant, NoneType)
  def updateUniformValue(
      self,
      name: QByteArray,
      value: QVariant,
      node: Optional[QSGShaderEffectNode],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickShaderEffectPrivate::updateUniformValue(const
    QByteArray &name, const QVariant &value, QSGShaderEffectNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#updateUniformValue

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    node : Optional[QSGShaderEffectNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickShaderEffectPrivate::updateUniformValue(const QByteArray
    #      &name, const QVariant &value, QSGShaderEffectNode *node)
    return self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate18updateUniformValueERK10QByte'
        'ArrayRK8QVariantP19QSGShaderEffectNode',
        self._valueOf(name), self._valueOf(value), self._addressOf(node),
    )

  @overload(int)
  def propertyChanged(self, mappedId: int) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::propertyChanged(int
    mappedId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#propertyChanged

    Parameters
    ----------

    mappedId : int
      Passed on as it is.
    """
    #  void QQuickShaderEffectPrivate::propertyChanged(int mappedId)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate15propertyChangedEi', mappedId,
    )

  @overload(QObject)
  @overload(NoneType)
  def sourceDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::sourceDestroyed(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#sourceDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShaderEffectPrivate::sourceDestroyed(QObject *object)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate15sourceDestroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  def markGeometryDirtyAndUpdate(self) -> None:
    """
    Calls Qt's 'void
    QQuickShaderEffectPrivate::markGeometryDirtyAndUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html
    """
    #  void QQuickShaderEffectPrivate::markGeometryDirtyAndUpdate()
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate26markGeometryDirtyAndUpdateEv',
    )

  def markGeometryDirtyAndUpdateIfSupportsAtlas(self) -> None:
    """
    Calls Qt's 'void
    QQuickShaderEffectPrivate::markGeometryDirtyAndUpdateIfSupportsAtlas()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html
    """
    #  void QQuickShaderEffectPrivate::
    #      markGeometryDirtyAndUpdateIfSupportsAtlas()
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate41markGeometryDirtyAndUpdateIf'
        'SupportsAtlasEv',
    )

  @overload(Shader)
  def disconnectSignals(self, shaderType: Shader) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::disconnectSignals(Shader
    shaderType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#disconnectSignals

    Parameters
    ----------

    shaderType : Shader
      Passed on as its number.
    """
    #  void QQuickShaderEffectPrivate::disconnectSignals(Shader shaderType)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate17disconnectSignalsENS_6Shader'
        'E',
        shaderType.value,
    )

  @overload(Shader)
  def clearMappers(self, shaderType: Shader) -> None:
    """
    Calls Qt's 'void QQuickShaderEffectPrivate::clearMappers(Shader
    shaderType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshadereffectprivate.html#clearMappers

    Parameters
    ----------

    shaderType : Shader
      Passed on as its number.
    """
    #  void QQuickShaderEffectPrivate::clearMappers(Shader shaderType)
    self.uglySide.call(
        'ritual_ZN25QQuickShaderEffectPrivate12clearMappersENS_6ShaderE',
        shaderType.value,
    )

  @staticmethod
  def handleComponentComplete(*__, **_) -> Never:
    """
    Qt's 'void QQuickShaderEffectPrivate::handleComponentComplete()': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.handleComponentComplete' has no cute "
        "function yet. Qt's 'void "
        "QQuickShaderEffectPrivate::handleComponentComplete()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def handleUpdatePaintNode(*__, **_) -> Never:
    """
    Qt's 'QSGNode *QQuickShaderEffectPrivate::handleUpdatePaintNode(QSGNode
    *a0, QQuickItem::UpdatePaintNodeData *a1)': leans on
    'QQuickShaderEffectPrivate::shaderCodePrepared(bool,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&,
    QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.handleUpdatePaintNode' has no cute "
        "function yet. Qt's 'QSGNode "
        "*QQuickShaderEffectPrivate::handleUpdatePaintNode(QSGNode *a0, "
        "QQuickItem::UpdatePaintNodeData *a1)': leans on "
        "'QQuickShaderEffectPrivate::shaderCodePrepared(bool, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def log(*__, **_) -> Never:
    """
    Qt's 'QString QQuickShaderEffectPrivate::log() const': leans on
    'QQuickShaderEffectPrivate::shaderCodePrepared(bool,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&,
    QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.log' has no cute function yet. Qt's "
        "'QString QQuickShaderEffectPrivate::log() const': leans on "
        "'QQuickShaderEffectPrivate::shaderCodePrepared(bool, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def maybeUpdateShaders(*__, **_) -> Never:
    """
    Qt's 'void QQuickShaderEffectPrivate::maybeUpdateShaders()': leans on
    'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate::
    Shader, QUrl const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.maybeUpdateShaders' has no cute "
        "function yet. Qt's 'void "
        "QQuickShaderEffectPrivate::maybeUpdateShaders()': leans on "
        "'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate:"
        ":Shader, QUrl const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseLog(*__, **_) -> Never:
    """
    Qt's 'QString QQuickShaderEffectPrivate::parseLog()': leans on
    'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate::
    Shader, QUrl const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.parseLog' has no cute function yet. "
        "Qt's 'QString QQuickShaderEffectPrivate::parseLog()': leans on "
        "'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate:"
        ":Shader, QUrl const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setFragmentShader(*__, **_) -> Never:
    """
    Qt's 'void QQuickShaderEffectPrivate::setFragmentShader(const QUrl
    &fileUrl)': leans on
    'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate::
    Shader, QUrl const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.setFragmentShader' has no cute function "
        "yet. Qt's 'void QQuickShaderEffectPrivate::setFragmentShader(const "
        "QUrl &fileUrl)': leans on "
        "'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate:"
        ":Shader, QUrl const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setVertexShader(*__, **_) -> Never:
    """
    Qt's 'void QQuickShaderEffectPrivate::setVertexShader(const QUrl
    &fileUrl)': leans on
    'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate::
    Shader, QUrl const&)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.setVertexShader' has no cute function "
        "yet. Qt's 'void QQuickShaderEffectPrivate::setVertexShader(const "
        "QUrl &fileUrl)': leans on "
        "'QQuickShaderEffectPrivate::updateShader(QQuickShaderEffectPrivate:"
        ":Shader, QUrl const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def shaderCodePrepared(*__, **_) -> Never:
    """
    Qt's 'void QQuickShaderEffectPrivate::shaderCodePrepared(bool ok,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type typeHint, const QUrl
    &loadUrl, QSGGuiThreadShaderEffectManager::ShaderInfo *result)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'shaderInfoCache'.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.shaderCodePrepared' has no cute "
        "function yet. Qt's 'void "
        "QQuickShaderEffectPrivate::shaderCodePrepared(bool ok, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo::Type typeHint, const "
        "QUrl &loadUrl, QSGGuiThreadShaderEffectManager::ShaderInfo "
        "*result)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'shaderInfoCache'.")

  @staticmethod
  def shaderEffectManager(*__, **_) -> Never:
    """
    Qt's 'QSGGuiThreadShaderEffectManager
    *QQuickShaderEffectPrivate::shaderEffectManager() const': leans on
    'QQuickShaderEffectPrivate::shaderCodePrepared(bool,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&,
    QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.shaderEffectManager' has no cute "
        "function yet. Qt's 'QSGGuiThreadShaderEffectManager "
        "*QQuickShaderEffectPrivate::shaderEffectManager() const': leans on "
        "'QQuickShaderEffectPrivate::shaderCodePrepared(bool, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def status(*__, **_) -> Never:
    """
    Qt's 'QQuickShaderEffect::Status QQuickShaderEffectPrivate::status()
    const': leans on 'QQuickShaderEffectPrivate::shaderCodePrepared(bool,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&,
    QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.status' has no cute function yet. Qt's "
        "'QQuickShaderEffect::Status QQuickShaderEffectPrivate::status() "
        "const': leans on "
        "'QQuickShaderEffectPrivate::shaderCodePrepared(bool, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def updateShader(*__, **_) -> Never:
    """
    Qt's 'bool QQuickShaderEffectPrivate::updateShader(Shader shaderType,
    const QUrl &fileUrl)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'shaderInfoCache'.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.updateShader' has no cute function yet. "
        "Qt's 'bool QQuickShaderEffectPrivate::updateShader(Shader "
        "shaderType, const QUrl &fileUrl)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'shaderInfoCache'.")

  @staticmethod
  def updateShaderVars(*__, **_) -> Never:
    """
    Qt's 'void QQuickShaderEffectPrivate::updateShaderVars(Shader
    shaderType)': leans on
    'QQuickShaderEffectPrivate::shaderCodePrepared(bool,
    QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&,
    QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickShaderEffectPrivate.updateShaderVars' has no cute function "
        "yet. Qt's 'void QQuickShaderEffectPrivate::updateShaderVars(Shader "
        "shaderType)': leans on "
        "'QQuickShaderEffectPrivate::shaderCodePrepared(bool, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo::Type, QUrl const&, "
        "QSGGuiThreadShaderEffectManager::ShaderInfo*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
