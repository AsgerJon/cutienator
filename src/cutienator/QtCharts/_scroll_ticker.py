"""
ScrollTicker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/scroller_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means ScrollTicker to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QTimerEvent
  from . import Scroller
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTimerEvent = WAIT['QTimerEvent']
  Scroller = WAIT['Scroller']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScrollTicker(QObject):
  """
  The cute side of Qt's ScrollTicker: a plain Python object standing in front
  of one C++ ScrollTicker.

  It is built on the cute 'QObject', as Qt's ScrollTicker is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's ScrollTicker that has a ritual and that Python can
  call so far, 5 names in all: 'metaObject', 'tr', 'start', 'stop',
  'timerEvent'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's ScrollTicker that Python can read are attributes, 1 in
  all: 'm_scroller'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *ScrollTicker::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int ScrollTicker::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ ScrollTicker is created at the first use, not by
    'ScrollTicker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ScrollTicker.
  - Qt tells when it has removed the C++ ScrollTicker. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString ScrollTicker::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/scrollticker.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString ScrollTicker::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN12ScrollTicker2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ScrollTicker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScrollTicker, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_scroller = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scroller.GET
  def _getM_scroller(self) -> Optional[Scroller]:
    """
    Reads Qt's data member 'Scroller * ScrollTicker::m_scroller'.
    """
    #  reads the data member Scroller * ScrollTicker::m_scroller
    address = self.uglySide.call('ritual_get_12ScrollTicker10m_scroller')
    from . import Scroller
    return Scroller._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *ScrollTicker::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/scrollticker.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *ScrollTicker::metaObject() const
    address = self.uglySide.call('ritual_ZNK12ScrollTicker10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scroller.SET
  def _setM_scroller(self, value: Scroller) -> None:
    """
    Writes Qt's data member 'Scroller * ScrollTicker::m_scroller'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import Scroller
    if not isinstance(value, (Scroller, NoneType)):
      raise TypeException('m_scroller', value, Scroller, NoneType)
    #  writes the data member Scroller * ScrollTicker::m_scroller
    self.uglySide.call(
        'ritual_set_12ScrollTicker10m_scroller',
        self._addressOf(value, 'Scroller'),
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

  @overload(Scroller)
  @overload(NoneType)
  @overload(Scroller, QObject)
  @overload(Scroller, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      scroller: Optional[Scroller],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'ScrollTicker::ScrollTicker(Scroller
    *scroller, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/scrollticker.html#ScrollTicker

    Parameters
    ----------

    scroller : Optional[Scroller]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  ScrollTicker::ScrollTicker(Scroller *scroller, QObject *parent)
    self._noteCreation(ScrollTicker, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN12ScrollTickerC1EP8ScrollerP7QObject',
        self._addressOf(scroller, 'Scroller'), self._addressOf(parent,
        'QObject'),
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

  @overload(int)
  def start(self, interval: int) -> None:
    """
    Calls Qt's 'void ScrollTicker::start(int interval)'.

    Qt's own words: https://doc.qt.io/qt-6/scrollticker.html#start

    Parameters
    ----------

    interval : int
      Passed on as it is.
    """
    #  void ScrollTicker::start(int interval)
    self.uglySide.call('ritual_ZN12ScrollTicker5startEi', interval)

  def stop(self) -> None:
    """
    Calls Qt's 'void ScrollTicker::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/scrollticker.html#stop
    """
    #  void ScrollTicker::stop()
    self.uglySide.call('ritual_ZN12ScrollTicker4stopEv')

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void ScrollTicker::timerEvent(QTimerEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/scrollticker.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ScrollTicker::timerEvent(QTimerEvent *event)
    ritual = 'ritual_ZN12ScrollTicker10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12ScrollTicker10timerEventEP11QTimerEvent'
    self.uglySide.call(ritual, self._addressOf(event))
