"""
QScreenOrientationChangeEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QScreen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScreenOrientationChangeEvent(QEvent):
  """
  The cute side of Qt's QScreenOrientationChangeEvent: a plain Python object
  standing in front of one C++ QScreenOrientationChangeEvent.

  It is built on the cute 'QEvent', as Qt's QScreenOrientationChangeEvent is
  built on Qt's QEvent, and has everything that class has.

  C++ hands a QScreenOrientationChangeEvent around as a copy, so every C++
  QScreenOrientationChangeEvent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QScreenOrientationChangeEvent that has a ritual and
  that Python can call so far, 3 names in all: 'clone', 'screen',
  'orientation'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QScreenOrientationChangeEvent that Python can read are
  attributes, 2 in all: 'm_screen', 'm_orientation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScreenOrientationChangeEvent
    &QScreenOrientationChangeEvent::operator=(const
    QScreenOrientationChangeEvent &other)': assignment: Python binds a name
    and has no operator for it.
  - Qt's 'QScreenOrientationChangeEvent::~QScreenOrientationChangeEvent()':
    the destructor: Python removes its C++ QScreenOrientationChangeEvent by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QScreenOrientationChangeEvent is created at the first use, not by
    'QScreenOrientationChangeEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScreenOrientationChangeEvent back gives a copy the
    ritual made for Python, in a new cute QScreenOrientationChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScreenOrientationChangeEvent'

  #  A C++ QScreenOrientationChangeEvent Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScreenOrientationChangeEvent'

  #  Qt's '~QScreenOrientationChangeEvent()'. Naming it makes this a value
  #  class: Python owns every C++ QScreenOrientationChangeEvent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QScreenOrientationChangeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScreenOrientationChangeEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_screen = Field()
  m_orientation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_screen.GET
  def _getM_screen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QScreen *
    QScreenOrientationChangeEvent::m_screen'.
    """
    #  reads the data member QScreen *
    #      QScreenOrientationChangeEvent::m_screen
    address = self.uglySide.call(
        'ritual_get_29QScreenOrientationChangeEvent8m_screen',
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  @m_orientation.GET
  def _getM_orientation(self) -> Qt.ScreenOrientation:
    """
    Reads Qt's data member 'Qt::ScreenOrientation
    QScreenOrientationChangeEvent::m_orientation'.
    """
    #  reads the data member Qt::ScreenOrientation
    #      QScreenOrientationChangeEvent::m_orientation
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_get_29QScreenOrientationChangeEvent13m_orientation',
    ))

  def clone(self) -> Optional[QScreenOrientationChangeEvent]:
    """
    Calls Qt's 'QScreenOrientationChangeEvent
    *QScreenOrientationChangeEvent::clone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreenorientationchangeevent.html#clone

    Returns
    -------

    Optional[QScreenOrientationChangeEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreenOrientationChangeEvent *QScreenOrientationChangeEvent::clone()
    #      const
    ritual = 'ritual_ZNK29QScreenOrientationChangeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK29QScreenOrientationChangeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QScreenOrientationChangeEvent._cuteAt(address)

  def screen(self) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QScreenOrientationChangeEvent::screen() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreenorientationchangeevent.html#screen

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *QScreenOrientationChangeEvent::screen() const
    address = self.uglySide.call(
        'ritual_ZNK29QScreenOrientationChangeEvent6screenEv',
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  def orientation(self) -> Qt.ScreenOrientation:
    """
    Calls Qt's 'Qt::ScreenOrientation
    QScreenOrientationChangeEvent::orientation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreenorientationchangeevent.html#orientation

    Returns
    -------

    Qt.ScreenOrientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ScreenOrientation(number)' gives.
    """
    #  Qt::ScreenOrientation QScreenOrientationChangeEvent::orientation()
    #      const
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_ZNK29QScreenOrientationChangeEvent11orientationEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_screen.SET
  def _setM_screen(self, value: QScreen) -> None:
    """
    Writes Qt's data member 'QScreen *
    QScreenOrientationChangeEvent::m_screen'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QScreen
    if not isinstance(value, (QScreen, NoneType)):
      raise TypeException('m_screen', value, QScreen, NoneType)
    #  writes the data member QScreen *
    #      QScreenOrientationChangeEvent::m_screen
    self.uglySide.call(
        'ritual_set_29QScreenOrientationChangeEvent8m_screen',
        self._addressOf(value),
    )

  @m_orientation.SET
  def _setM_orientation(self, value: Qt.ScreenOrientation) -> None:
    """
    Writes Qt's data member 'Qt::ScreenOrientation
    QScreenOrientationChangeEvent::m_orientation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScreenOrientation):
      raise TypeException('m_orientation', value, Qt.ScreenOrientation)
    #  writes the data member Qt::ScreenOrientation
    #      QScreenOrientationChangeEvent::m_orientation
    self.uglySide.call(
        'ritual_set_29QScreenOrientationChangeEvent13m_orientation',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScreenOrientationChangeEvent:
    """
    Gives a new QScreenOrientationChangeEvent made by Qt's copy constructor:
    a C++ QScreenOrientationChangeEvent of its own, which Python owns,
    holding what this one holds.
    """
    return QScreenOrientationChangeEvent(self)

  def __deepcopy__(self, memo: dict) -> QScreenOrientationChangeEvent:
    """As '__copy__': C++ copies a QScreenOrientationChangeEvent whole."""
    return QScreenOrientationChangeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QScreenOrientationChangeEvent) -> None:
    """
    Notes what was given, for Qt's
    'QScreenOrientationChangeEvent::QScreenOrientationChangeEvent(const
    QScreenOrientationChangeEvent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreenorientationchangeevent.html

    Parameters
    ----------

    a0 : QScreenOrientationChangeEvent
      Passed on as a value: Qt reads the C++ QScreenOrientationChangeEvent,
      which stays Python's own.
    """
    #  QScreenOrientationChangeEvent::QScreenOrientationChangeEvent(const
    #      QScreenOrientationChangeEvent &a0)
    self._noteCreation(
        QScreenOrientationChangeEvent, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QScreenOrientationChangeEventC1ERKS_',
            self._valueOf(a0),
        ))

  @overload(QScreen, Qt.ScreenOrientation)
  @overload(NoneType, Qt.ScreenOrientation)
  def __init__(
      self,
      screen: Optional[QScreen],
      orientation: Qt.ScreenOrientation,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QScreenOrientationChangeEvent::QScreenOrientationChangeEvent(QScreen
    *screen, Qt::ScreenOrientation orientation)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscreenorientationchangeevent.html

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    orientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  QScreenOrientationChangeEvent::QScreenOrientationChangeEvent(QScreen
    #      *screen, Qt::ScreenOrientation orientation)
    self._noteCreation(
        QScreenOrientationChangeEvent, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN29QScreenOrientationChangeEventC1EP7QScreenN2Qt17Scre'
            'enOrientationE',
            self._addressOf(screen), orientation.value,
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
