"""
QStringConverterBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringconverter_base.h, Qt 6.12.0. Changes made here are lost,
#  save 'State.__init__' (both forms), 'State.__doc__', written by hand on
#  2026-12-12, and 'State.flags', 'State._getFlags', 'State._setFlags',
#  'State.__doc__', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QStringConverterBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStringConverterBase: a plain Python object standing
  in front of one C++ QStringConverterBase.

  What exists
  -----------

  No function of Qt's QStringConverterBase yet. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStringConverterBase::~QStringConverterBase()': the destructor:
    Python never removes a C++ QStringConverterBase.
  - Qt's 'QStringConverterBase::QStringConverterBase(QStringConverterBase
    &&a0)': takes a type Python has no way to hand over yet.
  - Qt's 'QStringConverterBase
    &QStringConverterBase::operator=(QStringConverterBase &&a0)': assignment:
    Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QStringConverterBase is created at the first use, not by
    'QStringConverterBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStringConverterBase.
  """

  #  The enums Qt writes inside QStringConverterBase, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags, scoped=True):
    """
    The flags enum 'QStringConverterBase::Flag' of Qt, with the 6 names Qt
    gives in it. Qt names the type of its combinations
    'QStringConverterBase::Flags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    Default = 0x0
    Stateless = 0x1
    ConvertInvalidToNull = 0x2
    WriteBom = 0x4
    ConvertInitialBom = 0x8
    UsesIcu = 0x10

  Flags = Flag

  #  The classes Qt writes inside QStringConverterBase, each a class in here
  #  as in C++.

  class State(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStringConverterBase::State: a plain Python object
    standing in front of one C++ QStringConverterBase::State.

    What exists
    -----------

    Every function of Qt's QStringConverterBase::State that has a ritual and
    that Python can call so far, 2 names in all: 'clear', 'reset'. It can be
    made from Python, in 2 ways, written by hand; see '__init__'. The data
    members of Qt's QStringConverterBase::State that Python can read are
    attributes, 5 in all: 'flags', 'internalState', 'remainingChars',
    'invalidChars', 'clearFn'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStringConverterBase::State::~State()': the destructor: Python
      removes by it a C++ QStringConverterBase::State 'State(...)' made, and
      no other.
    - Qt's 'State &QStringConverterBase::State::operator=(State &&other)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'writes the data member ClearDataFn
      QStringConverterBase::State::clearFn': a data member of a type Python
      has no way to hand over yet.

    What has no ritual
    ------------------

    2 of the 8 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QStringConverterBase::State is made at once, by
      'QStringConverterBase.State(...)', and is Python's own: removed by
      Qt's destructor when the cute object goes. Written by hand.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++; flags of another enum than
      'QStringConverterBase.Flag', or another object than a State, with
      'TypeException'.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes a C++ QStringConverterBase::State it did not
      make.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStringConverterBase::State'

    #  Qt's '~QStringConverterBase::State()'. C++ cannot copy the class, and
    #  nothing of Qt takes one over, so Python owns the C++
    #  QStringConverterBase::State behind a cute one a program made, and
    #  removes it by this ritual when the cute object goes.
    __delete_ritual__ = 'ritual_ZN20QStringConverterBase5StateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStringConverterBase::State, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    internalState = Field()
    remainingChars = Field()
    invalidChars = Field()
    clearFn = Field()
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @internalState.GET
    def _getInternalState(self) -> int:
      """
      Reads Qt's data member 'int
      QStringConverterBase::State::internalState'.
      """
      #  reads the data member int QStringConverterBase::State::internalState
      return self.uglySide.call(
          'ritual_get_20QStringConverterBase5State13internalState',
      )

    @remainingChars.GET
    def _getRemainingChars(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QStringConverterBase::State::remainingChars'.
      """
      #  reads the data member qsizetype
      #      QStringConverterBase::State::remainingChars
      return self.uglySide.call(
          'ritual_get_20QStringConverterBase5State14remainingChars',
      )

    @invalidChars.GET
    def _getInvalidChars(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QStringConverterBase::State::invalidChars'.
      """
      #  reads the data member qsizetype
      #      QStringConverterBase::State::invalidChars
      return self.uglySide.call(
          'ritual_get_20QStringConverterBase5State12invalidChars',
      )

    @clearFn.GET
    def _getClearFn(self) -> Optional[int]:
      """
      Reads Qt's data member 'QStringConverterBase::State::ClearDataFn
      QStringConverterBase::State::clearFn'.
      """
      #  reads the data member ClearDataFn
      #      QStringConverterBase::State::clearFn
      return self.uglySide.call(
          'ritual_get_20QStringConverterBase5State7clearFn',
      )

    @flags.GET
    def _getFlags(self) -> QStringConverterBase.Flags:
      """
      Reads Qt's data member 'Flags QStringConverterBase::State::flags'.
      Written by hand on 2026-12-22.
      """
      #  reads the data member Flags QStringConverterBase::State::flags
      return QStringConverterBase.Flags(self.uglySide.call(
          'ritual_get_20QStringConverterBase5State5flags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.SET
    def _setFlags(self, value: QStringConverterBase.Flags) -> None:
      """
      Writes Qt's data member 'Flags QStringConverterBase::State::flags'.
      Anything but a member of 'QStringConverterBase.Flag', or a combination
      of them, is refused with 'TypeException'. Written by hand on
      2026-12-22.
      """
      if not isinstance(value, QStringConverterBase.Flags):
        raise TypeException('flags', value, QStringConverterBase.Flags)
      #  writes the data member Flags QStringConverterBase::State::flags
      self.uglySide.call(
          'ritual_set_20QStringConverterBase5State5flags', value.value,
      )

    @internalState.SET
    def _setInternalState(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QStringConverterBase::State::internalState'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('internalState', value, int)
      #  writes the data member int
      #      QStringConverterBase::State::internalState
      self.uglySide.call(
          'ritual_set_20QStringConverterBase5State13internalState', value,
      )

    @remainingChars.SET
    def _setRemainingChars(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QStringConverterBase::State::remainingChars'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('remainingChars', value, int)
      #  writes the data member qsizetype
      #      QStringConverterBase::State::remainingChars
      self.uglySide.call(
          'ritual_set_20QStringConverterBase5State14remainingChars', value,
      )

    @invalidChars.SET
    def _setInvalidChars(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QStringConverterBase::State::invalidChars'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('invalidChars', value, int)
      #  writes the data member qsizetype
      #      QStringConverterBase::State::invalidChars
      self.uglySide.call(
          'ritual_set_20QStringConverterBase5State12invalidChars', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(CuteFlags)
    def __init__(self, f: Optional[CuteFlags] = None) -> None:
      """
      Makes a QStringConverterBase::State by Qt's 'constexpr
      QStringConverterBase::State::State(Flags f) noexcept':
      'QStringConverterBase.State(QStringConverterBase.Flag.Stateless)'.
      Written by hand on 2026-12-12, on the ritual
      'ritual_ZN20QStringConverterBase5StateC1E6QFlagsINS_4FlagEE'.

      The signature names 'CuteFlags', and the body asks for
      'QStringConverterBase.Flag': the class State is written inside
      QStringConverterBase, whose body is not done while this one runs, so
      the enum cannot be named in the signature.

      The C++ QStringConverterBase::State is made at once and is Python's
      own, removed by Qt's destructor, which clears what a converter left
      in it, when the cute object goes.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringconverterbase-state.html

      Parameters
      ----------

      f : Optional[CuteFlags]
        A member of 'QStringConverterBase.Flag', or a combination of them,
        passed on as its number. May be left out, as in Qt: it is then
        'QStringConverterBase.Flag.Default'.

      Raises
      ------

      TypeException
        'f' is flags of another enum than 'QStringConverterBase.Flag'.
      """
      #  QStringConverterBase::State::State(Flags f)
      flags = QStringConverterBase.Flag.Default if f is None else f
      if not isinstance(flags, QStringConverterBase.Flag):
        raise TypeException('f', f, QStringConverterBase.Flag)
      self._noteCreation(
          QStringConverterBase.State, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN20QStringConverterBase5StateC1E6QFlagsINS_4FlagEE',
              flags.value,
          ))
      #  Made at once. It is Python's own by the '__delete_ritual__' the
      #  class names (since 2026-12-13, the ledger's P65).
      self._getUglySide()

    @overload(CuteMixin)
    def __init__(self, other: CuteMixin) -> None:
      """
      Makes a QStringConverterBase::State by Qt's
      'QStringConverterBase::State::State(State &&other) noexcept':
      'QStringConverterBase.State(other)'. Written by hand on 2026-12-12,
      on the ritual 'ritual_ZN20QStringConverterBase5StateC1EOS0_'.

      Qt forbids copying a State, so Python cannot hand Qt a copy and keep
      its own, as it does for other values moved in: 'other' is moved in,
      as in C++. The new State takes over what 'other' holds, its flags,
      'remainingChars', 'invalidChars', the data a converter left in it
      and the function that clears that data; Qt's move constructor
      leaves 'internalState' at 0. 'other' keeps its flags and its numbers
      and no longer clears the data, which the new State does. Use 'other'
      no further for converting, as in C++: the data it still points at
      belongs to the new State.

      The C++ QStringConverterBase::State is made at once and is Python's
      own, removed by Qt's destructor when the cute object goes.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringconverterbase-state.html

      Parameters
      ----------

      other : CuteMixin
        The QStringConverterBase.State to move in.

      Raises
      ------

      TypeException
        'other' is no QStringConverterBase.State.
      """
      #  QStringConverterBase::State::State(State &&other)
      if not isinstance(other, QStringConverterBase.State):
        raise TypeException('other', other, QStringConverterBase.State)
      self._noteCreation(
          QStringConverterBase.State, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN20QStringConverterBase5StateC1EOS0_',
              self._valueOf(other),
          ))
      #  Made at once, so the move takes 'other' as it stands now. It is
      #  Python's own, as in the other form.
      self._getUglySide()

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

    def clear(self) -> None:
      """
      Calls Qt's 'void QStringConverterBase::State::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringconverterbase-state.html#clear
      """
      #  void QStringConverterBase::State::clear()
      self.uglySide.call('ritual_ZN20QStringConverterBase5State5clearEv')

    def reset(self) -> None:
      """
      Calls Qt's 'void QStringConverterBase::State::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringconverterbase-state.html#reset
      """
      #  void QStringConverterBase::State::reset()
      self.uglySide.call('ritual_ZN20QStringConverterBase5State5resetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringConverterBase'

  #  Qt's '~QStringConverterBase()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QStringConverterBase behind
  #  a cute one a program made, and removes it by this ritual when the cute
  #  object goes.
  __delete_ritual__ = 'ritual_ZN20QStringConverterBaseD1Ev'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStringConverterBase::QStringConverterBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringconverterbase.html#QStringConverterBase
    """
    #  QStringConverterBase::QStringConverterBase()
    self._noteCreation(QStringConverterBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QStringConverterBaseC1Ev',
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
