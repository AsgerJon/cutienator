"""
QQuickStatePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickstate_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickStatePrivate to be private: it declares the class in a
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
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from ..QtQml import QQmlGuardImpl
  from . import QQuickState, QQuickStateAction, QQuickStateOperation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickStateOperation = WAIT['QQuickStateOperation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStatePrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickStatePrivate: a plain Python object standing in
  front of one C++ QQuickStatePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickStatePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickStatePrivate that has a ritual and that Python
  can call so far, 9 names in all: 'q_func', 'operations_append',
  'operations_clear', 'operations_count', 'operations_at',
  'operations_replace', 'operations_removeLast', 'generateActionList',
  'complete'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QQuickStatePrivate that Python can read are attributes, 9
  in all: 'name', 'when', 'whenKnown', 'named', 'operations', 'reverting',
  'extends', 'inState', 'group'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickState *QQuickStatePrivate::q_func() const': takes in
    Python what 'QQuickState *QQuickStatePrivate::q_func()' takes.
  - Qt's 'reads the data member SimpleActionList
    QQuickStatePrivate::revertList': a list of 'QQuickSimpleAction', whose
    class has no rituals of that list, so its cute class makes no kind of
    list of it.

  What to expect
  --------------

  - The C++ QQuickStatePrivate is created at the first use, not by
    'QQuickStatePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickStatePrivate.
  """

  #  The classes Qt writes inside QQuickStatePrivate, each a class in here as
  #  in C++.

  class OperationGuard(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickStatePrivate::OperationGuard: a plain Python
    object standing in front of one C++ QQuickStatePrivate::OperationGuard.

    C++ hands a QQuickStatePrivate::OperationGuard around as a copy, so every
    C++ QQuickStatePrivate::OperationGuard behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQuickStatePrivate::OperationGuard that has a
    ritual and that Python can call so far, 1 name in all:
    'objectDestroyedImpl'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QQuickStatePrivate::OperationGuard
    that Python can read are attributes, 1 in all: 'list'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickStatePrivate::OperationGuard::~OperationGuard()': the
      destructor: Python removes its C++ QQuickStatePrivate::OperationGuard
      by it, and has no other use for it.
    - Qt's 'writes the data member QList<OperationGuard> *
      QQuickStatePrivate::OperationGuard::list': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickStatePrivate::OperationGuard is created at the first use,
      not by 'QQuickStatePrivate::OperationGuard(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickStatePrivate::OperationGuard back gives a
      copy the ritual made for Python, in a new cute
      QQuickStatePrivate::OperationGuard.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QObject = WAIT['QObject']
      QQmlGuardImpl = WAIT['QQmlGuardImpl']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QQmlGuardImpl)
    @overload(NoneType)
    def objectDestroyedImpl(guard: Optional[QQmlGuardImpl]) -> None:
      """
      Calls Qt's 'void
      QQuickStatePrivate::OperationGuard::objectDestroyedImpl(QQmlGuardImpl
      *guard)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickstateprivate-operationguard.html

      Parameters
      ----------

      guard : Optional[QQmlGuardImpl]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QQuickStatePrivate::OperationGuard::objectDestroyedImpl(
      #      QQmlGuardImpl *guard)
      Rituals.callFrom(
          'QtQuick',
          'ritual_ZN18QQuickStatePrivate14OperationGuard19objectDestroyedIm'
          'plEP13QQmlGuardImpl',
          CuteMixin._addressOf(guard),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickStatePrivate::OperationGuard'

    #  Qt's '~QQuickStatePrivate::OperationGuard()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickStatePrivate::OperationGuard
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QQuickStatePrivate14OperationGuardD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickStatePrivate::OperationGuard, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    list = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @list.GET
    def _getList(self) -> Optional[int]:
      """
      Reads Qt's data member 'QList<QQuickStatePrivate::OperationGuard> *
      QQuickStatePrivate::OperationGuard::list'.
      """
      #  reads the data member QList<OperationGuard> *
      #      QQuickStatePrivate::OperationGuard::list
      return self.uglySide.call(
          'ritual_get_18QQuickStatePrivate14OperationGuard4list',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OperationGuard:
      """
      Gives a new QQuickStatePrivate::OperationGuard made by Qt's copy
      constructor: a C++ QQuickStatePrivate::OperationGuard of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickStatePrivate.OperationGuard(self)

    def __deepcopy__(self, memo: dict) -> OperationGuard:
      """As '__copy__': C++ copies a QQuickStatePrivate::OperationGuard whole."""
      return QQuickStatePrivate.OperationGuard(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QQuickStatePrivate.OperationGuard) -> None:
      """
      Notes what was given, for Qt's
      'QQuickStatePrivate::OperationGuard::OperationGuard(const
      QQuickStatePrivate::OperationGuard &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickstateprivate-operationguard.html

      Parameters
      ----------

      other : QQuickStatePrivate.OperationGuard
        Passed on as a value: Qt reads the C++
        QQuickStatePrivate::OperationGuard, which stays Python's own.
      """
      #  QQuickStatePrivate::OperationGuard::OperationGuard(const
      #      QQuickStatePrivate::OperationGuard &other)
      self._noteCreation(
          QQuickStatePrivate.OperationGuard, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN18QQuickStatePrivate14OperationGuardC1ERKS0_',
              self._valueOf(other),
          ))

    @overload(QObject, int)
    @overload(QObject, NoneType)
    @overload(NoneType, int)
    @overload(NoneType, NoneType)
    def __init__(self, obj: Optional[QObject], l: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QQuickStatePrivate::OperationGuard::OperationGuard(QObject *obj,
      QList<OperationGuard> *l)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickstateprivate-operationguard.html

      Parameters
      ----------

      obj : Optional[QObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      l : Optional[int]
        The address of a 'QList<QQuickStatePrivate::OperationGuard>', which
        no cute class stands for, as a number: an int, passed on as it is.
        None is passed on as no address.
      """
      #  QQuickStatePrivate::OperationGuard::OperationGuard(QObject *obj,
      #      QList<OperationGuard> *l)
      self._noteCreation(
          QQuickStatePrivate.OperationGuard, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN18QQuickStatePrivate14OperationGuardC1EP7QObjectP5Q'
              'ListIS0_E',
              self._addressOf(obj, 'QObject'), l,
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QQuickStatePrivate::OperationGuard>': the list of
  #  QQuickStatePrivate::OperationGuard, which 'QList[OperationGuard]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QQuickStatePrivate::OperationGuard.
  QList.createSpecialization(
      OperationGuard, 'value',
      make='ritual_list_make_QQuickStatePrivate__OperationGuard',
      add='ritual_list_add_QQuickStatePrivate__OperationGuard',
      size='ritual_list_size_QQuickStatePrivate__OperationGuard',
      at='ritual_list_at_QQuickStatePrivate__OperationGuard',
      drop='ritual_list_drop_QQuickStatePrivate__OperationGuard',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, QQuickStateOperation)
  @overload(int, NoneType)
  @overload(NoneType, QQuickStateOperation)
  @overload(NoneType, NoneType)
  def operations_append(
      prop: Optional[int],
      op: Optional[QQuickStateOperation],
  ) -> None:
    """
    Calls Qt's 'void QQuickStatePrivate::operations_append(
    QQmlListProperty<QQuickStateOperation> *prop, QQuickStateOperation *op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#operations_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickStateOperation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    op : Optional[QQuickStateOperation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStatePrivate::operations_append(
    #      QQmlListProperty<QQuickStateOperation> *prop, QQuickStateOperation
    #      *op)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickStatePrivate17operations_appendEP16QQmlListProper'
        'tyI20QQuickStateOperationEPS1_',
        prop, CuteMixin._addressOf(op),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def operations_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuickStatePrivate::operations_clear(
    QQmlListProperty<QQuickStateOperation> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#operations_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickStateOperation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickStatePrivate::operations_clear(
    #      QQmlListProperty<QQuickStateOperation> *prop)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickStatePrivate16operations_clearEP16QQmlListPropert'
        'yI20QQuickStateOperationE',
        prop,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def operations_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuickStatePrivate::operations_count(
    QQmlListProperty<QQuickStateOperation> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#operations_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickStateOperation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickStatePrivate::operations_count(
    #      QQmlListProperty<QQuickStateOperation> *prop)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickStatePrivate16operations_countEP16QQmlListPropert'
        'yI20QQuickStateOperationE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def operations_at(
      prop: Optional[int],
      index: int,
  ) -> Optional[QQuickStateOperation]:
    """
    Calls Qt's 'QQuickStateOperation
    *QQuickStatePrivate::operations_at(QQmlListProperty<QQuickStateOperation>
    *prop, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#operations_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickStateOperation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickStateOperation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStateOperation *QQuickStatePrivate::operations_at(
    #      QQmlListProperty<QQuickStateOperation> *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickStatePrivate13operations_atEP16QQmlListPropertyI2'
        '0QQuickStateOperationEx',
        prop, index,
    )
    from . import QQuickStateOperation
    return QQuickStateOperation._cuteAt(address)

  @staticmethod
  @overload(int, int, QQuickStateOperation)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuickStateOperation)
  @overload(NoneType, int, NoneType)
  def operations_replace(
      prop: Optional[int],
      index: int,
      op: Optional[QQuickStateOperation],
  ) -> None:
    """
    Calls Qt's 'void QQuickStatePrivate::operations_replace(
    QQmlListProperty<QQuickStateOperation> *prop, qsizetype index,
    QQuickStateOperation *op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#operations_replace

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickStateOperation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    op : Optional[QQuickStateOperation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickStatePrivate::operations_replace(
    #      QQmlListProperty<QQuickStateOperation> *prop, qsizetype index,
    #      QQuickStateOperation *op)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickStatePrivate18operations_replaceEP16QQmlListPrope'
        'rtyI20QQuickStateOperationExPS1_',
        prop, index, CuteMixin._addressOf(op),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def operations_removeLast(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuickStatePrivate::operations_removeLast(
    QQmlListProperty<QQuickStateOperation> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#operations_removeLast

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickStateOperation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickStatePrivate::operations_removeLast(
    #      QQmlListProperty<QQuickStateOperation> *prop)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN18QQuickStatePrivate21operations_removeLastEP16QQmlListPr'
        'opertyI20QQuickStateOperationE',
        prop,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStatePrivate'

  #  A C++ QQuickStatePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickStatePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStatePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  when = Field()
  whenKnown = Field()
  named = Field()
  operations = Field()
  reverting = Field()
  extends = Field()
  inState = Field()
  group = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQuickStatePrivate::name'.
    """
    #  reads the data member QString QQuickStatePrivate::name
    return self.uglySide.call('ritual_get_18QQuickStatePrivate4name')

  @when.GET
  def _getWhen(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStatePrivate::when'.
    """
    #  reads the data member bool QQuickStatePrivate::when
    return self.uglySide.call('ritual_get_18QQuickStatePrivate4when')

  @whenKnown.GET
  def _getWhenKnown(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStatePrivate::whenKnown'.
    """
    #  reads the data member bool QQuickStatePrivate::whenKnown
    return self.uglySide.call('ritual_get_18QQuickStatePrivate9whenKnown')

  @named.GET
  def _getNamed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStatePrivate::named'.
    """
    #  reads the data member bool QQuickStatePrivate::named
    return self.uglySide.call('ritual_get_18QQuickStatePrivate5named')

  @operations.GET
  def _getOperations(self) -> QList[OperationGuard]:
    """
    Reads Qt's data member 'QList<QQuickStatePrivate::OperationGuard>
    QQuickStatePrivate::operations' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickStatePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<OperationGuard>
    #      QQuickStatePrivate::operations
    address = self.uglySide.call(
        'ritual_get_18QQuickStatePrivate10operations',
    )
    return QList[QQuickStatePrivate.OperationGuard]._cuteInside(address, self)

  @reverting.GET
  def _getReverting(self) -> QList[QQuickRevertAction]:
    """
    Reads Qt's data member 'QList<QQuickRevertAction>
    QQuickStatePrivate::reverting' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickStatePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickRevertAction>
    #      QQuickStatePrivate::reverting
    address = self.uglySide.call('ritual_get_18QQuickStatePrivate9reverting')
    from . import QQuickRevertAction
    return QList[QQuickRevertAction]._cuteInside(address, self)

  @extends.GET
  def _getExtends(self) -> str:
    """
    Reads Qt's data member 'QString QQuickStatePrivate::extends'.
    """
    #  reads the data member QString QQuickStatePrivate::extends
    return self.uglySide.call('ritual_get_18QQuickStatePrivate7extends')

  @inState.GET
  def _getInState(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStatePrivate::inState'.
    """
    #  reads the data member bool QQuickStatePrivate::inState
    return self.uglySide.call('ritual_get_18QQuickStatePrivate7inState')

  @group.GET
  def _getGroup(self) -> Optional[QQuickStateGroup]:
    """
    Reads Qt's data member 'QQuickStateGroup * QQuickStatePrivate::group'.
    """
    #  reads the data member QQuickStateGroup * QQuickStatePrivate::group
    address = self.uglySide.call('ritual_get_18QQuickStatePrivate5group')
    from . import QQuickStateGroup
    return QQuickStateGroup._cuteAt(address)

  def generateActionList(self) -> QList[QQuickStateAction]:
    """
    Calls Qt's 'QQuickStateOperation::ActionList
    QQuickStatePrivate::generateActionList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#generateActionList

    Returns
    -------

    QList[QQuickStateAction]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QQuickStateOperation::ActionList
    #      QQuickStatePrivate::generateActionList() const
    address = self.uglySide.call(
        'ritual_ZNK18QQuickStatePrivate18generateActionListEv',
    )
    from . import QQuickStateAction
    return QList[QQuickStateAction]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickStatePrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQuickStatePrivate::name
    self.uglySide.call('ritual_set_18QQuickStatePrivate4name', value)

  @when.SET
  def _setWhen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStatePrivate::when'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('when', value, bool)
    #  writes the data member bool QQuickStatePrivate::when
    self.uglySide.call('ritual_set_18QQuickStatePrivate4when', value)

  @whenKnown.SET
  def _setWhenKnown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStatePrivate::whenKnown'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('whenKnown', value, bool)
    #  writes the data member bool QQuickStatePrivate::whenKnown
    self.uglySide.call('ritual_set_18QQuickStatePrivate9whenKnown', value)

  @named.SET
  def _setNamed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStatePrivate::named'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('named', value, bool)
    #  writes the data member bool QQuickStatePrivate::named
    self.uglySide.call('ritual_set_18QQuickStatePrivate5named', value)

  @operations.SET
  def _setOperations(self, value: QList[OperationGuard]) -> None:
    """
    Writes Qt's data member 'QList<QQuickStatePrivate::OperationGuard>
    QQuickStatePrivate::operations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStatePrivate.OperationGuard](value)
    if not isinstance(value, QList[QQuickStatePrivate.OperationGuard]):
      raise TypeException(
          'operations', value, QList[QQuickStatePrivate.OperationGuard])
    #  writes the data member QList<OperationGuard>
    #      QQuickStatePrivate::operations
    self.uglySide.call(
        'ritual_set_18QQuickStatePrivate10operations', self._valueOf(value),
    )

  @reverting.SET
  def _setReverting(self, value: QList[QQuickRevertAction]) -> None:
    """
    Writes Qt's data member 'QList<QQuickRevertAction>
    QQuickStatePrivate::reverting'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickRevertAction
    if isinstance(value, (list, tuple)):
      value = QList[QQuickRevertAction](value)
    if not isinstance(value, QList[QQuickRevertAction]):
      raise TypeException('reverting', value, QList[QQuickRevertAction])
    #  writes the data member QList<QQuickRevertAction>
    #      QQuickStatePrivate::reverting
    self.uglySide.call(
        'ritual_set_18QQuickStatePrivate9reverting', self._valueOf(value),
    )

  @extends.SET
  def _setExtends(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickStatePrivate::extends'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('extends', value, str)
    #  writes the data member QString QQuickStatePrivate::extends
    self.uglySide.call('ritual_set_18QQuickStatePrivate7extends', value)

  @inState.SET
  def _setInState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStatePrivate::inState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inState', value, bool)
    #  writes the data member bool QQuickStatePrivate::inState
    self.uglySide.call('ritual_set_18QQuickStatePrivate7inState', value)

  @group.SET
  def _setGroup(self, value: QQuickStateGroup) -> None:
    """
    Writes Qt's data member 'QQuickStateGroup * QQuickStatePrivate::group'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickStateGroup
    if not isinstance(value, (QQuickStateGroup, NoneType)):
      raise TypeException('group', value, QQuickStateGroup, NoneType)
    #  writes the data member QQuickStateGroup * QQuickStatePrivate::group
    self.uglySide.call(
        'ritual_set_18QQuickStatePrivate5group', self._addressOf(value),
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
    'QQuickStatePrivate::QQuickStatePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstateprivate.html#QQuickStatePrivate
    """
    #  QQuickStatePrivate::QQuickStatePrivate()
    self._noteCreation(QQuickStatePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickStatePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickState]:
    """
    Calls Qt's 'QQuickState *QQuickStatePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstateprivate.html#q_func

    Returns
    -------

    Optional[QQuickState]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickState *QQuickStatePrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QQuickStatePrivate6q_funcEv')
    from . import QQuickState
    return QQuickState._cuteAt(address)

  def complete(self) -> None:
    """
    Calls Qt's 'void QQuickStatePrivate::complete()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstateprivate.html#complete
    """
    #  void QQuickStatePrivate::complete()
    self.uglySide.call('ritual_ZN18QQuickStatePrivate8completeEv')
