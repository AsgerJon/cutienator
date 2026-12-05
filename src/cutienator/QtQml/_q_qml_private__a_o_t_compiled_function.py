"""
QQmlPrivate::AOTCompiledFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class AOTCompiledFunction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::AOTCompiledFunction: a plain Python
  object standing in front of one C++ QQmlPrivate::AOTCompiledFunction.

  C++ hands a QQmlPrivate::AOTCompiledFunction around as a copy, so every C++
  QQmlPrivate::AOTCompiledFunction behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::AOTCompiledFunction yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::AOTCompiledFunction that Python can read are attributes, 4 in
  all: 'functionIndex', 'numArguments', 'signature', 'functionPtr'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::AOTCompiledFunction::~AOTCompiledFunction()': the
    destructor: Python removes its C++ QQmlPrivate::AOTCompiledFunction by
    it, and has no other use for it.
  - Qt's 'writes the data member void (*)(QV4::ExecutableCompilationUnit *,
    QMetaType *) QQmlPrivate::AOTCompiledFunction::signature': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(const AOTCompiledContext *, void
    **) QQmlPrivate::AOTCompiledFunction::functionPtr': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::AOTCompiledFunction is created at the first use, not
    by 'QQmlPrivate::AOTCompiledFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::AOTCompiledFunction back gives a copy
    the ritual made for Python, in a new cute
    QQmlPrivate::AOTCompiledFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::AOTCompiledFunction'

  #  Qt's '~QQmlPrivate::AOTCompiledFunction()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPrivate::AOTCompiledFunction behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate19AOTCompiledFunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::AOTCompiledFunction, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  functionIndex = Field()
  numArguments = Field()
  signature = Field()
  functionPtr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functionIndex.GET
  def _getFunctionIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::AOTCompiledFunction::functionIndex'.
    """
    #  reads the data member int
    #      QQmlPrivate::AOTCompiledFunction::functionIndex
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTCompiledFunction13functionIndex',
    )

  @numArguments.GET
  def _getNumArguments(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::AOTCompiledFunction::numArguments'.
    """
    #  reads the data member int
    #      QQmlPrivate::AOTCompiledFunction::numArguments
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTCompiledFunction12numArguments',
    )

  @signature.GET
  def _getSignature(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(QV4::ExecutableCompilationUnit *,
    QMetaType *) QQmlPrivate::AOTCompiledFunction::signature'.
    """
    #  reads the data member void (*)(QV4::ExecutableCompilationUnit *,
    #      QMetaType *) QQmlPrivate::AOTCompiledFunction::signature
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTCompiledFunction9signature',
    )

  @functionPtr.GET
  def _getFunctionPtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(const QQmlPrivate::AOTCompiledContext *,
    void **) QQmlPrivate::AOTCompiledFunction::functionPtr'.
    """
    #  reads the data member void (*)(const AOTCompiledContext *, void **)
    #      QQmlPrivate::AOTCompiledFunction::functionPtr
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTCompiledFunction11functionPtr',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @functionIndex.SET
  def _setFunctionIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::AOTCompiledFunction::functionIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('functionIndex', value, int)
    #  writes the data member int
    #      QQmlPrivate::AOTCompiledFunction::functionIndex
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTCompiledFunction13functionIndex',
        value,
    )

  @numArguments.SET
  def _setNumArguments(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::AOTCompiledFunction::numArguments'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numArguments', value, int)
    #  writes the data member int
    #      QQmlPrivate::AOTCompiledFunction::numArguments
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTCompiledFunction12numArguments', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AOTCompiledFunction:
    """
    Gives a new QQmlPrivate::AOTCompiledFunction made by Qt's copy
    constructor: a C++ QQmlPrivate::AOTCompiledFunction of its own, which
    Python owns, holding what this one holds.
    """
    return AOTCompiledFunction(self)

  def __deepcopy__(self, memo: dict) -> AOTCompiledFunction:
    """As '__copy__': C++ copies a QQmlPrivate::AOTCompiledFunction whole."""
    return AOTCompiledFunction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTCompiledFunction::AOTCompiledFunction()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledfunction.html
    """
    #  QQmlPrivate::AOTCompiledFunction::AOTCompiledFunction()
    self._noteCreation(AOTCompiledFunction, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate19AOTCompiledFunctionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AOTCompiledFunction) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTCompiledFunction::AOTCompiledFunction(const
    QQmlPrivate::AOTCompiledFunction &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotcompiledfunction.html

    Parameters
    ----------

    other : AOTCompiledFunction
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTCompiledFunction, which stays Python's own.
    """
    #  QQmlPrivate::AOTCompiledFunction::AOTCompiledFunction(const
    #      QQmlPrivate::AOTCompiledFunction &other)
    self._noteCreation(AOTCompiledFunction, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate19AOTCompiledFunctionC1ERKS0_',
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
