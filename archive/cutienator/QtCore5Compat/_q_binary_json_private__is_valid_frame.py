"""
QBinaryJsonPrivate::IsValidFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBinaryJsonPrivate::IsValidFrame to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QBinaryJsonPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class IsValidFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBinaryJsonPrivate::IsValidFrame: a plain Python
  object standing in front of one C++ QBinaryJsonPrivate::IsValidFrame.

  C++ hands a QBinaryJsonPrivate::IsValidFrame around as a copy, so every C++
  QBinaryJsonPrivate::IsValidFrame behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QBinaryJsonPrivate::IsValidFrame yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QBinaryJsonPrivate::IsValidFrame that Python can read are attributes, 2 in
  all: 'base', 'size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBinaryJsonPrivate::IsValidFrame::~IsValidFrame()': the destructor:
    Python removes its C++ QBinaryJsonPrivate::IsValidFrame by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QBinaryJsonPrivate::IsValidFrame is created at the first use, not
    by 'QBinaryJsonPrivate::IsValidFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBinaryJsonPrivate::IsValidFrame back gives a copy
    the ritual made for Python, in a new cute
    QBinaryJsonPrivate::IsValidFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBinaryJsonPrivate::IsValidFrame'

  #  Qt's '~QBinaryJsonPrivate::IsValidFrame()'. Naming it makes this a value
  #  class: Python owns every C++ QBinaryJsonPrivate::IsValidFrame behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18QBinaryJsonPrivate12IsValidFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBinaryJsonPrivate::IsValidFrame, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  base = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.GET
  def _getBase(self) -> Optional[QBinaryJsonPrivate.Base]:
    """
    Reads Qt's data member 'const QBinaryJsonPrivate::Base *
    QBinaryJsonPrivate::IsValidFrame::base'.
    """
    #  reads the data member const Base *
    #      QBinaryJsonPrivate::IsValidFrame::base
    address = self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate12IsValidFrame4base',
    )
    return QBinaryJsonPrivate.Base._cuteAt(address)

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'uint QBinaryJsonPrivate::IsValidFrame::size'.
    """
    #  reads the data member uint QBinaryJsonPrivate::IsValidFrame::size
    return self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate12IsValidFrame4size',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.SET
  def _setBase(self, value: QBinaryJsonPrivate.Base) -> None:
    """
    Writes Qt's data member 'const QBinaryJsonPrivate::Base *
    QBinaryJsonPrivate::IsValidFrame::base'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QBinaryJsonPrivate.Base, NoneType)):
      raise TypeException('base', value, QBinaryJsonPrivate.Base, NoneType)
    #  writes the data member const Base *
    #      QBinaryJsonPrivate::IsValidFrame::base
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate12IsValidFrame4base',
        self._addressOf(value),
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QBinaryJsonPrivate::IsValidFrame::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member uint QBinaryJsonPrivate::IsValidFrame::size
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate12IsValidFrame4size', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> IsValidFrame:
    """
    Gives a new QBinaryJsonPrivate::IsValidFrame made by Qt's copy
    constructor: a C++ QBinaryJsonPrivate::IsValidFrame of its own, which
    Python owns, holding what this one holds.
    """
    return IsValidFrame(self)

  def __deepcopy__(self, memo: dict) -> IsValidFrame:
    """As '__copy__': C++ copies a QBinaryJsonPrivate::IsValidFrame whole."""
    return IsValidFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QBinaryJsonPrivate.Base'], int)
  @overload(NoneType, int)
  def __init__(self, b: Optional[QBinaryJsonPrivate.Base], sz: int) -> None:
    """
    Notes what was given, for Qt's
    'QBinaryJsonPrivate::IsValidFrame::IsValidFrame(const Base *b, uint sz)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-isvalidframe.html#IsValidFrame

    Parameters
    ----------

    b : Optional[QBinaryJsonPrivate.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sz : int
      Passed on as it is.
    """
    #  QBinaryJsonPrivate::IsValidFrame::IsValidFrame(const Base *b, uint sz)
    self._noteCreation(IsValidFrame, lambda: Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN18QBinaryJsonPrivate12IsValidFrameC1EPKNS_4BaseEj',
        self._addressOf(b), sz,
    ))

  @overload(THIS)
  def __init__(self, other: IsValidFrame) -> None:
    """
    Notes what was given, for Qt's
    'QBinaryJsonPrivate::IsValidFrame::IsValidFrame(const
    QBinaryJsonPrivate::IsValidFrame &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-isvalidframe.html#IsValidFrame

    Parameters
    ----------

    other : IsValidFrame
      Passed on as a value: Qt reads the C++
      QBinaryJsonPrivate::IsValidFrame, which stays Python's own.
    """
    #  QBinaryJsonPrivate::IsValidFrame::IsValidFrame(const
    #      QBinaryJsonPrivate::IsValidFrame &other)
    self._noteCreation(IsValidFrame, lambda: Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN18QBinaryJsonPrivate12IsValidFrameC1ERKS0_',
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
