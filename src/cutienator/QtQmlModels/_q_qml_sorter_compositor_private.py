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

from ..occult import Rituals
from . import QQmlSorterBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlSorterCompositor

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
  that Python can call so far, 3 names in all: 'q_func', 'init',
  'resetPrimarySorter'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlSorterCompositorPrivate that Python can read
  are attributes, 1 in all: 'm_sfpmModel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlSorterCompositor *QQmlSorterCompositorPrivate::q_func()
    const': takes in Python what 'QQmlSorterCompositor
    *QQmlSorterCompositorPrivate::q_func()' takes.
  - Qt's 'void QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase
    *sorter)': names 'QQmlSorterBase', which has no cute class yet.
  - Qt's 'QPointer<QQmlSorterBase>
    QQmlSorterCompositorPrivate::primarySorter() const': gives a type Python
    has no way to take yet.
  - Qt's 'reads the data member QList<QQmlSorterBase *>
    QQmlSorterCompositorPrivate::m_sorters': a list of 'QQmlSorterBase',
    which has no cute class yet.
  - Qt's 'reads the data member QList<QQmlSorterBase *>
    QQmlSorterCompositorPrivate::m_effectiveSorters': a list of
    'QQmlSorterBase', which has no cute class yet.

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
  - Each name of Qt's QQmlSorterCompositorPrivate that has no cute function
    yet, 'primarySorter', 'setPrimarySorter', holds a function that raises
    'NotImplementedError', and its docstring says why.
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

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSorterCompositorPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sfpmModel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    self._noteCreation(QQmlSorterCompositorPrivate, lambda: Rituals.call(
        'ritual_ZN27QQmlSorterCompositorPrivateC1Ev',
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

  @staticmethod
  def primarySorter(*__, **_) -> Never:
    """
    Qt's 'QPointer<QQmlSorterBase>
    QQmlSorterCompositorPrivate::primarySorter() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlSorterCompositorPrivate.primarySorter' has no cute function "
        "yet. Qt's 'QPointer<QQmlSorterBase> "
        "QQmlSorterCompositorPrivate::primarySorter() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def setPrimarySorter(*__, **_) -> Never:
    """
    Qt's 'void QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase
    *sorter)': names 'QQmlSorterBase', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlSorterCompositorPrivate.setPrimarySorter' has no cute "
        "function yet. Qt's 'void "
        "QQmlSorterCompositorPrivate::setPrimarySorter(QQmlSorterBase "
        "*sorter)': names 'QQmlSorterBase', which has no cute class yet.")
