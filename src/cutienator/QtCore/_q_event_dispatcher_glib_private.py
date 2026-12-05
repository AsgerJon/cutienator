"""
QEventDispatcherGlibPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qeventdispatcher_glib_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QEventDispatcherGlibPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QAbstractEventDispatcherPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEventDispatcherGlibPrivate(QAbstractEventDispatcherPrivate):
  """
  The cute side of Qt's QEventDispatcherGlibPrivate: a plain Python object
  standing in front of one C++ QEventDispatcherGlibPrivate.

  It is built on the cute 'QAbstractEventDispatcherPrivate', as Qt's
  QEventDispatcherGlibPrivate is built on Qt's
  QAbstractEventDispatcherPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QEventDispatcherGlibPrivate that has a ritual and
  that Python can call so far, 1 name in all:
  'runTimersOnceWithNormalPriority'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QEventDispatcherGlibPrivate that
  Python can read are attributes, 6 in all: 'mainContext', 'postEventSource',
  'socketNotifierSource', 'timerSource', 'idleTimerSource', 'wakeUpCalled';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEventDispatcherGlibPrivate::~QEventDispatcherGlibPrivate()': the
    destructor: Python never removes a C++ QEventDispatcherGlibPrivate.
  - Qt's 'writes the data member GMainContext *
    QEventDispatcherGlibPrivate::mainContext': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member GPostEventSource *
    QEventDispatcherGlibPrivate::postEventSource': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member GSocketNotifierSource *
    QEventDispatcherGlibPrivate::socketNotifierSource': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member GTimerSource *
    QEventDispatcherGlibPrivate::timerSource': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member GIdleTimerSource *
    QEventDispatcherGlibPrivate::idleTimerSource': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QEventDispatcherGlibPrivate is created at the first use, not by
    'QEventDispatcherGlibPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QEventDispatcherGlibPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventDispatcherGlibPrivate'

  #  A C++ QEventDispatcherGlibPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QEventDispatcherGlibPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEventDispatcherGlibPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  mainContext = Field()
  postEventSource = Field()
  socketNotifierSource = Field()
  timerSource = Field()
  idleTimerSource = Field()
  wakeUpCalled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mainContext.GET
  def _getMainContext(self) -> Optional[int]:
    """
    Reads Qt's data member 'GMainContext *
    QEventDispatcherGlibPrivate::mainContext'.
    """
    #  reads the data member GMainContext *
    #      QEventDispatcherGlibPrivate::mainContext
    return self.uglySide.call(
        'ritual_get_27QEventDispatcherGlibPrivate11mainContext',
    )

  @postEventSource.GET
  def _getPostEventSource(self) -> Optional[int]:
    """
    Reads Qt's data member 'GPostEventSource *
    QEventDispatcherGlibPrivate::postEventSource'.
    """
    #  reads the data member GPostEventSource *
    #      QEventDispatcherGlibPrivate::postEventSource
    return self.uglySide.call(
        'ritual_get_27QEventDispatcherGlibPrivate15postEventSource',
    )

  @socketNotifierSource.GET
  def _getSocketNotifierSource(self) -> Optional[int]:
    """
    Reads Qt's data member 'GSocketNotifierSource *
    QEventDispatcherGlibPrivate::socketNotifierSource'.
    """
    #  reads the data member GSocketNotifierSource *
    #      QEventDispatcherGlibPrivate::socketNotifierSource
    return self.uglySide.call(
        'ritual_get_27QEventDispatcherGlibPrivate20socketNotifierSource',
    )

  @timerSource.GET
  def _getTimerSource(self) -> Optional[int]:
    """
    Reads Qt's data member 'GTimerSource *
    QEventDispatcherGlibPrivate::timerSource'.
    """
    #  reads the data member GTimerSource *
    #      QEventDispatcherGlibPrivate::timerSource
    return self.uglySide.call(
        'ritual_get_27QEventDispatcherGlibPrivate11timerSource',
    )

  @idleTimerSource.GET
  def _getIdleTimerSource(self) -> Optional[int]:
    """
    Reads Qt's data member 'GIdleTimerSource *
    QEventDispatcherGlibPrivate::idleTimerSource'.
    """
    #  reads the data member GIdleTimerSource *
    #      QEventDispatcherGlibPrivate::idleTimerSource
    return self.uglySide.call(
        'ritual_get_27QEventDispatcherGlibPrivate15idleTimerSource',
    )

  @wakeUpCalled.GET
  def _getWakeUpCalled(self) -> bool:
    """
    Reads Qt's data member 'bool QEventDispatcherGlibPrivate::wakeUpCalled'.
    """
    #  reads the data member bool QEventDispatcherGlibPrivate::wakeUpCalled
    return self.uglySide.call(
        'ritual_get_27QEventDispatcherGlibPrivate12wakeUpCalled',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wakeUpCalled.SET
  def _setWakeUpCalled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEventDispatcherGlibPrivate::wakeUpCalled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wakeUpCalled', value, bool)
    #  writes the data member bool QEventDispatcherGlibPrivate::wakeUpCalled
    self.uglySide.call(
        'ritual_set_27QEventDispatcherGlibPrivate12wakeUpCalled', value,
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

  @overload()
  @overload(int)
  @overload(NoneType)
  def __init__(self, context: Optional[int] = None) -> None:
    """
    Notes what was given, for Qt's
    'QEventDispatcherGlibPrivate::QEventDispatcherGlibPrivate(GMainContext
    *context)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherglibprivate.html

    Parameters
    ----------

    context : Optional[int]
      The address of a 'GMainContext', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.
    """
    #  QEventDispatcherGlibPrivate::QEventDispatcherGlibPrivate(GMainContext
    #      *context)
    self._noteCreation(QEventDispatcherGlibPrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN27QEventDispatcherGlibPrivateC1EP13_GMainContext',
        context,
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

  def runTimersOnceWithNormalPriority(self) -> None:
    """
    Calls Qt's 'void
    QEventDispatcherGlibPrivate::runTimersOnceWithNormalPriority()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventdispatcherglibprivate.html
    """
    #  void QEventDispatcherGlibPrivate::runTimersOnceWithNormalPriority()
    self.uglySide.call(
        'ritual_ZN27QEventDispatcherGlibPrivate31runTimersOnceWithNormalPri'
        'orityEv',
    )
