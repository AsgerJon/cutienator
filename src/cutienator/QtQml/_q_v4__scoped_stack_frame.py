"""
QV4::ScopedStackFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4stackframe_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::ScopedStackFrame to be private: it declares the class in a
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
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScopedStackFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ScopedStackFrame: a plain Python object standing
  in front of one C++ QV4::ScopedStackFrame.

  C++ hands a QV4::ScopedStackFrame around as a copy, so every C++
  QV4::ScopedStackFrame behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::ScopedStackFrame yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QV4::ScopedStackFrame
  that Python can read are attributes, 2 in all: 'engine', 'frame'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ScopedStackFrame::~ScopedStackFrame()': the destructor: Python
    removes its C++ QV4::ScopedStackFrame by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::ScopedStackFrame is created at the first use, not by
    'QV4::ScopedStackFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ScopedStackFrame back gives a copy the ritual
    made for Python, in a new cute QV4::ScopedStackFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ScopedStackFrame'

  #  Qt's '~QV4::ScopedStackFrame()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::ScopedStackFrame behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV416ScopedStackFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ScopedStackFrame, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  frame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::ScopedStackFrame::engine'.
    """
    #  reads the data member ExecutionEngine * QV4::ScopedStackFrame::engine
    address = self.uglySide.call('ritual_get_3QV416ScopedStackFrame6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  @frame.GET
  def _getFrame(self) -> QV4.MetaTypesStackFrame:
    """
    Reads Qt's data member 'QV4::MetaTypesStackFrame
    QV4::ScopedStackFrame::frame' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::ScopedStackFrame. It keeps this object alive while it is held.
    """
    #  reads the data member MetaTypesStackFrame QV4::ScopedStackFrame::frame
    address = self.uglySide.call('ritual_get_3QV416ScopedStackFrame5frame')
    return QV4.MetaTypesStackFrame._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::ScopedStackFrame::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine * QV4::ScopedStackFrame::engine
    self.uglySide.call(
        'ritual_set_3QV416ScopedStackFrame6engine', self._addressOf(value),
    )

  @frame.SET
  def _setFrame(self, value: QV4.MetaTypesStackFrame) -> None:
    """
    Writes Qt's data member 'QV4::MetaTypesStackFrame
    QV4::ScopedStackFrame::frame'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.MetaTypesStackFrame):
      raise TypeException('frame', value, QV4.MetaTypesStackFrame)
    #  writes the data member MetaTypesStackFrame
    #      QV4::ScopedStackFrame::frame
    self.uglySide.call(
        'ritual_set_3QV416ScopedStackFrame5frame', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScopedStackFrame:
    """
    Gives a new QV4::ScopedStackFrame made by Qt's copy constructor: a C++
    QV4::ScopedStackFrame of its own, which Python owns, holding what this
    one holds.
    """
    return ScopedStackFrame(self)

  def __deepcopy__(self, memo: dict) -> ScopedStackFrame:
    """As '__copy__': C++ copies a QV4::ScopedStackFrame whole."""
    return ScopedStackFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Scope'], WAIT['QV4.ExecutionContext'])
  @overload(WAIT['QV4.Scope'], NoneType)
  def __init__(
      self,
      scope: QV4.Scope,
      context: Optional[QV4.ExecutionContext],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ScopedStackFrame::ScopedStackFrame(const Scope &scope,
    ExecutionContext *context)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedstackframe.html#ScopedStackFrame

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    context : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::ScopedStackFrame::ScopedStackFrame(const Scope &scope,
    #      ExecutionContext *context)
    self._noteCreation(ScopedStackFrame, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV416ScopedStackFrameC1ERKNS_5ScopeEPNS_16ExecutionConte'
        'xtE',
        self._addressOf(scope), self._addressOf(context),
    ))

  @overload(THIS)
  def __init__(self, other: ScopedStackFrame) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ScopedStackFrame::ScopedStackFrame(const QV4::ScopedStackFrame
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-scopedstackframe.html#ScopedStackFrame

    Parameters
    ----------

    other : ScopedStackFrame
      Passed on as a value: Qt reads the C++ QV4::ScopedStackFrame, which
      stays Python's own.
    """
    #  QV4::ScopedStackFrame::ScopedStackFrame(const QV4::ScopedStackFrame
    #      &other)
    self._noteCreation(ScopedStackFrame, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV416ScopedStackFrameC1ERKS0_',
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
