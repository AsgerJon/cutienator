"""
QQuickFocusFrameDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickfocusframe_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFocusFrameDescription to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QQuickFocusFrameDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickFocusFrameDescription: a plain Python object
  standing in front of one C++ QQuickFocusFrameDescription.

  C++ hands a QQuickFocusFrameDescription around as a copy, so every C++
  QQuickFocusFrameDescription behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickFocusFrameDescription that has a ritual and
  that Python can call so far, 1 name in all: 'isValid'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickFocusFrameDescription that Python can read are attributes, 3 in all:
  'target', 'margins', 'radius'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickFocusFrameDescription::~QQuickFocusFrameDescription()': the
    destructor: Python removes its C++ QQuickFocusFrameDescription by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickFocusFrameDescription is created at the first use, not by
    'QQuickFocusFrameDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickFocusFrameDescription back gives a copy the
    ritual made for Python, in a new cute QQuickFocusFrameDescription.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFocusFrameDescription'

  #  Qt's '~QQuickFocusFrameDescription()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickFocusFrameDescription behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQuickFocusFrameDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickFocusFrameDescription, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  target = Field()
  margins = Field()
  radius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickFocusFrameDescription::target'.
    """
    #  reads the data member QQuickItem * QQuickFocusFrameDescription::target
    address = self.uglySide.call(
        'ritual_get_27QQuickFocusFrameDescription6target',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @margins.GET
  def _getMargins(self) -> QQuickStyleMargins:
    """
    Reads Qt's data member 'QQuickStyleMargins
    QQuickFocusFrameDescription::margins' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickFocusFrameDescription. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickStyleMargins
    #      QQuickFocusFrameDescription::margins
    address = self.uglySide.call(
        'ritual_get_27QQuickFocusFrameDescription7margins',
    )
    from . import QQuickStyleMargins
    return QQuickStyleMargins._cuteInside(address, self)

  @radius.GET
  def _getRadius(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickFocusFrameDescription::radius'.
    """
    #  reads the data member const qreal QQuickFocusFrameDescription::radius
    return self.uglySide.call(
        'ritual_get_27QQuickFocusFrameDescription6radius',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickFocusFrameDescription::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfocusframedescription.html#isValid
    """
    #  bool QQuickFocusFrameDescription::isValid() const
    return self.uglySide.call(
        'ritual_ZNK27QQuickFocusFrameDescription7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickFocusFrameDescription::target'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('target', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickFocusFrameDescription::target
    self.uglySide.call(
        'ritual_set_27QQuickFocusFrameDescription6target',
        self._addressOf(value),
    )

  @margins.SET
  def _setMargins(self, value: QQuickStyleMargins) -> None:
    """
    Writes Qt's data member 'QQuickStyleMargins
    QQuickFocusFrameDescription::margins'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickStyleMargins
    if not isinstance(value, QQuickStyleMargins):
      raise TypeException('margins', value, QQuickStyleMargins)
    #  writes the data member QQuickStyleMargins
    #      QQuickFocusFrameDescription::margins
    self.uglySide.call(
        'ritual_set_27QQuickFocusFrameDescription7margins',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickFocusFrameDescription:
    """
    Gives a new QQuickFocusFrameDescription made by Qt's copy constructor: a
    C++ QQuickFocusFrameDescription of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickFocusFrameDescription(self)

  def __deepcopy__(self, memo: dict) -> QQuickFocusFrameDescription:
    """As '__copy__': C++ copies a QQuickFocusFrameDescription whole."""
    return QQuickFocusFrameDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFocusFrameDescription::QQuickFocusFrameDescription()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfocusframedescription.html
    """
    #  QQuickFocusFrameDescription::QQuickFocusFrameDescription()
    self._noteCreation(QQuickFocusFrameDescription, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN27QQuickFocusFrameDescriptionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickFocusFrameDescription) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFocusFrameDescription::QQuickFocusFrameDescription(const
    QQuickFocusFrameDescription &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfocusframedescription.html

    Parameters
    ----------

    other : QQuickFocusFrameDescription
      Passed on as a value: Qt reads the C++ QQuickFocusFrameDescription,
      which stays Python's own.
    """
    #  QQuickFocusFrameDescription::QQuickFocusFrameDescription(const
    #      QQuickFocusFrameDescription &other)
    self._noteCreation(QQuickFocusFrameDescription, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN27QQuickFocusFrameDescriptionC1ERKS_',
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
