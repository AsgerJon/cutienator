"""
QQmlDelayedCallQueue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldelayedcallqueue_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlDelayedCallQueue to be private: it declares the class in a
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
from ..QtCore import QList, QObject
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QQmlV4Function
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlV4Function = WAIT['QQmlV4Function']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDelayedCallQueue(QObject):
  """
  The cute side of Qt's QQmlDelayedCallQueue: a plain Python object standing
  in front of one C++ QQmlDelayedCallQueue.

  It is built on the cute 'QObject', as Qt's QQmlDelayedCallQueue is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlDelayedCallQueue that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject',
  'addUniquelyAndExecuteLater', 'ticked', 'storeAnyArguments',
  'executeAllExpired_Later'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQmlDelayedCallQueue that Python can read are attributes, 4 in all:
  'm_engine', 'm_delayedFunctionCalls', 'm_tickedMethod',
  'm_callbackOutstanding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlDelayedCallQueue::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlDelayedCallQueue::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlDelayedCallQueue::~QQmlDelayedCallQueue()': the destructor:
    Python never removes a C++ QQmlDelayedCallQueue.

  What has no ritual
  ------------------

  5 of the 13 functions Qt declares: 3 leans on 'QQmlDelayedCallQueue; 2 not
  a gap.

  What to expect
  --------------

  - The C++ QQmlDelayedCallQueue is created at the first use, not by
    'QQmlDelayedCallQueue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDelayedCallQueue.
  - Qt tells when it has removed the C++ QQmlDelayedCallQueue. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQmlDelayedCallQueue that has no cute function yet,
    '__init__', 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QQmlDelayedCallQueue, each a class in here
  #  as in C++.

  class DelayedFunctionCall(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlDelayedCallQueue::DelayedFunctionCall: a plain
    Python object standing in front of one C++
    QQmlDelayedCallQueue::DelayedFunctionCall.

    C++ hands a QQmlDelayedCallQueue::DelayedFunctionCall around as a copy,
    so every C++ QQmlDelayedCallQueue::DelayedFunctionCall behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlDelayedCallQueue::DelayedFunctionCall that has
    a ritual and that Python can call so far, 1 name in all: 'execute'. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QQmlDelayedCallQueue::DelayedFunctionCall that Python can read are
    attributes, 3 in all: 'm_function', 'm_args', 'm_guarded'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlDelayedCallQueue::DelayedFunctionCall::~DelayedFunctionCall()':
      the destructor: Python removes its C++
      QQmlDelayedCallQueue::DelayedFunctionCall by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlDelayedCallQueue::DelayedFunctionCall is created at the
      first use, not by 'QQmlDelayedCallQueue::DelayedFunctionCall(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlDelayedCallQueue::DelayedFunctionCall back
      gives a copy the ritual made for Python, in a new cute
      QQmlDelayedCallQueue::DelayedFunctionCall.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlDelayedCallQueue::DelayedFunctionCall'

    #  What C++ makes a QQmlDelayedCallQueue::DelayedFunctionCall of,
    #  unasked, where a QQmlDelayedCallQueue::DelayedFunctionCall is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QQmlDelayedCallQueue::DelayedFunctionCall is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('QV4.PersistentValue',)

    #  Qt's '~QQmlDelayedCallQueue::DelayedFunctionCall()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlDelayedCallQueue::DelayedFunctionCall behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN20QQmlDelayedCallQueue19DelayedFunctionCallD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlDelayedCallQueue::DelayedFunctionCall,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    m_function = Field()
    m_args = Field()
    m_guarded = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_function.GET
    def _getM_function(self) -> QV4.PersistentValue:
      """
      Reads Qt's data member 'QV4::PersistentValue
      QQmlDelayedCallQueue::DelayedFunctionCall::m_function' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQmlDelayedCallQueue::DelayedFunctionCall. It keeps this
      object alive while it is held.
      """
      #  reads the data member QV4::PersistentValue
      #      QQmlDelayedCallQueue::DelayedFunctionCall::m_function
      address = self.uglySide.call(
          'ritual_get_20QQmlDelayedCallQueue19DelayedFunctionCall10m_functi'
          'on',
      )
      return QV4.PersistentValue._cuteInside(address, self)

    @m_args.GET
    def _getM_args(self) -> QV4.PersistentValue:
      """
      Reads Qt's data member 'QV4::PersistentValue
      QQmlDelayedCallQueue::DelayedFunctionCall::m_args' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlDelayedCallQueue::DelayedFunctionCall. It keeps this
      object alive while it is held.
      """
      #  reads the data member QV4::PersistentValue
      #      QQmlDelayedCallQueue::DelayedFunctionCall::m_args
      address = self.uglySide.call(
          'ritual_get_20QQmlDelayedCallQueue19DelayedFunctionCall6m_args',
      )
      return QV4.PersistentValue._cuteInside(address, self)

    @m_guarded.GET
    def _getM_guarded(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlDelayedCallQueue::DelayedFunctionCall::m_guarded'.
      """
      #  reads the data member bool
      #      QQmlDelayedCallQueue::DelayedFunctionCall::m_guarded
      return self.uglySide.call(
          'ritual_get_20QQmlDelayedCallQueue19DelayedFunctionCall9m_guarded',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_function.SET
    def _setM_function(self, value: QV4.PersistentValue) -> None:
      """
      Writes Qt's data member 'QV4::PersistentValue
      QQmlDelayedCallQueue::DelayedFunctionCall::m_function'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.PersistentValue):
        raise TypeException('m_function', value, QV4.PersistentValue)
      #  writes the data member QV4::PersistentValue
      #      QQmlDelayedCallQueue::DelayedFunctionCall::m_function
      self.uglySide.call(
          'ritual_set_20QQmlDelayedCallQueue19DelayedFunctionCall10m_functi'
          'on',
          self._valueOf(value),
      )

    @m_args.SET
    def _setM_args(self, value: QV4.PersistentValue) -> None:
      """
      Writes Qt's data member 'QV4::PersistentValue
      QQmlDelayedCallQueue::DelayedFunctionCall::m_args'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.PersistentValue):
        raise TypeException('m_args', value, QV4.PersistentValue)
      #  writes the data member QV4::PersistentValue
      #      QQmlDelayedCallQueue::DelayedFunctionCall::m_args
      self.uglySide.call(
          'ritual_set_20QQmlDelayedCallQueue19DelayedFunctionCall6m_args',
          self._valueOf(value),
      )

    @m_guarded.SET
    def _setM_guarded(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlDelayedCallQueue::DelayedFunctionCall::m_guarded'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_guarded', value, bool)
      #  writes the data member bool
      #      QQmlDelayedCallQueue::DelayedFunctionCall::m_guarded
      self.uglySide.call(
          'ritual_set_20QQmlDelayedCallQueue19DelayedFunctionCall9m_guarded',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DelayedFunctionCall:
      """
      Gives a new QQmlDelayedCallQueue::DelayedFunctionCall made by Qt's copy
      constructor: a C++ QQmlDelayedCallQueue::DelayedFunctionCall of its
      own, which Python owns, holding what this one holds.
      """
      return QQmlDelayedCallQueue.DelayedFunctionCall(self)

    def __deepcopy__(self, memo: dict) -> DelayedFunctionCall:
      """As '__copy__': C++ copies a QQmlDelayedCallQueue::DelayedFunctionCall whole."""
      return QQmlDelayedCallQueue.DelayedFunctionCall(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelayedcallqueue-delayedfunctioncall.html
      """
      #  QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall()
      self._noteCreation(
          QQmlDelayedCallQueue.DelayedFunctionCall, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN20QQmlDelayedCallQueue19DelayedFunctionCallC1Ev',
          ))

    @overload(WAIT['QV4.PersistentValue'])
    def __init__(self, function: QV4.PersistentValue) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall(QV4::
      PersistentValue function)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelayedcallqueue-delayedfunctioncall.html

      Parameters
      ----------

      function : QV4.PersistentValue
        Passed on as a value: Qt reads the C++ QV4::PersistentValue, which
        stays Python's own.
      """
      #  QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall(
      #      QV4::PersistentValue function)
      self._noteCreation(
          QQmlDelayedCallQueue.DelayedFunctionCall, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN20QQmlDelayedCallQueue19DelayedFunctionCallC1EN3QV4'
              '15PersistentValueE',
              self._valueOf(function),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlDelayedCallQueue.DelayedFunctionCall,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall(const
      QQmlDelayedCallQueue::DelayedFunctionCall &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelayedcallqueue-delayedfunctioncall.html

      Parameters
      ----------

      other : QQmlDelayedCallQueue.DelayedFunctionCall
        Passed on as a value: Qt reads the C++
        QQmlDelayedCallQueue::DelayedFunctionCall, which stays Python's own.
      """
      #  QQmlDelayedCallQueue::DelayedFunctionCall::DelayedFunctionCall(const
      #      QQmlDelayedCallQueue::DelayedFunctionCall &other)
      self._noteCreation(
          QQmlDelayedCallQueue.DelayedFunctionCall, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN20QQmlDelayedCallQueue19DelayedFunctionCallC1ERKS0_',
              self._valueOf(other),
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

    @overload(WAIT['QV4.ExecutionEngine'])
    @overload(NoneType)
    def execute(self, engine: Optional[QV4.ExecutionEngine]) -> None:
      """
      Calls Qt's 'void
      QQmlDelayedCallQueue::DelayedFunctionCall::execute(QV4::ExecutionEngine
      *engine) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldelayedcallqueue-delayedfunctioncall.html

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QQmlDelayedCallQueue::DelayedFunctionCall::execute(QV4::
      #      ExecutionEngine *engine) const
      self.uglySide.call(
          'ritual_ZNK20QQmlDelayedCallQueue19DelayedFunctionCall7executeEPN'
          '3QV415ExecutionEngineE',
          self._addressOf(engine),
      )

  #  Qt's 'QList<QQmlDelayedCallQueue::DelayedFunctionCall>': the list of
  #  QQmlDelayedCallQueue::DelayedFunctionCall, which
  #  'QList[DelayedFunctionCall]' gives. It is made here, so that there is
  #  one as soon as there can be a QQmlDelayedCallQueue::DelayedFunctionCall.
  QList.createSpecialization(
      DelayedFunctionCall, 'value',
      make='ritual_list_make_QQmlDelayedCallQueue__DelayedFunctionCall',
      add='ritual_list_add_QQmlDelayedCallQueue__DelayedFunctionCall',
      size='ritual_list_size_QQmlDelayedCallQueue__DelayedFunctionCall',
      at='ritual_list_at_QQmlDelayedCallQueue__DelayedFunctionCall',
      drop='ritual_list_drop_QQmlDelayedCallQueue__DelayedFunctionCall',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QV4.ExecutionEngine'], QQmlV4Function)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType)
  @overload(NoneType, QQmlV4Function)
  @overload(NoneType, NoneType)
  def addUniquelyAndExecuteLater(
      engine: Optional[QV4.ExecutionEngine],
      args: Optional[QQmlV4Function],
  ) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue
    QQmlDelayedCallQueue::addUniquelyAndExecuteLater(QV4::ExecutionEngine
    *engine, QQmlV4FunctionPtr args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelayedcallqueue.html

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::ReturnedValue
    #      QQmlDelayedCallQueue::addUniquelyAndExecuteLater(QV4::
    #      ExecutionEngine *engine, QQmlV4FunctionPtr args)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN20QQmlDelayedCallQueue26addUniquelyAndExecuteLaterEPN3QV4'
        '15ExecutionEngineEP14QQmlV4Function',
        CuteMixin._addressOf(engine), CuteMixin._addressOf(args),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDelayedCallQueue'

  #  A C++ QQmlDelayedCallQueue Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDelayedCallQueue'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDelayedCallQueue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_engine = Field()
  m_delayedFunctionCalls = Field()
  m_tickedMethod = Field()
  m_callbackOutstanding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.GET
  def _getM_engine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QQmlDelayedCallQueue::m_engine'.
    """
    #  reads the data member QV4::ExecutionEngine *
    #      QQmlDelayedCallQueue::m_engine
    address = self.uglySide.call(
        'ritual_get_20QQmlDelayedCallQueue8m_engine',
    )
    return QV4.ExecutionEngine._cuteAt(address)

  @m_delayedFunctionCalls.GET
  def _getM_delayedFunctionCalls(self) -> QList[DelayedFunctionCall]:
    """
    Reads Qt's data member 'QList<QQmlDelayedCallQueue::DelayedFunctionCall>
    QQmlDelayedCallQueue::m_delayedFunctionCalls' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlDelayedCallQueue. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DelayedFunctionCall>
    #      QQmlDelayedCallQueue::m_delayedFunctionCalls
    address = self.uglySide.call(
        'ritual_get_20QQmlDelayedCallQueue22m_delayedFunctionCalls',
    )
    return QList[QQmlDelayedCallQueue.DelayedFunctionCall]._cuteInside(address, self)

  @m_tickedMethod.GET
  def _getM_tickedMethod(self) -> QMetaMethod:
    """
    Reads Qt's data member 'QMetaMethod QQmlDelayedCallQueue::m_tickedMethod'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlDelayedCallQueue. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMetaMethod QQmlDelayedCallQueue::m_tickedMethod
    address = self.uglySide.call(
        'ritual_get_20QQmlDelayedCallQueue14m_tickedMethod',
    )
    from ..QtCore import QMetaMethod
    return QMetaMethod._cuteInside(address, self)

  @m_callbackOutstanding.GET
  def _getM_callbackOutstanding(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlDelayedCallQueue::m_callbackOutstanding'.
    """
    #  reads the data member bool QQmlDelayedCallQueue::m_callbackOutstanding
    return self.uglySide.call(
        'ritual_get_20QQmlDelayedCallQueue21m_callbackOutstanding',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlDelayedCallQueue::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelayedcallqueue.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlDelayedCallQueue::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQmlDelayedCallQueue10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.SET
  def _setM_engine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QQmlDelayedCallQueue::m_engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('m_engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member QV4::ExecutionEngine *
    #      QQmlDelayedCallQueue::m_engine
    self.uglySide.call(
        'ritual_set_20QQmlDelayedCallQueue8m_engine', self._addressOf(value),
    )

  @m_delayedFunctionCalls.SET
  def _setM_delayedFunctionCalls(
      self,
      value: QList[DelayedFunctionCall],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlDelayedCallQueue::DelayedFunctionCall>
    QQmlDelayedCallQueue::m_delayedFunctionCalls'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDelayedCallQueue.DelayedFunctionCall](value)
    if not isinstance(value, QList[QQmlDelayedCallQueue.DelayedFunctionCall]):
      raise TypeException(
          'm_delayedFunctionCalls', value, QList[QQmlDelayedCallQueue.DelayedFunctionCall])
    #  writes the data member QList<DelayedFunctionCall>
    #      QQmlDelayedCallQueue::m_delayedFunctionCalls
    self.uglySide.call(
        'ritual_set_20QQmlDelayedCallQueue22m_delayedFunctionCalls',
        self._valueOf(value),
    )

  @m_tickedMethod.SET
  def _setM_tickedMethod(self, value: QMetaMethod) -> None:
    """
    Writes Qt's data member 'QMetaMethod
    QQmlDelayedCallQueue::m_tickedMethod'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QMetaMethod
    if not isinstance(value, QMetaMethod):
      raise TypeException('m_tickedMethod', value, QMetaMethod)
    #  writes the data member QMetaMethod
    #      QQmlDelayedCallQueue::m_tickedMethod
    self.uglySide.call(
        'ritual_set_20QQmlDelayedCallQueue14m_tickedMethod',
        self._valueOf(value),
    )

  @m_callbackOutstanding.SET
  def _setM_callbackOutstanding(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlDelayedCallQueue::m_callbackOutstanding'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_callbackOutstanding', value, bool)
    #  writes the data member bool
    #      QQmlDelayedCallQueue::m_callbackOutstanding
    self.uglySide.call(
        'ritual_set_20QQmlDelayedCallQueue21m_callbackOutstanding', value,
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
    Qt's 'QQmlDelayedCallQueue::QQmlDelayedCallQueue()': leans on
    'QQmlDelayedCallQueue::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelayedCallQueue.__init__' has no cute function yet. Qt's "
        "'QQmlDelayedCallQueue::QQmlDelayedCallQueue()': leans on "
        "'QQmlDelayedCallQueue::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def ticked(self) -> None:
    """
    Calls Qt's 'void QQmlDelayedCallQueue::ticked()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelayedcallqueue.html#ticked
    """
    #  void QQmlDelayedCallQueue::ticked()
    self.uglySide.call('ritual_ZN20QQmlDelayedCallQueue6tickedEv')

  @overload(
      DelayedFunctionCall, QQmlV4Function, int, WAIT['QV4.ExecutionEngine'],
  )
  @overload(DelayedFunctionCall, QQmlV4Function, int, NoneType)
  @overload(DelayedFunctionCall, NoneType, int, WAIT['QV4.ExecutionEngine'])
  @overload(DelayedFunctionCall, NoneType, int, NoneType)
  def storeAnyArguments(
      self,
      dfc: DelayedFunctionCall,
      args: Optional[QQmlV4Function],
      offset: int,
      engine: Optional[QV4.ExecutionEngine],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelayedCallQueue::storeAnyArguments(DelayedFunctionCall &dfc,
    QQmlV4FunctionPtr args, int offset, QV4::ExecutionEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelayedcallqueue.html#storeAnyArguments

    Parameters
    ----------

    dfc : DelayedFunctionCall
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelayedCallQueue::storeAnyArguments(DelayedFunctionCall &dfc,
    #      QQmlV4FunctionPtr args, int offset, QV4::ExecutionEngine *engine)
    self.uglySide.call(
        'ritual_ZN20QQmlDelayedCallQueue17storeAnyArgumentsERNS_19DelayedFu'
        'nctionCallEP14QQmlV4FunctioniPN3QV415ExecutionEngineE',
        self._addressOf(dfc), self._addressOf(args), offset,
        self._addressOf(engine),
    )

  def executeAllExpired_Later(self) -> None:
    """
    Calls Qt's 'void QQmlDelayedCallQueue::executeAllExpired_Later()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelayedcallqueue.html#executeAllExpired_Later
    """
    #  void QQmlDelayedCallQueue::executeAllExpired_Later()
    self.uglySide.call(
        'ritual_ZN20QQmlDelayedCallQueue23executeAllExpired_LaterEv',
    )

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelayedCallQueue::init(QV4::ExecutionEngine *a0)': leans
    on 'QQmlDelayedCallQueue::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelayedCallQueue.init' has no cute function yet. Qt's 'void "
        "QQmlDelayedCallQueue::init(QV4::ExecutionEngine *a0)': leans on "
        "'QQmlDelayedCallQueue::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
