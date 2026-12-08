"""
QQmlJavaScriptExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljavascriptexpression_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJavaScriptExpression to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaType, QObject
  from . import QPropertyChangeTrigger, QQmlContext, QQmlDelayedError
  from . import QQmlEngine, QQmlError, QQmlSourceLocation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJavaScriptExpression(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJavaScriptExpression: a plain Python object
  standing in front of one C++ QQmlJavaScriptExpression.

  What exists
  -----------

  Every function of Qt's QQmlJavaScriptExpression that has a ritual and that
  Python can call so far, 30 names in all: 'expressionIdentifier',
  'expressionChanged', 'evaluate', 'notifyOnValueChanged',
  'setNotifyOnValueChanged', 'resetNotifyOnValueChanged', 'scopeObject',
  'setScopeObject', 'sourceLocation', 'hasContext', 'hasValidContext',
  'publicContext', 'insertIntoList', 'function', 'setFunction',
  'compilationUnit', 'nextExpression', 'refresh', 'hasError',
  'hasDelayedError', 'error', 'clearError', 'clearActiveGuards',
  'delayedError', 'mustCaptureBindableProperty', 'engine',
  'hasUnresolvedNames', 'needsPropertyChangeTrigger',
  'allocatePropertyChangeTrigger', 'setupFunction'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJavaScriptExpression that Python can read are attributes, 6 in all:
  'm_context', 'm_prevExpression', 'm_nextExpression', 'm_qmlScope',
  'm_v4Function', 'qpropertyChangeTriggers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJavaScriptExpression::~QQmlJavaScriptExpression()': the
    destructor: Python never removes a C++ QQmlJavaScriptExpression.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlJavaScriptExpression::context()
    const': gives a type Python has no way to take yet.
  - Qt's 'void QQmlJavaScriptExpression::setContext(const
    QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QV4::ReturnedValue QQmlJavaScriptExpression::evalFunction(const
    QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope, const QString
    &code, const QString &filename, quint16 line)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'void QQmlJavaScriptExpression::createQmlBinding(const
    QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope, const QString
    &code, const QString &filename, quint16 line)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'void QQmlJavaScriptExpression::setCompilationUnit(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'writes the data member QQmlJavaScriptExpression **
    QQmlJavaScriptExpression::m_prevExpression': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 43 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlJavaScriptExpression is created at the first use, not by
    'QQmlJavaScriptExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJavaScriptExpression.
  - Each name of Qt's QQmlJavaScriptExpression that has no cute function yet,
    'context', 'createQmlBinding', 'evalFunction', 'setCompilationUnit',
    'setContext', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQmlJavaScriptExpression, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class GuardTag(CuteNum):
    """
    The enum 'QQmlJavaScriptExpression::GuardTag' of Qt, with the 2 names Qt
    gives in it.
    """

    NoGuardTag = Kee[int](0)
    NotifyOnValueChanged = Kee[int](1)

  class Tag(CuteNum):
    """
    The enum 'QQmlJavaScriptExpression::Tag' of Qt, with the 2 names Qt gives
    in it.
    """

    NoTag = Kee[int](0)
    InEvaluationLoop = Kee[int](1)

  #  The classes Qt writes inside QQmlJavaScriptExpression, each a class in
  #  here as in C++.

  class DeleteWatcher(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJavaScriptExpression::DeleteWatcher: a plain
    Python object standing in front of one C++
    QQmlJavaScriptExpression::DeleteWatcher.

    C++ hands a QQmlJavaScriptExpression::DeleteWatcher around as a copy, so
    every C++ QQmlJavaScriptExpression::DeleteWatcher behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlJavaScriptExpression::DeleteWatcher that has a
    ritual and that Python can call so far, 1 name in all: 'wasDeleted'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQmlJavaScriptExpression::DeleteWatcher that Python can read are
    attributes, 3 in all: '_c', '_w', '_s'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJavaScriptExpression::DeleteWatcher::~DeleteWatcher()': the
      destructor: Python removes its C++
      QQmlJavaScriptExpression::DeleteWatcher by it, and has no other use for
      it.
    - Qt's 'writes the data member QQmlJavaScriptExpression **
      QQmlJavaScriptExpression::DeleteWatcher::_w': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQmlJavaScriptExpression::DeleteWatcher is created at the first
      use, not by 'QQmlJavaScriptExpression::DeleteWatcher(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJavaScriptExpression::DeleteWatcher back gives
      a copy the ritual made for Python, in a new cute
      QQmlJavaScriptExpression::DeleteWatcher.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlJavaScriptExpression = WAIT['QQmlJavaScriptExpression']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJavaScriptExpression::DeleteWatcher'

    #  What C++ makes a QQmlJavaScriptExpression::DeleteWatcher of, unasked,
    #  where a QQmlJavaScriptExpression::DeleteWatcher is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QQmlJavaScriptExpression::DeleteWatcher is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQmlJavaScriptExpression',)

    #  Qt's '~QQmlJavaScriptExpression::DeleteWatcher()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJavaScriptExpression::DeleteWatcher behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QQmlJavaScriptExpression13DeleteWatcherD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJavaScriptExpression::DeleteWatcher, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    _c = Field()
    _w = Field()
    _s = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_c.GET
    def _getC(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QQmlJavaScriptExpression::DeleteWatcher::_c'.
      """
      #  reads the data member QObject *
      #      QQmlJavaScriptExpression::DeleteWatcher::_c
      address = self.uglySide.call(
          'ritual_get_24QQmlJavaScriptExpression13DeleteWatcher2_c',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    @_w.GET
    def _getW(self) -> Optional[int]:
      """
      Reads Qt's data member 'QQmlJavaScriptExpression **
      QQmlJavaScriptExpression::DeleteWatcher::_w'.
      """
      #  reads the data member QQmlJavaScriptExpression **
      #      QQmlJavaScriptExpression::DeleteWatcher::_w
      return self.uglySide.call(
          'ritual_get_24QQmlJavaScriptExpression13DeleteWatcher2_w',
      )

    @_s.GET
    def _getS(self) -> Optional[QQmlJavaScriptExpression]:
      """
      Reads Qt's data member 'QQmlJavaScriptExpression *
      QQmlJavaScriptExpression::DeleteWatcher::_s'.
      """
      #  reads the data member QQmlJavaScriptExpression *
      #      QQmlJavaScriptExpression::DeleteWatcher::_s
      address = self.uglySide.call(
          'ritual_get_24QQmlJavaScriptExpression13DeleteWatcher2_s',
      )
      return QQmlJavaScriptExpression._cuteAt(address)

    def wasDeleted(self) -> bool:
      """
      Calls Qt's 'bool QQmlJavaScriptExpression::DeleteWatcher::wasDeleted()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljavascriptexpression-deletewatcher.html
      """
      #  bool QQmlJavaScriptExpression::DeleteWatcher::wasDeleted() const
      return self.uglySide.call(
          'ritual_ZNK24QQmlJavaScriptExpression13DeleteWatcher10wasDeletedE'
          'v',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_c.SET
    def _setC(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QQmlJavaScriptExpression::DeleteWatcher::_c'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('_c', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QQmlJavaScriptExpression::DeleteWatcher::_c
      self.uglySide.call(
          'ritual_set_24QQmlJavaScriptExpression13DeleteWatcher2_c',
          self._addressOf(value, 'QObject'),
      )

    @_s.SET
    def _setS(self, value: QQmlJavaScriptExpression) -> None:
      """
      Writes Qt's data member 'QQmlJavaScriptExpression *
      QQmlJavaScriptExpression::DeleteWatcher::_s'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlJavaScriptExpression, NoneType)):
        raise TypeException('_s', value, QQmlJavaScriptExpression, NoneType)
      #  writes the data member QQmlJavaScriptExpression *
      #      QQmlJavaScriptExpression::DeleteWatcher::_s
      self.uglySide.call(
          'ritual_set_24QQmlJavaScriptExpression13DeleteWatcher2_s',
          self._addressOf(value, 'QQmlJavaScriptExpression'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeleteWatcher:
      """
      Gives a new QQmlJavaScriptExpression::DeleteWatcher made by Qt's copy
      constructor: a C++ QQmlJavaScriptExpression::DeleteWatcher of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJavaScriptExpression.DeleteWatcher(self)

    def __deepcopy__(self, memo: dict) -> DeleteWatcher:
      """As '__copy__': C++ copies a QQmlJavaScriptExpression::DeleteWatcher whole."""
      return QQmlJavaScriptExpression.DeleteWatcher(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQmlJavaScriptExpression)
    @overload(NoneType)
    def __init__(self, a0: Optional[QQmlJavaScriptExpression]) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJavaScriptExpression::DeleteWatcher::DeleteWatcher(
      QQmlJavaScriptExpression *a0)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljavascriptexpression-deletewatcher.html

      Parameters
      ----------

      a0 : Optional[QQmlJavaScriptExpression]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlJavaScriptExpression::DeleteWatcher::DeleteWatcher(
      #      QQmlJavaScriptExpression *a0)
      self._noteCreation(
          QQmlJavaScriptExpression.DeleteWatcher, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN24QQmlJavaScriptExpression13DeleteWatcherC1EPS_',
              self._addressOf(a0, 'QQmlJavaScriptExpression'),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJavaScriptExpression.DeleteWatcher,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJavaScriptExpression::DeleteWatcher::DeleteWatcher(const
      QQmlJavaScriptExpression::DeleteWatcher &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljavascriptexpression-deletewatcher.html

      Parameters
      ----------

      other : QQmlJavaScriptExpression.DeleteWatcher
        Passed on as a value: Qt reads the C++
        QQmlJavaScriptExpression::DeleteWatcher, which stays Python's own.
      """
      #  QQmlJavaScriptExpression::DeleteWatcher::DeleteWatcher(const
      #      QQmlJavaScriptExpression::DeleteWatcher &other)
      self._noteCreation(
          QQmlJavaScriptExpression.DeleteWatcher, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN24QQmlJavaScriptExpression13DeleteWatcherC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJavaScriptExpression'

  #  A C++ QQmlJavaScriptExpression Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJavaScriptExpression'

  #  The functions Qt calls itself that QQmlJavaScriptExpression is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'expressionIdentifier': (
          ('_ZNK24QQmlJavaScriptExpression20expressionIdentifierEv',
           ('address', 'text', ''),
           ()),
      ),
      'expressionChanged': (
          ('_ZN24QQmlJavaScriptExpression17expressionChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'sourceLocation': (
          ('_ZNK24QQmlJavaScriptExpression14sourceLocationEv',
           ('address', 'value', 'QtQml:QQmlSourceLocation'),
           ()),
      ),
      'refresh': (
          ('_ZN24QQmlJavaScriptExpression7refreshEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'mustCaptureBindableProperty': (
          ('_ZNK24QQmlJavaScriptExpression27mustCaptureBindablePropertyEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJavaScriptExpression, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_prevExpression = Field()
  m_nextExpression = Field()
  m_qmlScope = Field()
  m_v4Function = Field()
  qpropertyChangeTriggers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData *
    QQmlJavaScriptExpression::m_context'.
    """
    #  reads the data member QQmlContextData *
    #      QQmlJavaScriptExpression::m_context
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_get_24QQmlJavaScriptExpression9m_context',
    )
    from . import QQmlContextData
    return QQmlContextData._cuteAt(address)

  @m_prevExpression.GET
  def _getM_prevExpression(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlJavaScriptExpression **
    QQmlJavaScriptExpression::m_prevExpression'.
    """
    #  reads the data member QQmlJavaScriptExpression **
    #      QQmlJavaScriptExpression::m_prevExpression
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_get_24QQmlJavaScriptExpression16m_prevExpression',
    )

  @m_nextExpression.GET
  def _getM_nextExpression(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Reads Qt's data member 'QQmlJavaScriptExpression *
    QQmlJavaScriptExpression::m_nextExpression'.
    """
    #  reads the data member QQmlJavaScriptExpression *
    #      QQmlJavaScriptExpression::m_nextExpression
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_get_24QQmlJavaScriptExpression16m_nextExpression',
    )
    return QQmlJavaScriptExpression._cuteAt(address)

  @m_qmlScope.GET
  def _getM_qmlScope(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQmlJavaScriptExpression::m_qmlScope' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJavaScriptExpression. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQmlJavaScriptExpression::m_qmlScope
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_get_24QQmlJavaScriptExpression10m_qmlScope',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @m_v4Function.GET
  def _getM_v4Function(self) -> Optional[QV4.Function]:
    """
    Reads Qt's data member 'QV4::Function *
    QQmlJavaScriptExpression::m_v4Function'.
    """
    #  reads the data member QV4::Function *
    #      QQmlJavaScriptExpression::m_v4Function
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_get_24QQmlJavaScriptExpression12m_v4Function',
    )
    return QV4.Function._cuteAt(address)

  @qpropertyChangeTriggers.GET
  def _getQpropertyChangeTriggers(self) -> Optional[TriggerList]:
    """
    Reads Qt's data member 'TriggerList *
    QQmlJavaScriptExpression::qpropertyChangeTriggers'.
    """
    #  reads the data member TriggerList *
    #      QQmlJavaScriptExpression::qpropertyChangeTriggers
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_get_24QQmlJavaScriptExpression23qpropertyChangeTriggers',
    )
    from . import TriggerList
    return TriggerList._cuteAt(address)

  def expressionIdentifier(self) -> str:
    """
    Calls Qt's 'QString QQmlJavaScriptExpression::expressionIdentifier()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#expressionIdentifier

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJavaScriptExpression::expressionIdentifier() const
    ritual = 'ritual_ZNK24QQmlJavaScriptExpression20expressionIdentifierEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QQmlJavaScriptExpression20expressionIdentifierEv')
    return self._callAs('QQmlJavaScriptExpression', ritual)

  def notifyOnValueChanged(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::notifyOnValueChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#notifyOnValueChanged
    """
    #  bool QQmlJavaScriptExpression::notifyOnValueChanged() const
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression20notifyOnValueChangedEv',
    )

  def scopeObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlJavaScriptExpression::scopeObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#scopeObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlJavaScriptExpression::scopeObject() const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression11scopeObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def sourceLocation(self) -> QQmlSourceLocation:
    """
    Calls Qt's 'QQmlSourceLocation QQmlJavaScriptExpression::sourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#sourceLocation

    Returns
    -------

    QQmlSourceLocation
      A new cute QQmlSourceLocation around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlSourceLocation QQmlJavaScriptExpression::sourceLocation() const
    ritual = 'ritual_ZNK24QQmlJavaScriptExpression14sourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QQmlJavaScriptExpression14sourceLocationEv'
    address = self._callAs('QQmlJavaScriptExpression', ritual)
    from . import QQmlSourceLocation
    return QQmlSourceLocation._cuteOwning(address)

  def hasContext(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::hasContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#hasContext
    """
    #  bool QQmlJavaScriptExpression::hasContext() const
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression10hasContextEv',
    )

  def hasValidContext(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::hasValidContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#hasValidContext
    """
    #  bool QQmlJavaScriptExpression::hasValidContext() const
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression15hasValidContextEv',
    )

  def publicContext(self) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlJavaScriptExpression::publicContext()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#publicContext

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlJavaScriptExpression::publicContext() const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression13publicContextEv',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  def function(self) -> Optional[QV4.Function]:
    """
    Calls Qt's 'QV4::Function *QQmlJavaScriptExpression::function() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#function

    Returns
    -------

    Optional[QV4.Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Function *QQmlJavaScriptExpression::function() const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression8functionEv',
    )
    return QV4.Function._cuteAt(address)

  def compilationUnit(self) -> Optional[QV4.ExecutableCompilationUnit]:
    """
    Calls Qt's 'QV4::ExecutableCompilationUnit
    *QQmlJavaScriptExpression::compilationUnit() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#compilationUnit

    Returns
    -------

    Optional[QV4.ExecutableCompilationUnit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ExecutableCompilationUnit
    #      *QQmlJavaScriptExpression::compilationUnit() const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression15compilationUnitEv',
    )
    return QV4.ExecutableCompilationUnit._cuteAt(address)

  def nextExpression(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Calls Qt's 'QQmlJavaScriptExpression
    *QQmlJavaScriptExpression::nextExpression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#nextExpression

    Returns
    -------

    Optional[QQmlJavaScriptExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlJavaScriptExpression *QQmlJavaScriptExpression::nextExpression()
    #      const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression14nextExpressionEv',
    )
    return QQmlJavaScriptExpression._cuteAt(address)

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::hasError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#hasError
    """
    #  bool QQmlJavaScriptExpression::hasError() const
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression8hasErrorEv',
    )

  def hasDelayedError(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::hasDelayedError() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#hasDelayedError
    """
    #  bool QQmlJavaScriptExpression::hasDelayedError() const
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression15hasDelayedErrorEv',
    )

  @overload(QQmlEngine)
  @overload(NoneType)
  def error(self, engine: Optional[QQmlEngine]) -> QQmlError:
    """
    Calls Qt's 'QQmlError QQmlJavaScriptExpression::error(QQmlEngine *a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#error

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlError
      A new cute QQmlError around the copy Qt gave back. Python owns it.
    """
    #  QQmlError QQmlJavaScriptExpression::error(QQmlEngine *a0) const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression5errorEP10QQmlEngine',
        self._addressOf(engine),
    )
    from . import QQmlError
    return QQmlError._cuteOwning(address)

  def mustCaptureBindableProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::mustCaptureBindableProperty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html
    """
    #  bool QQmlJavaScriptExpression::mustCaptureBindableProperty() const
    ritual = (
        'ritual_ZNK24QQmlJavaScriptExpression27mustCaptureBindablePropertyE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QQmlJavaScriptExpression27mustCaptureBindablePro'
          'pertyEv')
    return self._callAs('QQmlJavaScriptExpression', ritual)

  def engine(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlJavaScriptExpression::engine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#engine

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlJavaScriptExpression::engine() const
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression6engineEv',
    )
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  def hasUnresolvedNames(self) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::hasUnresolvedNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#hasUnresolvedNames
    """
    #  bool QQmlJavaScriptExpression::hasUnresolvedNames() const
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZNK24QQmlJavaScriptExpression18hasUnresolvedNamesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.SET
  def _setM_context(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData *
    QQmlJavaScriptExpression::m_context'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlContextData
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('m_context', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData *
    #      QQmlJavaScriptExpression::m_context
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_set_24QQmlJavaScriptExpression9m_context',
        self._addressOf(value),
    )

  @m_nextExpression.SET
  def _setM_nextExpression(self, value: QQmlJavaScriptExpression) -> None:
    """
    Writes Qt's data member 'QQmlJavaScriptExpression *
    QQmlJavaScriptExpression::m_nextExpression'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJavaScriptExpression, NoneType)):
      raise TypeException(
          'm_nextExpression', value, QQmlJavaScriptExpression, NoneType)
    #  writes the data member QQmlJavaScriptExpression *
    #      QQmlJavaScriptExpression::m_nextExpression
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_set_24QQmlJavaScriptExpression16m_nextExpression',
        self._addressOf(value, 'QQmlJavaScriptExpression'),
    )

  @m_qmlScope.SET
  def _setM_qmlScope(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQmlJavaScriptExpression::m_qmlScope'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('m_qmlScope', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQmlJavaScriptExpression::m_qmlScope
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_set_24QQmlJavaScriptExpression10m_qmlScope',
        self._valueOf(value),
    )

  @m_v4Function.SET
  def _setM_v4Function(self, value: QV4.Function) -> None:
    """
    Writes Qt's data member 'QV4::Function *
    QQmlJavaScriptExpression::m_v4Function'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Function, NoneType)):
      raise TypeException('m_v4Function', value, QV4.Function, NoneType)
    #  writes the data member QV4::Function *
    #      QQmlJavaScriptExpression::m_v4Function
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_set_24QQmlJavaScriptExpression12m_v4Function',
        self._addressOf(value),
    )

  @qpropertyChangeTriggers.SET
  def _setQpropertyChangeTriggers(self, value: TriggerList) -> None:
    """
    Writes Qt's data member 'TriggerList *
    QQmlJavaScriptExpression::qpropertyChangeTriggers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import TriggerList
    if not isinstance(value, (TriggerList, NoneType)):
      raise TypeException(
          'qpropertyChangeTriggers', value, TriggerList, NoneType)
    #  writes the data member TriggerList *
    #      QQmlJavaScriptExpression::qpropertyChangeTriggers
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_set_24QQmlJavaScriptExpression23qpropertyChangeTriggers',
        self._addressOf(value),
    )

  @overload(bool)
  def setNotifyOnValueChanged(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::setNotifyOnValueChanged(bool
    v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJavaScriptExpression::setNotifyOnValueChanged(bool v)
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression23setNotifyOnValueChangedEb',
        v,
    )

  @overload(QObject)
  @overload(NoneType)
  def setScopeObject(self, v: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::setScopeObject(QObject *v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#setScopeObject

    Parameters
    ----------

    v : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJavaScriptExpression::setScopeObject(QObject *v)
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression14setScopeObjectEP7QObject',
        self._addressOf(v, 'QObject'),
    )

  @overload(WAIT['QV4.Function'])
  @overload(NoneType)
  def setFunction(self, f: Optional[QV4.Function]) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::setFunction(QV4::Function
    *f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#setFunction

    Parameters
    ----------

    f : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJavaScriptExpression::setFunction(QV4::Function *f)
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression11setFunctionEPN3QV48FunctionE',
        self._addressOf(f),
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
    'QQmlJavaScriptExpression::QQmlJavaScriptExpression()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html
    """
    #  QQmlJavaScriptExpression::QQmlJavaScriptExpression()
    self._noteCreation(QQmlJavaScriptExpression, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN24QQmlJavaScriptExpressionC1Ev',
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

  @abstract
  def expressionChanged(self) -> None:
    """
    Qt's 'void QQmlJavaScriptExpression::expressionChanged()', an abstract
    method: a class built on QQmlJavaScriptExpression writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#expressionChanged
    """

  @overload()
  def evaluate(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlJavaScriptExpression::evaluate(bool
    *isUndefined)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#evaluate

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'isUndefined'.
    """
    #  QV4::ReturnedValue QQmlJavaScriptExpression::evaluate(bool
    #      *isUndefined)
    isUndefined = ctypes.c_bool()
    given = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression8evaluateEPb',
        ctypes.addressof(isUndefined),
    )
    return given, isUndefined.value

  @overload(WAIT['QV4.CallData'])
  @overload(NoneType)
  def evaluate(self, callData: Optional[QV4.CallData]) -> Tuple[int, bool]:
    """
    Calls Qt's 'QV4::ReturnedValue
    QQmlJavaScriptExpression::evaluate(QV4::CallData *callData, bool
    *isUndefined)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#evaluate

    Parameters
    ----------

    callData : Optional[QV4.CallData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'isUndefined'.
    """
    #  QV4::ReturnedValue QQmlJavaScriptExpression::evaluate(QV4::CallData
    #      *callData, bool *isUndefined)
    isUndefined = ctypes.c_bool()
    given = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression8evaluateEPN3QV48CallDataEPb',
        self._addressOf(callData), ctypes.addressof(isUndefined),
    )
    return given, isUndefined.value

  @overload(object, QMetaType, int)
  @overload(object, NoneType, int)
  def evaluate(
      self,
      a: object,
      types: Optional[QMetaType],
      argc: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlJavaScriptExpression::evaluate(void **a, const
    QMetaType *types, int argc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#evaluate

    Parameters
    ----------

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    types : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.
    """
    #  bool QQmlJavaScriptExpression::evaluate(void **a, const QMetaType
    #      *types, int argc)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression8evaluateEPPvPK9QMetaTypei',
        a[0], self._addressOf(types), argc,
    )

  def resetNotifyOnValueChanged(self) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::resetNotifyOnValueChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html
    """
    #  void QQmlJavaScriptExpression::resetNotifyOnValueChanged()
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression25resetNotifyOnValueChangedEv',
    )

  @overload(object)
  def insertIntoList(self, listHead: object) -> None:
    """
    Calls Qt's 'void
    QQmlJavaScriptExpression::insertIntoList(QQmlJavaScriptExpression
    **listHead)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#insertIntoList

    Parameters
    ----------

    listHead : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlJavaScriptExpression::insertIntoList(QQmlJavaScriptExpression
    #      **listHead)
    listHead = self._memoryOf(listHead, ctypes.c_void_p, True)
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression14insertIntoListEPPS_',
        listHead[0],
    )

  def refresh(self) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::refresh()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#refresh
    """
    #  void QQmlJavaScriptExpression::refresh()
    ritual = 'ritual_ZN24QQmlJavaScriptExpression7refreshEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QQmlJavaScriptExpression7refreshEv'
    self._callAs('QQmlJavaScriptExpression', ritual)

  def clearError(self) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::clearError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#clearError
    """
    #  void QQmlJavaScriptExpression::clearError()
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression10clearErrorEv',
    )

  def clearActiveGuards(self) -> None:
    """
    Calls Qt's 'void QQmlJavaScriptExpression::clearActiveGuards()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#clearActiveGuards
    """
    #  void QQmlJavaScriptExpression::clearActiveGuards()
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression17clearActiveGuardsEv',
    )

  def delayedError(self) -> Optional[QQmlDelayedError]:
    """
    Calls Qt's 'QQmlDelayedError *QQmlJavaScriptExpression::delayedError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#delayedError

    Returns
    -------

    Optional[QQmlDelayedError]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelayedError *QQmlJavaScriptExpression::delayedError()
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression12delayedErrorEv',
    )
    from . import QQmlDelayedError
    return QQmlDelayedError._cuteAt(address)

  @overload(QObject, int)
  @overload(NoneType, int)
  def needsPropertyChangeTrigger(
      self,
      target: Optional[QObject],
      propertyIndex: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlJavaScriptExpression::needsPropertyChangeTrigger(QObject *target, int
    propertyIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyIndex : int
      Passed on as it is.
    """
    #  bool QQmlJavaScriptExpression::needsPropertyChangeTrigger(QObject
    #      *target, int propertyIndex)
    return self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression26needsPropertyChangeTriggerEP7'
        'QObjecti',
        self._addressOf(target, 'QObject'), propertyIndex,
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def allocatePropertyChangeTrigger(
      self,
      target: Optional[QObject],
      propertyIndex: int,
  ) -> Optional[QPropertyChangeTrigger]:
    """
    Calls Qt's 'QPropertyChangeTrigger
    *QQmlJavaScriptExpression::allocatePropertyChangeTrigger(QObject *target,
    int propertyIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QPropertyChangeTrigger]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPropertyChangeTrigger
    #      *QQmlJavaScriptExpression::allocatePropertyChangeTrigger(QObject
    #      *target, int propertyIndex)
    address = self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression29allocatePropertyChangeTrigger'
        'EP7QObjecti',
        self._addressOf(target, 'QObject'), propertyIndex,
    )
    from . import QPropertyChangeTrigger
    return QPropertyChangeTrigger._cuteAt(address)

  @overload(WAIT['QV4.ExecutionContext'], WAIT['QV4.Function'])
  @overload(WAIT['QV4.ExecutionContext'], NoneType)
  @overload(NoneType, WAIT['QV4.Function'])
  @overload(NoneType, NoneType)
  def setupFunction(
      self,
      qmlContext: Optional[QV4.ExecutionContext],
      f: Optional[QV4.Function],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJavaScriptExpression::setupFunction(QV4::ExecutionContext
    *qmlContext, QV4::Function *f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljavascriptexpression.html#setupFunction

    Parameters
    ----------

    qmlContext : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    f : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJavaScriptExpression::setupFunction(QV4::ExecutionContext
    #      *qmlContext, QV4::Function *f)
    self._callAs(
        'QQmlJavaScriptExpression',
        'ritual_ZN24QQmlJavaScriptExpression13setupFunctionEPN3QV416Executi'
        'onContextEPNS0_8FunctionE',
        self._addressOf(qmlContext), self._addressOf(f),
    )

  @staticmethod
  def context(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlJavaScriptExpression::context()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJavaScriptExpression.context' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> "
        "QQmlJavaScriptExpression::context() const': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def createQmlBinding(*__, **_) -> Never:
    """
    Qt's 'void QQmlJavaScriptExpression::createQmlBinding(const
    QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope, const QString
    &code, const QString &filename, quint16 line)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJavaScriptExpression.createQmlBinding' has no cute function "
        "yet. Qt's 'void QQmlJavaScriptExpression::createQmlBinding(const "
        "QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope, const "
        "QString &code, const QString &filename, quint16 line)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def evalFunction(*__, **_) -> Never:
    """
    Qt's 'QV4::ReturnedValue QQmlJavaScriptExpression::evalFunction(const
    QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope, const QString
    &code, const QString &filename, quint16 line)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJavaScriptExpression.evalFunction' has no cute function yet. "
        "Qt's 'QV4::ReturnedValue "
        "QQmlJavaScriptExpression::evalFunction(const "
        "QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope, const "
        "QString &code, const QString &filename, quint16 line)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def setCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'void QQmlJavaScriptExpression::setCompilationUnit(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlJavaScriptExpression.setCompilationUnit' has no cute function "
        "yet. Qt's 'void QQmlJavaScriptExpression::setCompilationUnit(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit)': "
        "names 'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has "
        "no cute class yet.")

  @staticmethod
  def setContext(*__, **_) -> Never:
    """
    Qt's 'void QQmlJavaScriptExpression::setContext(const
    QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJavaScriptExpression.setContext' has no cute function yet. "
        "Qt's 'void QQmlJavaScriptExpression::setContext(const "
        "QQmlRefPointer<QQmlContextData> &context)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")
