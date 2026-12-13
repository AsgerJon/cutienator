"""
QStringTokenizerBaseBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringtokenizer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import Qt


class QStringTokenizerBaseBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStringTokenizerBaseBase: a plain Python object
  standing in front of one C++ QStringTokenizerBaseBase.

  C++ hands a QStringTokenizerBaseBase around as a copy, so every C++
  QStringTokenizerBaseBase behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStringTokenizerBaseBase yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QStringTokenizerBaseBase that Python can read are attributes, 2 in all:
  'm_sb', 'm_cs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStringTokenizerBaseBase::~QStringTokenizerBaseBase()': the
    destructor: Python removes its C++ QStringTokenizerBaseBase by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QStringTokenizerBaseBase is created by
    'QStringTokenizerBaseBase(...)' at once where it is handed a cute object,
    a list, a map or memory, which Qt reads as it is then, as C++ does; else
    at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStringTokenizerBaseBase back gives a copy the ritual
    made for Python, in a new cute QStringTokenizerBaseBase.
  """

  #  The classes Qt writes inside QStringTokenizerBaseBase, each a class in
  #  here as in C++.

  class tokenizer_state(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QStringTokenizerBaseBase::tokenizer_state: a plain
    Python object standing in front of one C++
    QStringTokenizerBaseBase::tokenizer_state.

    C++ hands a QStringTokenizerBaseBase::tokenizer_state around as a copy,
    so every C++ QStringTokenizerBaseBase::tokenizer_state behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QStringTokenizerBaseBase::tokenizer_state that has
    a ritual and that Python can call so far, 2 names in all: '__eq__',
    '__ne__'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QStringTokenizerBaseBase::tokenizer_state that Python can
    read are attributes, 3 in all: 'start', 'end', 'extra'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QStringTokenizerBaseBase::tokenizer_state::~tokenizer_state()':
      the destructor: Python removes its C++
      QStringTokenizerBaseBase::tokenizer_state by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QStringTokenizerBaseBase::tokenizer_state is created by
      'QStringTokenizerBaseBase::tokenizer_state(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QStringTokenizerBaseBase::tokenizer_state back
      gives a copy the ritual made for Python, in a new cute
      QStringTokenizerBaseBase::tokenizer_state.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QStringTokenizerBaseBase::tokenizer_state'

    #  Qt's '~QStringTokenizerBaseBase::tokenizer_state()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QStringTokenizerBaseBase::tokenizer_state behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QStringTokenizerBaseBase15tokenizer_stateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QStringTokenizerBaseBase::tokenizer_state,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    start = Field()
    end = Field()
    extra = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.GET
    def _getStart(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QStringTokenizerBaseBase::tokenizer_state::start'.
      """
      #  reads the data member qsizetype
      #      QStringTokenizerBaseBase::tokenizer_state::start
      return self.uglySide.call(
          'ritual_get_24QStringTokenizerBaseBase15tokenizer_state5start',
      )

    @end.GET
    def _getEnd(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QStringTokenizerBaseBase::tokenizer_state::end'.
      """
      #  reads the data member qsizetype
      #      QStringTokenizerBaseBase::tokenizer_state::end
      return self.uglySide.call(
          'ritual_get_24QStringTokenizerBaseBase15tokenizer_state3end',
      )

    @extra.GET
    def _getExtra(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QStringTokenizerBaseBase::tokenizer_state::extra'.
      """
      #  reads the data member qsizetype
      #      QStringTokenizerBaseBase::tokenizer_state::extra
      return self.uglySide.call(
          'ritual_get_24QStringTokenizerBaseBase15tokenizer_state5extra',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.SET
    def _setStart(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QStringTokenizerBaseBase::tokenizer_state::start'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('start', value, int)
      #  writes the data member qsizetype
      #      QStringTokenizerBaseBase::tokenizer_state::start
      self.uglySide.call(
          'ritual_set_24QStringTokenizerBaseBase15tokenizer_state5start',
          value,
      )

    @end.SET
    def _setEnd(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QStringTokenizerBaseBase::tokenizer_state::end'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('end', value, int)
      #  writes the data member qsizetype
      #      QStringTokenizerBaseBase::tokenizer_state::end
      self.uglySide.call(
          'ritual_set_24QStringTokenizerBaseBase15tokenizer_state3end',
          value,
      )

    @extra.SET
    def _setExtra(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QStringTokenizerBaseBase::tokenizer_state::extra'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('extra', value, int)
      #  writes the data member qsizetype
      #      QStringTokenizerBaseBase::tokenizer_state::extra
      self.uglySide.call(
          'ritual_set_24QStringTokenizerBaseBase15tokenizer_state5extra',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> tokenizer_state:
      """
      Gives a new QStringTokenizerBaseBase::tokenizer_state made by Qt's copy
      constructor: a C++ QStringTokenizerBaseBase::tokenizer_state of its
      own, which Python owns, holding what this one holds.
      """
      return QStringTokenizerBaseBase.tokenizer_state(self)

    def __deepcopy__(self, memo: dict) -> tokenizer_state:
      """As '__copy__': C++ copies a QStringTokenizerBaseBase::tokenizer_state whole."""
      return QStringTokenizerBaseBase.tokenizer_state(self)

    @overload(THIS)
    def __eq__(self, rhs: QStringTokenizerBaseBase.tokenizer_state) -> bool:
      """
      Calls Qt's 'bool operator==(tokenizer_state lhs, tokenizer_state rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringtokenizerbasebase-tokenizer_state.html

      Parameters
      ----------

      rhs : QStringTokenizerBaseBase.tokenizer_state
        Passed on as a value: Qt reads the C++
        QStringTokenizerBaseBase::tokenizer_state, which stays Python's own.
      """
      #  bool operator==(tokenizer_state lhs, tokenizer_state rhs)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZeqN24QStringTokenizerBaseBase15tokenizer_stateES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: QStringTokenizerBaseBase.tokenizer_state) -> bool:
      """
      Calls Qt's 'bool operator!=(tokenizer_state lhs, tokenizer_state rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringtokenizerbasebase-tokenizer_state.html

      Parameters
      ----------

      rhs : QStringTokenizerBaseBase.tokenizer_state
        Passed on as a value: Qt reads the C++
        QStringTokenizerBaseBase::tokenizer_state, which stays Python's own.
      """
      #  bool operator!=(tokenizer_state lhs, tokenizer_state rhs)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZneN24QStringTokenizerBaseBase15tokenizer_stateES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QStringTokenizerBaseBase::tokenizer_state::tokenizer_state()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringtokenizerbasebase-tokenizer_state.html
      """
      #  QStringTokenizerBaseBase::tokenizer_state::tokenizer_state()
      self._noteCreation(
          QStringTokenizerBaseBase.tokenizer_state, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN24QStringTokenizerBaseBase15tokenizer_stateC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QStringTokenizerBaseBase.tokenizer_state,
    ) -> None:
      """
      Calls Qt's
      'QStringTokenizerBaseBase::tokenizer_state::tokenizer_state(const
      QStringTokenizerBaseBase::tokenizer_state &other)' at once, as C++
      does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qstringtokenizerbasebase-tokenizer_state.html

      Parameters
      ----------

      other : QStringTokenizerBaseBase.tokenizer_state
        Passed on as a value: Qt reads the C++
        QStringTokenizerBaseBase::tokenizer_state, which stays Python's own.
      """
      #  QStringTokenizerBaseBase::tokenizer_state::tokenizer_state(const
      #      QStringTokenizerBaseBase::tokenizer_state &other)
      self._noteCreation(
          QStringTokenizerBaseBase.tokenizer_state, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN24QStringTokenizerBaseBase15tokenizer_stateC1ERKS0_',
              self._valueOf(other),
          ))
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringTokenizerBaseBase'

  #  Qt's '~QStringTokenizerBaseBase()'. Naming it makes this a value class:
  #  Python owns every C++ QStringTokenizerBaseBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QStringTokenizerBaseBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStringTokenizerBaseBase, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sb = Field()
  m_cs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sb.GET
  def _getM_sb(self) -> Qt.SplitBehavior:
    """
    Reads Qt's data member 'Qt::SplitBehavior
    QStringTokenizerBaseBase::m_sb'.
    """
    #  reads the data member Qt::SplitBehavior QStringTokenizerBaseBase::m_sb
    return Qt.SplitBehavior(self.uglySide.call(
        'ritual_get_24QStringTokenizerBaseBase4m_sb',
    ))

  @m_cs.GET
  def _getM_cs(self) -> Qt.CaseSensitivity:
    """
    Reads Qt's data member 'Qt::CaseSensitivity
    QStringTokenizerBaseBase::m_cs'.
    """
    #  reads the data member Qt::CaseSensitivity
    #      QStringTokenizerBaseBase::m_cs
    return Qt.CaseSensitivity(self.uglySide.call(
        'ritual_get_24QStringTokenizerBaseBase4m_cs',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sb.SET
  def _setM_sb(self, value: Qt.SplitBehavior) -> None:
    """
    Writes Qt's data member 'Qt::SplitBehavior
    QStringTokenizerBaseBase::m_sb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.SplitBehavior):
      raise TypeException('m_sb', value, Qt.SplitBehavior)
    #  writes the data member Qt::SplitBehavior
    #      QStringTokenizerBaseBase::m_sb
    self.uglySide.call(
        'ritual_set_24QStringTokenizerBaseBase4m_sb', value.value,
    )

  @m_cs.SET
  def _setM_cs(self, value: Qt.CaseSensitivity) -> None:
    """
    Writes Qt's data member 'Qt::CaseSensitivity
    QStringTokenizerBaseBase::m_cs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.CaseSensitivity):
      raise TypeException('m_cs', value, Qt.CaseSensitivity)
    #  writes the data member Qt::CaseSensitivity
    #      QStringTokenizerBaseBase::m_cs
    self.uglySide.call(
        'ritual_set_24QStringTokenizerBaseBase4m_cs', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStringTokenizerBaseBase:
    """
    Gives a new QStringTokenizerBaseBase made by Qt's copy constructor: a C++
    QStringTokenizerBaseBase of its own, which Python owns, holding what this
    one holds.
    """
    return QStringTokenizerBaseBase(self)

  def __deepcopy__(self, memo: dict) -> QStringTokenizerBaseBase:
    """As '__copy__': C++ copies a QStringTokenizerBaseBase whole."""
    return QStringTokenizerBaseBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.SplitBehavior, Qt.CaseSensitivity)
  def __init__(self, sb: Qt.SplitBehavior, cs: Qt.CaseSensitivity) -> None:
    """
    Notes what was given, for Qt's
    'QStringTokenizerBaseBase::QStringTokenizerBaseBase(Qt::SplitBehavior sb,
    Qt::CaseSensitivity cs)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringtokenizerbasebase.html

    Parameters
    ----------

    sb : Qt.SplitBehavior
      Passed on as its number.

    cs : Qt.CaseSensitivity
      Passed on as its number.
    """
    #  QStringTokenizerBaseBase::QStringTokenizerBaseBase(Qt::SplitBehavior
    #      sb, Qt::CaseSensitivity cs)
    self._noteCreation(QStringTokenizerBaseBase, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN24QStringTokenizerBaseBaseC1E6QFlagsIN2Qt18SplitBehaviorF'
        'lagsEENS1_15CaseSensitivityE',
        sb.value, cs.value,
    ))

  @overload(THIS)
  def __init__(self, other: QStringTokenizerBaseBase) -> None:
    """
    Calls Qt's 'QStringTokenizerBaseBase::QStringTokenizerBaseBase(const
    QStringTokenizerBaseBase &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringtokenizerbasebase.html

    Parameters
    ----------

    other : QStringTokenizerBaseBase
      Passed on as a value: Qt reads the C++ QStringTokenizerBaseBase, which
      stays Python's own.
    """
    #  QStringTokenizerBaseBase::QStringTokenizerBaseBase(const
    #      QStringTokenizerBaseBase &other)
    self._noteCreation(QStringTokenizerBaseBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QStringTokenizerBaseBaseC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
