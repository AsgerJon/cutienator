"""
QPdfPageSelectorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfpageselector_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPdfPageSelectorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfPageSelectorPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPdfPageSelectorPrivate: a plain Python object
  standing in front of one C++ QPdfPageSelectorPrivate.

  C++ hands a QPdfPageSelectorPrivate around as a copy, so every C++
  QPdfPageSelectorPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPdfPageSelectorPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPdfPageSelectorPrivate that Python can read are attributes, 1 in all:
  'spinBox'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPdfPageSelectorPrivate::~QPdfPageSelectorPrivate()': the
    destructor: Python removes its C++ QPdfPageSelectorPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QPdfPageSelectorPrivate is created at the first use, not by
    'QPdfPageSelectorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPdfPageSelectorPrivate back gives a copy the ritual
    made for Python, in a new cute QPdfPageSelectorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfPageSelectorPrivate'

  #  Qt's '~QPdfPageSelectorPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPdfPageSelectorPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QPdfPageSelectorPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfPageSelectorPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  spinBox = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spinBox.GET
  def _getSpinBox(self) -> Optional[QPdfPageSelectorSpinBox]:
    """
    Reads Qt's data member 'QPdfPageSelectorSpinBox *
    QPdfPageSelectorPrivate::spinBox'.
    """
    #  reads the data member QPdfPageSelectorSpinBox *
    #      QPdfPageSelectorPrivate::spinBox
    address = self.uglySide.call(
        'ritual_get_23QPdfPageSelectorPrivate7spinBox',
    )
    from . import QPdfPageSelectorSpinBox
    return QPdfPageSelectorSpinBox._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spinBox.SET
  def _setSpinBox(self, value: QPdfPageSelectorSpinBox) -> None:
    """
    Writes Qt's data member 'QPdfPageSelectorSpinBox *
    QPdfPageSelectorPrivate::spinBox'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPdfPageSelectorSpinBox
    if not isinstance(value, (QPdfPageSelectorSpinBox, NoneType)):
      raise TypeException(
          'spinBox', value, QPdfPageSelectorSpinBox, NoneType)
    #  writes the data member QPdfPageSelectorSpinBox *
    #      QPdfPageSelectorPrivate::spinBox
    self.uglySide.call(
        'ritual_set_23QPdfPageSelectorPrivate7spinBox',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPdfPageSelectorPrivate:
    """
    Gives a new QPdfPageSelectorPrivate made by Qt's copy constructor: a C++
    QPdfPageSelectorPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPdfPageSelectorPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPdfPageSelectorPrivate:
    """As '__copy__': C++ copies a QPdfPageSelectorPrivate whole."""
    return QPdfPageSelectorPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPdfPageSelectorPrivate::QPdfPageSelectorPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorprivate.html
    """
    #  QPdfPageSelectorPrivate::QPdfPageSelectorPrivate()
    self._noteCreation(QPdfPageSelectorPrivate, lambda: Rituals.callFrom(
        'QtPdfWidgets', 'ritual_ZN23QPdfPageSelectorPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPdfPageSelectorPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPdfPageSelectorPrivate::QPdfPageSelectorPrivate(const
    QPdfPageSelectorPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorprivate.html

    Parameters
    ----------

    other : QPdfPageSelectorPrivate
      Passed on as a value: Qt reads the C++ QPdfPageSelectorPrivate, which
      stays Python's own.
    """
    #  QPdfPageSelectorPrivate::QPdfPageSelectorPrivate(const
    #      QPdfPageSelectorPrivate &other)
    self._noteCreation(QPdfPageSelectorPrivate, lambda: Rituals.callFrom(
        'QtPdfWidgets', 'ritual_ZN23QPdfPageSelectorPrivateC1ERKS_',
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
