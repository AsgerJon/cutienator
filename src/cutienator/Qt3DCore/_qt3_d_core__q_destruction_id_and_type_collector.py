"""
Qt3DCore::QDestructionIdAndTypeCollector binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qdestructionidandtypecollector_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DCore::QDestructionIdAndTypeCollector to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDestructionIdAndTypeCollector(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QDestructionIdAndTypeCollector: a plain
  Python object standing in front of one C++
  Qt3DCore::QDestructionIdAndTypeCollector.

  C++ hands a Qt3DCore::QDestructionIdAndTypeCollector around as a copy, so
  every C++ Qt3DCore::QDestructionIdAndTypeCollector behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QDestructionIdAndTypeCollector that has a
  ritual and that Python can call so far, 2 names in all:
  'subtreeIdsAndTypes', 'collectIdAndType'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  Qt3DCore::QDestructionIdAndTypeCollector that Python can read are
  attributes, 1 in all: 'm_subtreeIdsAndTypes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QDestructionIdAndTypeCollector::
    ~QDestructionIdAndTypeCollector()': the destructor: Python removes its
    C++ Qt3DCore::QDestructionIdAndTypeCollector by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QDestructionIdAndTypeCollector is created at the first
    use, not by 'Qt3DCore::QDestructionIdAndTypeCollector(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QDestructionIdAndTypeCollector back gives a
    copy the ritual made for Python, in a new cute
    Qt3DCore::QDestructionIdAndTypeCollector.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QDestructionIdAndTypeCollector'

  #  What C++ makes a Qt3DCore::QDestructionIdAndTypeCollector of, unasked,
  #  where a Qt3DCore::QDestructionIdAndTypeCollector is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a Qt3DCore::QDestructionIdAndTypeCollector is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DCore.QNode',)

  #  Qt's '~Qt3DCore::QDestructionIdAndTypeCollector()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DCore::QDestructionIdAndTypeCollector behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollectorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QDestructionIdAndTypeCollector, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_subtreeIdsAndTypes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subtreeIdsAndTypes.GET
  def _getM_subtreeIdsAndTypes(self) -> QList[Qt3DCore.QNodeIdTypePair]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeIdTypePair>
    Qt3DCore::QDestructionIdAndTypeCollector::m_subtreeIdsAndTypes' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DCore::QDestructionIdAndTypeCollector. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<QNodeIdTypePair>
    #      Qt3DCore::QDestructionIdAndTypeCollector::m_subtreeIdsAndTypes
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore30QDestructionIdAndTypeCollector20m_subtreeIds'
        'AndTypes',
    )
    return QList[Qt3DCore.QNodeIdTypePair]._cuteInside(address, self)

  def subtreeIdsAndTypes(self) -> QList[Qt3DCore.QNodeIdTypePair]:
    """
    Calls Qt's 'QList<QNodeIdTypePair>
    Qt3DCore::QDestructionIdAndTypeCollector::subtreeIdsAndTypes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qdestructionidandtypecollector.html

    Returns
    -------

    QList[Qt3DCore.QNodeIdTypePair]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNodeIdTypePair>
    #      Qt3DCore::QDestructionIdAndTypeCollector::subtreeIdsAndTypes()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore30QDestructionIdAndTypeCollector18subtreeIdsAnd'
        'TypesEv',
    )
    return QList[Qt3DCore.QNodeIdTypePair]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_subtreeIdsAndTypes.SET
  def _setM_subtreeIdsAndTypes(
      self,
      value: QList[Qt3DCore.QNodeIdTypePair],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeIdTypePair>
    Qt3DCore::QDestructionIdAndTypeCollector::m_subtreeIdsAndTypes'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeIdTypePair](value)
    if not isinstance(value, QList[Qt3DCore.QNodeIdTypePair]):
      raise TypeException(
          'm_subtreeIdsAndTypes', value, QList[Qt3DCore.QNodeIdTypePair])
    #  writes the data member QList<QNodeIdTypePair>
    #      Qt3DCore::QDestructionIdAndTypeCollector::m_subtreeIdsAndTypes
    self.uglySide.call(
        'ritual_set_8Qt3DCore30QDestructionIdAndTypeCollector20m_subtreeIds'
        'AndTypes',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDestructionIdAndTypeCollector:
    """
    Gives a new Qt3DCore::QDestructionIdAndTypeCollector made by Qt's copy
    constructor: a C++ Qt3DCore::QDestructionIdAndTypeCollector of its own,
    which Python owns, holding what this one holds.
    """
    return QDestructionIdAndTypeCollector(self)

  def __deepcopy__(self, memo: dict) -> QDestructionIdAndTypeCollector:
    """As '__copy__': C++ copies a Qt3DCore::QDestructionIdAndTypeCollector whole."""
    return QDestructionIdAndTypeCollector(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def __init__(self, rootNode: Optional[Qt3DCore.QNode]) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QDestructionIdAndTypeCollector::
    QDestructionIdAndTypeCollector(QNode *rootNode)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qdestructionidandtypecollector.html

    Parameters
    ----------

    rootNode : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DCore::QDestructionIdAndTypeCollector::
    #      QDestructionIdAndTypeCollector(QNode *rootNode)
    self._noteCreation(
        QDestructionIdAndTypeCollector, lambda: Rituals.callFrom(
            'Qt3DCore',
            'ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollectorC1EPNS_5QNod'
            'eE',
            self._addressOf(rootNode),
        ))

  @overload(THIS)
  def __init__(self, other: QDestructionIdAndTypeCollector) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QDestructionIdAndTypeCollector::
    QDestructionIdAndTypeCollector(const
    Qt3DCore::QDestructionIdAndTypeCollector &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qdestructionidandtypecollector.html

    Parameters
    ----------

    other : QDestructionIdAndTypeCollector
      Passed on as a value: Qt reads the C++
      Qt3DCore::QDestructionIdAndTypeCollector, which stays Python's own.
    """
    #  Qt3DCore::QDestructionIdAndTypeCollector::
    #      QDestructionIdAndTypeCollector(const
    #      Qt3DCore::QDestructionIdAndTypeCollector &other)
    self._noteCreation(
        QDestructionIdAndTypeCollector, lambda: Rituals.callFrom(
            'Qt3DCore',
            'ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollectorC1ERKS0_',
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

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def collectIdAndType(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QDestructionIdAndTypeCollector::collectIdAndType(QNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qdestructionidandtypecollector.html

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QDestructionIdAndTypeCollector::collectIdAndType(QNode
    #      *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore30QDestructionIdAndTypeCollector16collectIdAndTy'
        'peEPNS_5QNodeE',
        self._addressOf(node),
    )
