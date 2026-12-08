"""
QV4::Debugging::Debugger binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4debugging_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Debugging::Debugger to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Debugger(QObject):
  """
  The cute side of Qt's QV4::Debugging::Debugger: a plain Python object
  standing in front of one C++ QV4::Debugging::Debugger.

  It is built on the cute 'QObject', as Qt's QV4::Debugging::Debugger is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Debugging::Debugger that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr',
  'pauseAtNextOpportunity', 'maybeBreakAtInstruction', 'enteringFunction',
  'leavingFunction', 'aboutToThrow'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QV4::Debugging::Debugger::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QV4::Debugging::Debugger::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QV4::Debugging::Debugger::~Debugger()': the destructor: Python
    never removes a C++ QV4::Debugging::Debugger.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QV4::Debugging::Debugger is created at the first use, not by
    'QV4::Debugging::Debugger(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Debugging::Debugger.
  - Qt tells when it has removed the C++ QV4::Debugging::Debugger. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QV4::Debugging::Debugger::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-debugging-debugger.html#tr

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
    #  QString QV4::Debugging::Debugger::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Debugging8Debugger2trEPKcS3_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Debugging::Debugger'

  #  A C++ QV4::Debugging::Debugger Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QV4_Debugging_Debugger'

  #  The functions Qt calls itself that QV4::Debugging::Debugger is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'pauseAtNextOpportunity': (
          ('_ZNK3QV49Debugging8Debugger22pauseAtNextOpportunityEv',
           ('bool', 'number', ''),
           ()),
      ),
      'maybeBreakAtInstruction': (
          ('_ZN3QV49Debugging8Debugger23maybeBreakAtInstructionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'enteringFunction': (
          ('_ZN3QV49Debugging8Debugger16enteringFunctionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'leavingFunction': (
          ('_ZN3QV49Debugging8Debugger15leavingFunctionERKy',
           ('nothing', 'nothing', ''),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
      'aboutToThrow': (
          ('_ZN3QV49Debugging8Debugger12aboutToThrowEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QV4::Debugging::Debugger::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QV4::Debugging::Debugger::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK3QV49Debugging8Debugger10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def pauseAtNextOpportunity(self) -> bool:
    """
    Qt's 'bool QV4::Debugging::Debugger::pauseAtNextOpportunity() const', an
    abstract method: a class built on Debugger writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html#pauseAtNextOpportunity
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QV4::Debugging::Debugger::Debugger()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html#Debugger
    """
    #  QV4::Debugging::Debugger::Debugger()
    self._noteCreation(Debugger, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49Debugging8DebuggerC1Ev',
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
  def maybeBreakAtInstruction(self) -> None:
    """
    Qt's 'void QV4::Debugging::Debugger::maybeBreakAtInstruction()', an
    abstract method: a class built on Debugger writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html
    """

  @abstract
  def enteringFunction(self) -> None:
    """
    Qt's 'void QV4::Debugging::Debugger::enteringFunction()', an abstract
    method: a class built on Debugger writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html#enteringFunction
    """

  @overload(int)
  @abstract
  def leavingFunction(self, retVal: int) -> None:
    """
    Qt's 'void QV4::Debugging::Debugger::leavingFunction(const ReturnedValue
    &retVal)', an abstract method: a class built on Debugger writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html#leavingFunction

    Parameters
    ----------

    retVal : int
      Passed on as it is.
    """

  @abstract
  def aboutToThrow(self) -> None:
    """
    Qt's 'void QV4::Debugging::Debugger::aboutToThrow()', an abstract method:
    a class built on Debugger writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-debugging-debugger.html#aboutToThrow
    """
