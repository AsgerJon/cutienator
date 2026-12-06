"""
QQmlSorterCompositorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlsortercompositor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlSorterCompositorPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlSorterBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlSorterBase, QQmlSorterCompositor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlSorterBase = WAIT['QQmlSorterBase']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlSorterCompositorPrivate(QQmlSorterBasePrivate):
  """
  The cute side of Qt's QQmlSorterCompositorPrivate: a plain Python object
  standing in front of one C++ QQmlSorterCompositorPrivate.

  It is built on the cute 'QQmlSorterBasePrivate', as Qt's
  QQmlSorterCompositorPrivate is built on Qt's QQmlSorterBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlSorterCompositorPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'q_func', 'init',
  'setPrimarySorter', 'primarySorter', 'resetPrimarySorter'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlSorterCompositorPrivate that Python can read are attributes, 4 in all:
  'm_sorters', 'm_effectiveSorters', 'm_sfpmModel', 'm_primarySorter'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlSorterCompositor *QQmlSorterCompositorPrivate::q_func()
    const': takes in Python what 'QQmlSorterCompositor
    *QQmlSorterCompositorPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQmlSorterBase>
    QQmlSorterCompositorPrivate::m_primarySorter': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlSorterCompositorPrivate is created at the first use, not by
    'QQmlSorterCompositorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlSorterCompositorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSorterCompositorPrivate'

  #  A C++ QQmlSorterCompositorPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlSorterCompositorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSorterCompositorPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sorters = Field()
  m_effectiveSorters = Field()
  m_sfpmModel = Field()
  m_primarySorter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sorters.GET
  def _getM_sorters(self) -> QList[QQmlSorterBase]:
    """
    Reads Qt's data member 'QList<QQmlSorterBase *>
    QQmlSorterCompositorPrivate::m_sorters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlSorterCompositorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlSorterBase *>
    #      QQmlSorterCompositorPrivate::m_sorters
    address = self.uglySide.call(
        'ritual_get_27QQmlSorterCompositorPrivate9m_sorters',
    )
    from . import QQmlSorterBase
    return QList[QQmlSorterBase]._cuteInside(address, self)

  @m_effectiveSorters.GET
  def _getM_effectiveSorters(self) -> QList[QQmlSorterBase]:
    """
    Reads Qt's data member 'QList<QQmlSorterBase *>
    QQmlSorterCompositorPrivate::m_effectiveSorters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlSorterCompositorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlSorterBase *>
    #      QQmlSorterCompositorPrivate::m_effectiveSorters
    address = self.uglySide.call(
        'ritual_get_27QQmlSorterCompositorPrivate18m_effectiveSorters',
    )
    from . import QQmlSorterBase
    return QList[QQmlSorterBase]._cuteInside(address, self)

  @m_sfpmModel.GET
  def _getM_sfpmModel(self) -> Optional[QQmlSortFilterProxyModel]:
    """
    Reads Qt's data member 'QQmlSortFilterProxyModel *
    QQmlSorterCompositorPrivate::m_sfpmModel'.
    """
    #  reads the data member QQmlSortFilterProxyModel *
    #      QQmlSorterCompositorPrivate::m_sfpmModel
    address = self.uglySide.call(
        'ritual_get_27QQmlSorterCompositorPrivate11m_sfpmModel',
    )
    from . import QQmlSortFilterProxyModel
    return QQmlSortFilterProxyModel._cuteAt(address)

  @m_primarySorter.GET
  def _getM_primarySorter(self) -> Optional[QQmlSorterBase]:
    """
    Reads Qt's data member 'QPointer<QQmlSorterBase>
    QQmlSorterCompositorPrivate::m_primarySorter'.
    """
    #  reads the data member QPointer<QQmlSorterBase>
    #      QQmlSorterCompositorPrivate::m_primarySorter
    address = self.uglySide.call(
        'ritual_get_27QQmlSorterCompositorPrivate15m_primarySorter',
    )
    from . import QQmlSorterBase
    return QQmlSorterBase._cuteAt(address)

  def primarySorter(self) -> Optional[QQmlSorterBase]:
    """
    Calls Qt's 'QPointer<QQmlSorterBase>
    QQmlSorterCompositorPrivate::primarySorter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortercompositorprivate.html#primarySorter

    Returns
    -------

    Optional[QQmlSorterBase]
      The cute object standing for the object Qt points at, which stays Qt's;
      None when it points at none.
    """
    #  QPointer<QQmlSorterBase> QQmlSorterCompositorPrivate::primarySorter()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK27QQmlSorterCompositorPrivate13primarySorterEv',
    )
    from . import QQmlSorterBase
    return QQmlSorterBase._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sorters.SET
  def _setM_sorters(self, value: QList[QQmlSorterBase]) -> None:
    """
    Writes Qt's data member 'QList<QQmlSorterBase *>
    QQmlSorterCompositorPrivate::m_sorters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlSorterBase
    if isinstance(value, (list, tuple)):
      value = QList[QQmlSorterBase](value)
    if not isinstance(value, QList[QQmlSorterBase]):
      raise TypeException('m_sorters', value, QList[QQmlSorterBase])
    #  writes the data member QList<QQmlSorterBase *>
    #      QQmlSorterCompositorPrivate::m_sorters
    self.uglySide.call(
        'ritual_set_27QQmlSorterCompositorPrivate9m_sorters',
        self._valueOf(value),
    )

  @m_effectiveSorters.SET
  def _setM_effectiveSorters(self, value: QList[QQmlSorterBase]) -> None:
    """
    Writes Qt's data member 'QList<QQmlSorterBase *>
    QQmlSorterCompositorPrivate::m_effectiveSorters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlSorterBase
    if isinstance(value, (list, tuple)):
      value = QList[QQmlSorterBase](value)
    if not isinstance(value, QList[QQmlSorterBase]):
      raise TypeException('m_effectiveSorters', value, QList[QQmlSorterBase])
    #  writes the data member QList<QQmlSorterBase *>
    #      QQmlSorterCompositorPrivate::m_effectiveSorters
    self.uglySide.call(
        'ritual_set_27QQmlSorterCompositorPrivate18m_effectiveSorters',
        self._valueOf(value),
    )

  @m_sfpmModel.SET
  def _setM_sfpmModel(self, value: QQmlSortFilterProxyModel) -> None:
    """
    Writes Qt's data member 'QQmlSortFilterProxyModel *
    QQmlSorterCompositorPrivate::m_sfpmModel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlSortFilterProxyModel
    if not isinstance(value, (QQmlSortFilterProxyModel, NoneType)):
      raise TypeException(
          'm_sfpmModel', value, QQmlSortFilterProxyModel, NoneType)
    #  writes the data member QQmlSortFilterProxyModel *
    #      QQmlSorterCompositorPrivate::m_sfpmModel
    self.uglySide.call(
        'ritual_set_27QQmlSorterCompositorPrivate11m_sfpmModel',
        self._addressOf(value),
    )

  @overload(QQmlSorterBase)
  @overload(NoneType)
  def setPrimarySorter(self, sorter: Optional[QQmlSorterBase]) -> None:
    """
    Calls Qt's 'void
    QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase *sorter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortercompositorprivate.html#setPrimarySorter

    Parameters
    ----------

    sorter : Optional[QQmlSorterBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase
    #      *sorter)
    self.uglySide.call(
        'ritual_ZN27QQmlSorterCompositorPrivate16setPrimarySorterEP14QQmlSo'
        'rterBase',
        self._addressOf(sorter),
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
    Notes what was given, for Qt's
    'QQmlSorterCompositorPrivate::QQmlSorterCompositorPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortercompositorprivate.html
    """
    #  QQmlSorterCompositorPrivate::QQmlSorterCompositorPrivate()
    self._noteCreation(QQmlSorterCompositorPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN27QQmlSorterCompositorPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlSorterCompositor]:
    """
    Calls Qt's 'QQmlSorterCompositor *QQmlSorterCompositorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortercompositorprivate.html#q_func

    Returns
    -------

    Optional[QQmlSorterCompositor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlSorterCompositor *QQmlSorterCompositorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQmlSorterCompositorPrivate6q_funcEv',
    )
    from . import QQmlSorterCompositor
    return QQmlSorterCompositor._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQmlSorterCompositorPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortercompositorprivate.html#init
    """
    #  void QQmlSorterCompositorPrivate::init()
    self.uglySide.call('ritual_ZN27QQmlSorterCompositorPrivate4initEv')

  def resetPrimarySorter(self) -> None:
    """
    Calls Qt's 'void QQmlSorterCompositorPrivate::resetPrimarySorter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsortercompositorprivate.html
    """
    #  void QQmlSorterCompositorPrivate::resetPrimarySorter()
    self.uglySide.call(
        'ritual_ZN27QQmlSorterCompositorPrivate18resetPrimarySorterEv',
    )
