"""
QV4::Moth::VME binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4vme_moth_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Moth::VME to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class VME(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Moth::VME: a plain Python object standing in
  front of one C++ QV4::Moth::VME.

  C++ hands a QV4::Moth::VME around as a copy, so every C++ QV4::Moth::VME
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Moth::VME yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Moth::VME::~VME()': the destructor: Python removes its C++
    QV4::Moth::VME by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QV4::Moth::VME is created at the first use, not by
    'QV4::Moth::VME(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Moth::VME back gives a copy the ritual made for
    Python, in a new cute QV4::Moth::VME.
  - Each name of Qt's QV4::Moth::VME that has no cute function yet, 'exec',
    'interpret', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QV4::Moth::VME, each a class in here as in
  #  C++.

  class ExecData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Moth::VME::ExecData: a plain Python object
    standing in front of one C++ QV4::Moth::VME::ExecData.

    C++ hands a QV4::Moth::VME::ExecData around as a copy, so every C++
    QV4::Moth::VME::ExecData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QV4::Moth::VME::ExecData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Moth::VME::ExecData that Python can read are attributes, 2 in all:
    'function', 'scope'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Moth::VME::ExecData::~ExecData()': the destructor: Python
      removes its C++ QV4::Moth::VME::ExecData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Moth::VME::ExecData is created at the first use, not by
      'QV4::Moth::VME::ExecData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Moth::VME::ExecData back gives a copy the
      ritual made for Python, in a new cute QV4::Moth::VME::ExecData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Moth::VME::ExecData'

    #  Qt's '~QV4::Moth::VME::ExecData()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Moth::VME::ExecData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV44Moth3VME8ExecDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Moth::VME::ExecData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    function = Field()
    scope = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @function.GET
    def _getFunction(self) -> Optional[QV4.Function]:
      """
      Reads Qt's data member 'QV4::Function *
      QV4::Moth::VME::ExecData::function'.
      """
      #  reads the data member QV4::Function *
      #      QV4::Moth::VME::ExecData::function
      address = self.uglySide.call(
          'ritual_get_3QV44Moth3VME8ExecData8function',
      )
      return QV4.Function._cuteAt(address)

    @scope.GET
    def _getScope(self) -> Optional[QV4.ExecutionContext]:
      """
      Reads Qt's data member 'const QV4::ExecutionContext *
      QV4::Moth::VME::ExecData::scope'.
      """
      #  reads the data member const QV4::ExecutionContext *
      #      QV4::Moth::VME::ExecData::scope
      address = self.uglySide.call('ritual_get_3QV44Moth3VME8ExecData5scope')
      return QV4.ExecutionContext._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @function.SET
    def _setFunction(self, value: QV4.Function) -> None:
      """
      Writes Qt's data member 'QV4::Function *
      QV4::Moth::VME::ExecData::function'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, (QV4.Function, NoneType)):
        raise TypeException('function', value, QV4.Function, NoneType)
      #  writes the data member QV4::Function *
      #      QV4::Moth::VME::ExecData::function
      self.uglySide.call(
          'ritual_set_3QV44Moth3VME8ExecData8function',
          self._addressOf(value),
      )

    @scope.SET
    def _setScope(self, value: QV4.ExecutionContext) -> None:
      """
      Writes Qt's data member 'const QV4::ExecutionContext *
      QV4::Moth::VME::ExecData::scope'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, (QV4.ExecutionContext, NoneType)):
        raise TypeException('scope', value, QV4.ExecutionContext, NoneType)
      #  writes the data member const QV4::ExecutionContext *
      #      QV4::Moth::VME::ExecData::scope
      self.uglySide.call(
          'ritual_set_3QV44Moth3VME8ExecData5scope', self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExecData:
      """
      Gives a new QV4::Moth::VME::ExecData made by Qt's copy constructor: a
      C++ QV4::Moth::VME::ExecData of its own, which Python owns, holding
      what this one holds.
      """
      return VME.ExecData(self)

    def __deepcopy__(self, memo: dict) -> ExecData:
      """As '__copy__': C++ copies a QV4::Moth::VME::ExecData whole."""
      return VME.ExecData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Moth::VME::ExecData::ExecData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-vme-execdata.html#ExecData
      """
      #  QV4::Moth::VME::ExecData::ExecData()
      self._noteCreation(VME.ExecData, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth3VME8ExecDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: VME.ExecData) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::VME::ExecData::ExecData(const QV4::Moth::VME::ExecData
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-vme-execdata.html#ExecData

      Parameters
      ----------

      other : VME.ExecData
        Passed on as a value: Qt reads the C++ QV4::Moth::VME::ExecData,
        which stays Python's own.
      """
      #  QV4::Moth::VME::ExecData::ExecData(const QV4::Moth::VME::ExecData
      #      &other)
      self._noteCreation(VME.ExecData, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth3VME8ExecDataC1ERKS2_',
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
  __qt_class__ = 'QV4::Moth::VME'

  #  Qt's '~QV4::Moth::VME()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::Moth::VME behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Moth3VMED1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> VME:
    """
    Gives a new QV4::Moth::VME made by Qt's copy constructor: a C++
    QV4::Moth::VME of its own, which Python owns, holding what this one
    holds.
    """
    return VME(self)

  def __deepcopy__(self, memo: dict) -> VME:
    """As '__copy__': C++ copies a QV4::Moth::VME whole."""
    return VME(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Moth::VME::VME()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-moth-vme.html#VME
    """
    #  QV4::Moth::VME::VME()
    self._noteCreation(VME, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Moth3VMEC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: VME) -> None:
    """
    Notes what was given, for Qt's 'QV4::Moth::VME::VME(const QV4::Moth::VME
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-moth-vme.html#VME

    Parameters
    ----------

    other : VME
      Passed on as a value: Qt reads the C++ QV4::Moth::VME, which stays
      Python's own.
    """
    #  QV4::Moth::VME::VME(const QV4::Moth::VME &other)
    self._noteCreation(VME, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Moth3VMEC1ERKS1_', self._valueOf(other),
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

  @staticmethod
  def exec(*__, **_) -> Never:
    """
    - Qt's 'void QV4::Moth::VME::exec(MetaTypesStackFrame *frame,
      ExecutionEngine *engine)': Qt's library has no name for it, and its
      code in Qt's source does not compile apart from its file: use of
      undeclared identifier 'qt_v4ResolvePendingBreakpointsHook'.
    - Qt's 'QV4::ReturnedValue QV4::Moth::VME::exec(JSTypesStackFrame *frame,
      ExecutionEngine *engine)': Qt's library has no name for it, and its
      code in Qt's source does not compile apart from its file: use of
      undeclared identifier 'qt_v4ResolvePendingBreakpointsHook'.
    """
    raise NotImplementedError(
        "'QV4.Moth.VME.exec' has no cute function yet. Qt's 'void "
        "QV4::Moth::VME::exec(MetaTypesStackFrame *frame, ExecutionEngine "
        "*engine)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'qt_v4ResolvePendingBreakpointsHook'. Qt's "
        "'QV4::ReturnedValue QV4::Moth::VME::exec(JSTypesStackFrame *frame, "
        "ExecutionEngine *engine)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'qt_v4ResolvePendingBreakpointsHook'.")

  @staticmethod
  def interpret(*__, **_) -> Never:
    """
    Qt's 'QV4::ReturnedValue QV4::Moth::VME::interpret(JSTypesStackFrame
    *frame, ExecutionEngine *engine, const char *codeEntry)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared label 'op_byte_Ret'.
    """
    raise NotImplementedError(
        "'QV4.Moth.VME.interpret' has no cute function yet. Qt's "
        "'QV4::ReturnedValue QV4::Moth::VME::interpret(JSTypesStackFrame "
        "*frame, ExecutionEngine *engine, const char *codeEntry)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared label 'op_byte_Ret'."
    )
