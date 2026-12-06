"""
QSSGRenderRoot binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderroot_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderRoot to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from . import QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSSGGlobalRenderNodeData

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderRoot(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderRoot: a plain Python object standing in
  front of one C++ QSSGRenderRoot.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderRoot is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderRoot that has a ritual and that Python can
  call so far, 8 names in all: 'isDirty', 'markDirty', 'clearDirty',
  'globalNodeData', 'setStartVersion', 'startVersion', 'get', 'reindex'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderRoot that Python can read are attributes, 4 in all: 'self',
  'm_startVersion', 'm_gnd', 'm_rootDirtyFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderRoot::~QSSGRenderRoot()': the destructor: Python never
    removes a C++ QSSGRenderRoot.
  - Qt's 'writes the data member std::shared_ptr<QSSGGlobalRenderNodeData>
    QSSGRenderRoot::m_gnd': a data member of a type Python has no way to hand
    over yet.

  What to expect
  --------------

  - The C++ QSSGRenderRoot is created at the first use, not by
    'QSSGRenderRoot(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderRoot.
  """

  #  The enums Qt writes inside QSSGRenderRoot, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderRoot::DirtyFlag' of Qt, with the 1 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    TreeDirty = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object)
  def get(ref: object) -> Optional[QSSGRenderRoot]:
    """
    Calls Qt's 'QSSGRenderRoot *QSSGRenderRoot::get(QSSGRenderRoot **ref)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#get

    Parameters
    ----------

    ref : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[QSSGRenderRoot]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderRoot *QSSGRenderRoot::get(QSSGRenderRoot **ref)
    ref = CuteMixin._memoryOf(ref, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGRenderRoot3getEPPS_',
        ref[0],
    )
    return QSSGRenderRoot._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderRoot'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderRoot, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  self = Field()
  m_startVersion = Field()
  m_gnd = Field()
  m_rootDirtyFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @self.GET
  def _getSelf(self) -> Optional[QSSGRenderRoot]:
    """
    Reads Qt's data member 'QSSGRenderRoot * QSSGRenderRoot::self'.
    """
    #  reads the data member QSSGRenderRoot * QSSGRenderRoot::self
    address = self.uglySide.call('ritual_get_14QSSGRenderRoot4self')
    return QSSGRenderRoot._cuteAt(address)

  @m_startVersion.GET
  def _getM_startVersion(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderRoot::VersionType
    QSSGRenderRoot::m_startVersion'.
    """
    #  reads the data member VersionType QSSGRenderRoot::m_startVersion
    return self.uglySide.call('ritual_get_14QSSGRenderRoot14m_startVersion')

  @m_gnd.GET
  def _getM_gnd(self) -> Optional[QSSGGlobalRenderNodeData]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGGlobalRenderNodeData>
    QSSGRenderRoot::m_gnd'.
    """
    #  reads the data member std::shared_ptr<QSSGGlobalRenderNodeData>
    #      QSSGRenderRoot::m_gnd
    address = self.uglySide.call('ritual_get_14QSSGRenderRoot5m_gnd')
    from . import QSSGGlobalRenderNodeData
    return QSSGGlobalRenderNodeData._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderRoot__ssp_QSSGGlobalRenderNodeData')

  @m_rootDirtyFlags.GET
  def _getM_rootDirtyFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderRoot::FlagT
    QSSGRenderRoot::m_rootDirtyFlags'.
    """
    #  reads the data member FlagT QSSGRenderRoot::m_rootDirtyFlags
    return self.uglySide.call(
        'ritual_get_14QSSGRenderRoot16m_rootDirtyFlags',
    )

  @overload(DirtyFlag)
  def isDirty(self, dirtyFlag: DirtyFlag) -> bool:
    """
    Calls Qt's 'bool QSSGRenderRoot::isDirty(DirtyFlag dirtyFlag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#isDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  bool QSSGRenderRoot::isDirty(DirtyFlag dirtyFlag) const
    return self.uglySide.call(
        'ritual_ZNK14QSSGRenderRoot7isDirtyENS_9DirtyFlagE', dirtyFlag.value,
    )

  def globalNodeData(self) -> Optional[QSSGGlobalRenderNodeData]:
    """
    Calls Qt's 'const std::shared_ptr<QSSGGlobalRenderNodeData>
    &QSSGRenderRoot::globalNodeData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#globalNodeData

    Returns
    -------

    Optional[QSSGGlobalRenderNodeData]
      The cute object the std::shared_ptr<QSSGGlobalRenderNodeData> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  const std::shared_ptr<QSSGGlobalRenderNodeData>
    #      &QSSGRenderRoot::globalNodeData() const
    address = self.uglySide.call(
        'ritual_ZNK14QSSGRenderRoot14globalNodeDataEv',
    )
    from . import QSSGGlobalRenderNodeData
    return QSSGGlobalRenderNodeData._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGRenderRoot__ssp_QSSGGlobalRenderNodeData')

  def startVersion(self) -> int:
    """
    Calls Qt's 'VersionType QSSGRenderRoot::startVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#startVersion
    """
    #  VersionType QSSGRenderRoot::startVersion() const
    return self.uglySide.call('ritual_ZNK14QSSGRenderRoot12startVersionEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @self.SET
  def _setSelf(self, value: QSSGRenderRoot) -> None:
    """
    Writes Qt's data member 'QSSGRenderRoot * QSSGRenderRoot::self'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderRoot, NoneType)):
      raise TypeException('self', value, QSSGRenderRoot, NoneType)
    #  writes the data member QSSGRenderRoot * QSSGRenderRoot::self
    self.uglySide.call(
        'ritual_set_14QSSGRenderRoot4self', self._addressOf(value),
    )

  @m_startVersion.SET
  def _setM_startVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderRoot::VersionType
    QSSGRenderRoot::m_startVersion'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startVersion', value, int)
    #  writes the data member VersionType QSSGRenderRoot::m_startVersion
    self.uglySide.call('ritual_set_14QSSGRenderRoot14m_startVersion', value)

  @m_rootDirtyFlags.SET
  def _setM_rootDirtyFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderRoot::FlagT
    QSSGRenderRoot::m_rootDirtyFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rootDirtyFlags', value, int)
    #  writes the data member FlagT QSSGRenderRoot::m_rootDirtyFlags
    self.uglySide.call(
        'ritual_set_14QSSGRenderRoot16m_rootDirtyFlags', value,
    )

  @overload(int)
  def setStartVersion(self, startVersion: int) -> None:
    """
    Calls Qt's 'void QSSGRenderRoot::setStartVersion(VersionType
    startVersion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderroot.html#setStartVersion

    Parameters
    ----------

    startVersion : int
      Passed on as it is.
    """
    #  void QSSGRenderRoot::setStartVersion(VersionType startVersion)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderRoot15setStartVersionEt', startVersion,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderRoot::QSSGRenderRoot()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#QSSGRenderRoot
    """
    #  QSSGRenderRoot::QSSGRenderRoot()
    self._noteCreation(QSSGRenderRoot, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGRenderRootC1Ev',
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

  @overload(DirtyFlag)
  def markDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderRoot::markDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#markDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderRoot::markDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderRoot9markDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(DirtyFlag)
  def clearDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderRoot::clearDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#clearDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderRoot::clearDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN14QSSGRenderRoot10clearDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  def reindex(self) -> None:
    """
    Calls Qt's 'void QSSGRenderRoot::reindex()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderroot.html#reindex
    """
    #  void QSSGRenderRoot::reindex()
    self.uglySide.call('ritual_ZN14QSSGRenderRoot7reindexEv')
