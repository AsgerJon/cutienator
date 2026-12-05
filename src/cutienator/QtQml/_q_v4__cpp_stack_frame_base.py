"""
QV4::CppStackFrameBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4stackframe_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::CppStackFrameBase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CppStackFrameBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CppStackFrameBase: a plain Python object
  standing in front of one C++ QV4::CppStackFrameBase.

  C++ hands a QV4::CppStackFrameBase around as a copy, so every C++
  QV4::CppStackFrameBase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::CppStackFrameBase yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QV4::CppStackFrameBase
  that Python can read are attributes, 5 in all: 'parent', 'v4Function',
  'originalArgumentsCount', 'instructionPointer', 'kind'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CppStackFrameBase::~CppStackFrameBase()': the destructor:
    Python removes its C++ QV4::CppStackFrameBase by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::CppStackFrameBase is created at the first use, not by
    'QV4::CppStackFrameBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CppStackFrameBase back gives a copy the ritual
    made for Python, in a new cute QV4::CppStackFrameBase.
  """

  #  The enums Qt writes inside QV4::CppStackFrameBase, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Kind(CuteNum, scoped=True):
    """
    The enum 'QV4::CppStackFrameBase::Kind' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    JS = Kee[int](0)
    Meta = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CppStackFrameBase'

  #  Qt's '~QV4::CppStackFrameBase()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::CppStackFrameBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV417CppStackFrameBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CppStackFrameBase, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  parent = Field()
  v4Function = Field()
  originalArgumentsCount = Field()
  instructionPointer = Field()
  kind = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.GET
  def _getParent(self) -> Optional[QV4.CppStackFrame]:
    """
    Reads Qt's data member 'QV4::CppStackFrame *
    QV4::CppStackFrameBase::parent'.
    """
    #  reads the data member CppStackFrame * QV4::CppStackFrameBase::parent
    address = self.uglySide.call('ritual_get_3QV417CppStackFrameBase6parent')
    return QV4.CppStackFrame._cuteAt(address)

  @v4Function.GET
  def _getV4Function(self) -> Optional[QV4.Function]:
    """
    Reads Qt's data member 'QV4::Function *
    QV4::CppStackFrameBase::v4Function'.
    """
    #  reads the data member Function * QV4::CppStackFrameBase::v4Function
    address = self.uglySide.call(
        'ritual_get_3QV417CppStackFrameBase10v4Function',
    )
    return QV4.Function._cuteAt(address)

  @originalArgumentsCount.GET
  def _getOriginalArgumentsCount(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::CppStackFrameBase::originalArgumentsCount'.
    """
    #  reads the data member int
    #      QV4::CppStackFrameBase::originalArgumentsCount
    return self.uglySide.call(
        'ritual_get_3QV417CppStackFrameBase22originalArgumentsCount',
    )

  @instructionPointer.GET
  def _getInstructionPointer(self) -> int:
    """
    Reads Qt's data member 'int QV4::CppStackFrameBase::instructionPointer'.
    """
    #  reads the data member int QV4::CppStackFrameBase::instructionPointer
    return self.uglySide.call(
        'ritual_get_3QV417CppStackFrameBase18instructionPointer',
    )

  @kind.GET
  def _getKind(self) -> Kind:
    """
    Reads Qt's data member 'QV4::CppStackFrameBase::Kind
    QV4::CppStackFrameBase::kind'.
    """
    #  reads the data member Kind QV4::CppStackFrameBase::kind
    return CppStackFrameBase.Kind(self.uglySide.call(
        'ritual_get_3QV417CppStackFrameBase4kind',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.SET
  def _setParent(self, value: QV4.CppStackFrame) -> None:
    """
    Writes Qt's data member 'QV4::CppStackFrame *
    QV4::CppStackFrameBase::parent'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CppStackFrame, NoneType)):
      raise TypeException('parent', value, QV4.CppStackFrame, NoneType)
    #  writes the data member CppStackFrame * QV4::CppStackFrameBase::parent
    self.uglySide.call(
        'ritual_set_3QV417CppStackFrameBase6parent', self._addressOf(value),
    )

  @v4Function.SET
  def _setV4Function(self, value: QV4.Function) -> None:
    """
    Writes Qt's data member 'QV4::Function *
    QV4::CppStackFrameBase::v4Function'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Function, NoneType)):
      raise TypeException('v4Function', value, QV4.Function, NoneType)
    #  writes the data member Function * QV4::CppStackFrameBase::v4Function
    self.uglySide.call(
        'ritual_set_3QV417CppStackFrameBase10v4Function',
        self._addressOf(value),
    )

  @originalArgumentsCount.SET
  def _setOriginalArgumentsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::CppStackFrameBase::originalArgumentsCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('originalArgumentsCount', value, int)
    #  writes the data member int
    #      QV4::CppStackFrameBase::originalArgumentsCount
    self.uglySide.call(
        'ritual_set_3QV417CppStackFrameBase22originalArgumentsCount', value,
    )

  @instructionPointer.SET
  def _setInstructionPointer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::CppStackFrameBase::instructionPointer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('instructionPointer', value, int)
    #  writes the data member int QV4::CppStackFrameBase::instructionPointer
    self.uglySide.call(
        'ritual_set_3QV417CppStackFrameBase18instructionPointer', value,
    )

  @kind.SET
  def _setKind(self, value: Kind) -> None:
    """
    Writes Qt's data member 'QV4::CppStackFrameBase::Kind
    QV4::CppStackFrameBase::kind'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, CppStackFrameBase.Kind):
      raise TypeException('kind', value, CppStackFrameBase.Kind)
    #  writes the data member Kind QV4::CppStackFrameBase::kind
    self.uglySide.call(
        'ritual_set_3QV417CppStackFrameBase4kind', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CppStackFrameBase:
    """
    Gives a new QV4::CppStackFrameBase made by Qt's copy constructor: a C++
    QV4::CppStackFrameBase of its own, which Python owns, holding what this
    one holds.
    """
    return CppStackFrameBase(self)

  def __deepcopy__(self, memo: dict) -> CppStackFrameBase:
    """As '__copy__': C++ copies a QV4::CppStackFrameBase whole."""
    return CppStackFrameBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CppStackFrameBase::CppStackFrameBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-cppstackframebase.html#CppStackFrameBase
    """
    #  QV4::CppStackFrameBase::CppStackFrameBase()
    self._noteCreation(CppStackFrameBase, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV417CppStackFrameBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CppStackFrameBase) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CppStackFrameBase::CppStackFrameBase(const QV4::CppStackFrameBase
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-cppstackframebase.html#CppStackFrameBase

    Parameters
    ----------

    other : CppStackFrameBase
      Passed on as a value: Qt reads the C++ QV4::CppStackFrameBase, which
      stays Python's own.
    """
    #  QV4::CppStackFrameBase::CppStackFrameBase(const QV4::CppStackFrameBase
    #      &other)
    self._noteCreation(CppStackFrameBase, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV417CppStackFrameBaseC1ERKS0_',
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
