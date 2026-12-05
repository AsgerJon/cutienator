"""
QQmlJSCompileError binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompiler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSCompileError to be private: it declares the class in a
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
from ..QtCore import QList
from ..QtQml import QQmlJS


class QQmlJSCompileError(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSCompileError: a plain Python object standing in
  front of one C++ QQmlJSCompileError.

  C++ hands a QQmlJSCompileError around as a copy, so every C++
  QQmlJSCompileError behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSCompileError that has a ritual and that Python
  can call so far, 4 names in all: 'print', 'augment', 'appendDiagnostics',
  'appendDiagnostic'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQmlJSCompileError that Python can read are
  attributes, 1 in all: 'message'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSCompileError::~QQmlJSCompileError()': the destructor: Python
    removes its C++ QQmlJSCompileError by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSCompileError is created at the first use, not by
    'QQmlJSCompileError(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSCompileError back gives a copy the ritual made
    for Python, in a new cute QQmlJSCompileError.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSCompileError'

  #  Qt's '~QQmlJSCompileError()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJSCompileError behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlJSCompileErrorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSCompileError, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  message = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @message.GET
  def _getMessage(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSCompileError::message'.
    """
    #  reads the data member QString QQmlJSCompileError::message
    return self.uglySide.call('ritual_get_18QQmlJSCompileError7message')

  @overload(str)
  def augment(self, contextErrorMessage: str) -> QQmlJSCompileError:
    """
    Calls Qt's 'QQmlJSCompileError QQmlJSCompileError::augment(const QString
    &contextErrorMessage) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompileerror.html#augment

    Parameters
    ----------

    contextErrorMessage : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQmlJSCompileError
      A new cute QQmlJSCompileError around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlJSCompileError QQmlJSCompileError::augment(const QString
    #      &contextErrorMessage) const
    address = self.uglySide.call(
        'ritual_ZNK18QQmlJSCompileError7augmentERK7QString',
        contextErrorMessage,
    )
    return QQmlJSCompileError._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @message.SET
  def _setMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSCompileError::message'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('message', value, str)
    #  writes the data member QString QQmlJSCompileError::message
    self.uglySide.call('ritual_set_18QQmlJSCompileError7message', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSCompileError:
    """
    Gives a new QQmlJSCompileError made by Qt's copy constructor: a C++
    QQmlJSCompileError of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSCompileError(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSCompileError:
    """As '__copy__': C++ copies a QQmlJSCompileError whole."""
    return QQmlJSCompileError(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSCompileError::QQmlJSCompileError()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompileerror.html#QQmlJSCompileError
    """
    #  QQmlJSCompileError::QQmlJSCompileError()
    self._noteCreation(QQmlJSCompileError, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN18QQmlJSCompileErrorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSCompileError) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSCompileError::QQmlJSCompileError(const QQmlJSCompileError
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompileerror.html#QQmlJSCompileError

    Parameters
    ----------

    other : QQmlJSCompileError
      Passed on as a value: Qt reads the C++ QQmlJSCompileError, which stays
      Python's own.
    """
    #  QQmlJSCompileError::QQmlJSCompileError(const QQmlJSCompileError
    #      &other)
    self._noteCreation(QQmlJSCompileError, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN18QQmlJSCompileErrorC1ERKS_',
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

  def print(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompileError::print()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompileerror.html#print
    """
    #  void QQmlJSCompileError::print()
    self.uglySide.call('ritual_ZN18QQmlJSCompileError5printEv')

  @overload(str, QList[WAIT['QQmlJS.DiagnosticMessage']])
  def appendDiagnostics(
      self,
      inputFileName: str,
      diagnostics: QList[QQmlJS.DiagnosticMessage],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompileError::appendDiagnostics(const QString
    &inputFileName, const QList<QQmlJS::DiagnosticMessage> &diagnostics)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompileerror.html#appendDiagnostics

    Parameters
    ----------

    inputFileName : str
      Passed on as it is: a QString is made of it for the call.

    diagnostics : QList[QQmlJS.DiagnosticMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSCompileError::appendDiagnostics(const QString
    #      &inputFileName, const QList<QQmlJS::DiagnosticMessage>
    #      &diagnostics)
    self.uglySide.call(
        'ritual_ZN18QQmlJSCompileError17appendDiagnosticsERK7QStringRK5QLis'
        'tIN6QQmlJS17DiagnosticMessageEE',
        inputFileName, self._valueOf(diagnostics),
    )

  @overload(str, WAIT['QQmlJS.DiagnosticMessage'])
  def appendDiagnostic(
      self,
      inputFileName: str,
      diagnostic: QQmlJS.DiagnosticMessage,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompileError::appendDiagnostic(const QString
    &inputFileName, const QQmlJS::DiagnosticMessage &diagnostic)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompileerror.html#appendDiagnostic

    Parameters
    ----------

    inputFileName : str
      Passed on as it is: a QString is made of it for the call.

    diagnostic : QQmlJS.DiagnosticMessage
      Passed on as a value: Qt reads the C++ QQmlJS::DiagnosticMessage, which
      stays Python's own.
    """
    #  void QQmlJSCompileError::appendDiagnostic(const QString
    #      &inputFileName, const QQmlJS::DiagnosticMessage &diagnostic)
    self.uglySide.call(
        'ritual_ZN18QQmlJSCompileError16appendDiagnosticERK7QStringRKN6QQml'
        'JS17DiagnosticMessageE',
        inputFileName, self._valueOf(diagnostic),
    )
