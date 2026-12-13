"""
QRangeModelDetails::AutoConnectContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ...cute import CuteNum
from ...occult import Rituals
from .. import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AutoConnectContext(QObject):
  """
  The cute side of Qt's QRangeModelDetails::AutoConnectContext: a plain
  Python object standing in front of one C++
  QRangeModelDetails::AutoConnectContext.

  It is built on the cute 'QObject', as Qt's
  QRangeModelDetails::AutoConnectContext is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QRangeModelDetails::AutoConnectContext yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QRangeModelDetails::AutoConnectContext that Python can read are attributes,
  1 in all: 'mapping'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRangeModelDetails::AutoConnectContext::~AutoConnectContext()': the
    destructor: Python never removes a C++
    QRangeModelDetails::AutoConnectContext.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QRangeModelDetails::AutoConnectContext is created by
    'QRangeModelDetails::AutoConnectContext(...)' at once, as Qt watches it
    from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRangeModelDetails::AutoConnectContext.
  - Qt tells when it has removed the C++
    QRangeModelDetails::AutoConnectContext. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  """

  #  The enums Qt writes inside QRangeModelDetails::AutoConnectContext, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class AutoConnectMapping(CuteNum, scoped=True):
    """
    The enum 'QRangeModelDetails::AutoConnectContext::AutoConnectMapping' of
    Qt, with the 2 names Qt gives in it. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Roles = Kee[int](0)
    Columns = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRangeModelDetails::AutoConnectContext'

  #  What C++ makes a QRangeModelDetails::AutoConnectContext of, unasked,
  #  where a QRangeModelDetails::AutoConnectContext is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QRangeModelDetails::AutoConnectContext is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QRangeModelDetails::AutoConnectContext Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRangeModelDetails_AutoConnectContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRangeModelDetails::AutoConnectContext, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  mapping = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mapping.GET
  def _getMapping(self) -> AutoConnectMapping:
    """
    Reads Qt's data member
    'QRangeModelDetails::AutoConnectContext::AutoConnectMapping
    QRangeModelDetails::AutoConnectContext::mapping'.
    """
    #  reads the data member AutoConnectMapping
    #      QRangeModelDetails::AutoConnectContext::mapping
    return AutoConnectContext.AutoConnectMapping(self.uglySide.call(
        'ritual_get_18QRangeModelDetails18AutoConnectContext7mapping',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mapping.SET
  def _setMapping(self, value: AutoConnectMapping) -> None:
    """
    Writes Qt's data member
    'QRangeModelDetails::AutoConnectContext::AutoConnectMapping
    QRangeModelDetails::AutoConnectContext::mapping'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, AutoConnectContext.AutoConnectMapping):
      raise TypeException(
          'mapping', value, AutoConnectContext.AutoConnectMapping)
    #  writes the data member AutoConnectMapping
    #      QRangeModelDetails::AutoConnectContext::mapping
    self.uglySide.call(
        'ritual_set_18QRangeModelDetails18AutoConnectContext7mapping',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's
    'QRangeModelDetails::AutoConnectContext::AutoConnectContext(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodeldetails-autoconnectcontext.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRangeModelDetails::AutoConnectContext::AutoConnectContext(QObject
    #      *parent)
    self._noteCreation(AutoConnectContext, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QRangeModelDetails18AutoConnectContextC1EP7QObject',
        self._addressOf(parent),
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
