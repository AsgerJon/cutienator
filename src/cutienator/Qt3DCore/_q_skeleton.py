"""
Qt3DCore::QSkeleton binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qskeleton.h, Qt 6.12.0. Changes made here are lost, save
#  'rootJoint', '__init__', written by hand on 2026-12-24, and
#  'setRootJoint', written by hand on 2026-12-24, and '__init__', written by
#  hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from .. import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSkeleton(Qt3DCore.QAbstractSkeleton):
  """
  The cute side of Qt's Qt3DCore::QSkeleton: a plain Python object standing
  in front of one C++ Qt3DCore::QSkeleton.

  It is built on the cute 'Qt3DCore::QAbstractSkeleton', as Qt's
  Qt3DCore::QSkeleton is built on Qt's Qt3DCore::QAbstractSkeleton, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QSkeleton that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr', 'rootJoint',
  'setRootJoint', 'rootJointChanged'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QSkeleton::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DCore::QSkeleton::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QSkeleton::~QSkeleton()': the destructor: Python never
    removes a C++ Qt3DCore::QSkeleton.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::QSkeleton is created by 'Qt3DCore::QSkeleton(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QSkeleton.
  - Qt tells when it has removed the C++ Qt3DCore::QSkeleton. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString Qt3DCore::QSkeleton::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qskeleton.html#tr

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
    #  QString Qt3DCore::QSkeleton::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore9QSkeleton2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QSkeleton'
  #  The signals Qt declares in Qt3DCore::QSkeleton, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('rootJointChanged',)

  #  What C++ makes a Qt3DCore::QSkeleton of, unasked, where a
  #  Qt3DCore::QSkeleton is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  Qt3DCore::QSkeleton is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DCore.QNode',)

  #  A C++ Qt3DCore::QSkeleton Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QSkeleton'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QSkeleton::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qskeleton.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QSkeleton::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore9QSkeleton10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def rootJoint(self) -> Optional[Qt3DCore.QJoint]:
    """
    Calls Qt's 'Qt3DCore::QJoint *Qt3DCore::QSkeleton::rootJoint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qskeleton.html#rootJoint

    Returns
    -------

    Optional[Qt3DCore.QJoint]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QJoint *Qt3DCore::QSkeleton::rootJoint() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore9QSkeleton9rootJointEv')
    #  A skeleton with none holds one nothing hangs on; see
    #  'cute_scene_parts.cpp'.
    address = Rituals.callFrom('Qt3DCore', 'ritual_cute_joint_told', address)
    return Qt3DCore.QJoint._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DCore.QJoint'])
  @overload(NoneType)
  def setRootJoint(self, rootJoint: Optional[Qt3DCore.QJoint]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QSkeleton::setRootJoint(Qt3DCore::QJoint
    *rootJoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeleton.html#setRootJoint

    Parameters
    ----------

    rootJoint : Optional[Qt3DCore.QJoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    RuntimeError
      The skeleton is in a scene that was drawn. Qt reads its root joint as
      it comes there, once: another one belongs to no skeleton for it, which
      ends the program where there is a QArmature. By hand on 2026-12-24 (the
      ledger's P260).
    """
    if rootJoint is not None and self.uglySide.call(
        'ritual_cute_node_was_read') and (
            QSkeleton.rootJoint(self) is not rootJoint):
      infoSpec = """Qt reads the root joint of a QSkeleton once, as the
      skeleton comes into a scene, and this one is in a scene that was drawn:
      make another QSkeleton, and give it the joint first."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  One that has none has none already, and tells of no change; what it
    #  has instead is ours. By hand on 2026-12-26 (the ledger's P333).
    if rootJoint is None and QSkeleton.rootJoint(self) is None:
      return
    #  void Qt3DCore::QSkeleton::setRootJoint(Qt3DCore::QJoint *rootJoint)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore9QSkeleton12setRootJointEPNS_6QJointE',
        self._addressOf(rootJoint),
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Calls Qt's 'Qt3DCore::QSkeleton::QSkeleton(Qt3DCore::QNode *parent)' at
    once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qskeleton.html#QSkeleton

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QSkeleton::QSkeleton(Qt3DCore::QNode *parent)
    self._noteCreation(QSkeleton, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore9QSkeletonC1EPNS_5QNodeE',
        self._addressOf(parent),
    ))
    self.uglySide.call('ritual_cute_skeleton_always')
    self.uglySide.call('ritual_cute_node_used')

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

  @overload(WAIT['Qt3DCore.QJoint'])
  @overload(NoneType)
  def rootJointChanged(self, rootJoint: Optional[Qt3DCore.QJoint]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QSkeleton::rootJointChanged(Qt3DCore::QJoint
    *rootJoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeleton.html#rootJointChanged

    Parameters
    ----------

    rootJoint : Optional[Qt3DCore.QJoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QSkeleton::rootJointChanged(Qt3DCore::QJoint
    #      *rootJoint)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore9QSkeleton16rootJointChangedEPNS_6QJointE',
        self._addressOf(rootJoint),
    )
