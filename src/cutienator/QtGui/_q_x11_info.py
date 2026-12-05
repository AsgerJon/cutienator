"""
QX11Info binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtx11extras_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QX11Info to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QX11Info(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QX11Info: a plain Python object standing in front of
  one C++ QX11Info.

  C++ hands a QX11Info around as a copy, so every C++ QX11Info behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QX11Info that has a ritual and that Python can call
  so far, 18 names in all: 'isPlatformX11', 'appDpiX', 'appDpiY',
  'appRootWindow', 'appScreen', 'appTime', 'appUserTime', 'setAppTime',
  'setAppUserTime', 'getTimestamp', 'nextStartupId', 'setNextStartupId',
  'display', 'connection', 'isCompositingManagerRunning', 'generatePeekerId',
  'removePeekerId', 'peekEventQueue'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QX11Info::~QX11Info()': the destructor: Python removes its C++
    QX11Info by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QX11Info is created at the first use, not by 'QX11Info(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QX11Info back gives a copy the ritual made for
    Python, in a new cute QX11Info.
  """

  #  The enums Qt writes inside QX11Info, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class PeekOption(CuteFlags):
    """
    The flags enum 'QX11Info::PeekOption' of Qt, with the 2 names Qt gives in
    it. Qt names the type of its combinations 'QX11Info::PeekOptions'.
    """

    PeekDefault = 0x0
    PeekFromCachedIndex = 0x1

  PeekOptions = PeekOption

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isPlatformX11() -> bool:
    """
    Calls Qt's 'bool QX11Info::isPlatformX11()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#isPlatformX11
    """
    #  bool QX11Info::isPlatformX11()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info13isPlatformX11Ev')

  @staticmethod
  @overload()
  @overload(int)
  def appDpiX(screen: int = -1) -> int:
    """
    Calls Qt's 'int QX11Info::appDpiX(int screen)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#appDpiX

    Parameters
    ----------

    screen : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QX11Info::appDpiX(int screen)
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info7appDpiXEi', screen)

  @staticmethod
  @overload()
  @overload(int)
  def appDpiY(screen: int = -1) -> int:
    """
    Calls Qt's 'int QX11Info::appDpiY(int screen)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#appDpiY

    Parameters
    ----------

    screen : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QX11Info::appDpiY(int screen)
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info7appDpiYEi', screen)

  @staticmethod
  @overload()
  @overload(int)
  def appRootWindow(screen: int = -1) -> int:
    """
    Calls Qt's 'quint32 QX11Info::appRootWindow(int screen)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#appRootWindow

    Parameters
    ----------

    screen : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  quint32 QX11Info::appRootWindow(int screen)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11Info13appRootWindowEi', screen,
    )

  @staticmethod
  def appScreen() -> int:
    """
    Calls Qt's 'int QX11Info::appScreen()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#appScreen
    """
    #  int QX11Info::appScreen()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info9appScreenEv')

  @staticmethod
  def appTime() -> int:
    """
    Calls Qt's 'quint32 QX11Info::appTime()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#appTime
    """
    #  quint32 QX11Info::appTime()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info7appTimeEv')

  @staticmethod
  def appUserTime() -> int:
    """
    Calls Qt's 'quint32 QX11Info::appUserTime()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#appUserTime
    """
    #  quint32 QX11Info::appUserTime()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info11appUserTimeEv')

  @staticmethod
  @overload(int)
  def setAppTime(time: int) -> None:
    """
    Calls Qt's 'void QX11Info::setAppTime(quint32 time)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#setAppTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QX11Info::setAppTime(quint32 time)
    Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info10setAppTimeEj', time)

  @staticmethod
  @overload(int)
  def setAppUserTime(time: int) -> None:
    """
    Calls Qt's 'void QX11Info::setAppUserTime(quint32 time)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#setAppUserTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QX11Info::setAppUserTime(quint32 time)
    Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info14setAppUserTimeEj', time)

  @staticmethod
  def getTimestamp() -> int:
    """
    Calls Qt's 'quint32 QX11Info::getTimestamp()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#getTimestamp
    """
    #  quint32 QX11Info::getTimestamp()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info12getTimestampEv')

  @staticmethod
  def nextStartupId() -> QByteArray:
    """
    Calls Qt's 'QByteArray QX11Info::nextStartupId()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#nextStartupId

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QX11Info::nextStartupId()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11Info13nextStartupIdEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  def setNextStartupId(id: QByteArray) -> None:
    """
    Calls Qt's 'void QX11Info::setNextStartupId(const QByteArray &id)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#setNextStartupId

    Parameters
    ----------

    id : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QX11Info::setNextStartupId(const QByteArray &id)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11Info16setNextStartupIdERK10QByteArray',
        CuteMixin._valueOf(id),
    )

  @staticmethod
  def display() -> Optional[int]:
    """
    Calls Qt's 'Display *QX11Info::display()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#display

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Display *', as a number; None when Qt gave
      back no address.
    """
    #  Display *QX11Info::display()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info7displayEv')

  @staticmethod
  def connection() -> Optional[int]:
    """
    Calls Qt's 'xcb_connection_t *QX11Info::connection()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#connection

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'xcb_connection_t *', as a number; None
      when Qt gave back no address.
    """
    #  xcb_connection_t *QX11Info::connection()
    return Rituals.callFrom('QtGui', 'ritual_ZN8QX11Info10connectionEv')

  @staticmethod
  @overload()
  @overload(int)
  def isCompositingManagerRunning(screen: int = -1) -> bool:
    """
    Calls Qt's 'bool QX11Info::isCompositingManagerRunning(int screen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qx11info.html#isCompositingManagerRunning

    Parameters
    ----------

    screen : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QX11Info::isCompositingManagerRunning(int screen)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11Info27isCompositingManagerRunningEi', screen,
    )

  @staticmethod
  def generatePeekerId() -> int:
    """
    Calls Qt's 'qint32 QX11Info::generatePeekerId()'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#generatePeekerId
    """
    #  qint32 QX11Info::generatePeekerId()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11Info16generatePeekerIdEv',
    )

  @staticmethod
  @overload(int)
  def removePeekerId(peekerId: int) -> bool:
    """
    Calls Qt's 'bool QX11Info::removePeekerId(qint32 peekerId)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#removePeekerId

    Parameters
    ----------

    peekerId : int
      Passed on as it is.
    """
    #  bool QX11Info::removePeekerId(qint32 peekerId)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11Info14removePeekerIdEi', peekerId,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  @overload(int, object)
  @overload(NoneType, object)
  @overload(int, object, PeekOptions)
  @overload(NoneType, object, PeekOptions)
  @overload(int, object, PeekOptions, int)
  @overload(NoneType, object, PeekOptions, int)
  def peekEventQueue(
      peeker: Optional[int],
      peekerData: object = None,
      option: PeekOptions = PeekOptions.PeekDefault,
      peekerId: int = -1,
  ) -> bool:
    """
    Calls Qt's 'bool QX11Info::peekEventQueue(PeekerCallback peeker, void
    *peekerData, PeekOptions option, qint32 peekerId)'.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#peekEventQueue

    Parameters
    ----------

    peeker : Optional[int]
      The address of a 'bool (*)(xcb_generic_event_t *, void *)', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    peekerData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    option : PeekOptions
      Passed on as its number. May be left out, as in Qt: it is then
      PeekOptions.PeekDefault.

    peekerId : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QX11Info::peekEventQueue(PeekerCallback peeker, void *peekerData,
    #      PeekOptions option, qint32 peekerId)
    peekerData = CuteMixin._memoryOf(peekerData, None, True)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN8QX11Info14peekEventQueueEPFbP19xcb_generic_event_tPvES2_'
        '6QFlagsINS_10PeekOptionEEi',
        peeker, peekerData[0], option.value, peekerId,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QX11Info'

  #  Qt's '~QX11Info()'. Naming it makes this a value class: Python owns
  #  every C++ QX11Info behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QX11InfoD1Ev'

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

  def __copy__(self) -> QX11Info:
    """
    Gives a new QX11Info made by Qt's copy constructor: a C++ QX11Info of its
    own, which Python owns, holding what this one holds.
    """
    return QX11Info(self)

  def __deepcopy__(self, memo: dict) -> QX11Info:
    """As '__copy__': C++ copies a QX11Info whole."""
    return QX11Info(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QX11Info::QX11Info()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#QX11Info
    """
    #  QX11Info::QX11Info()
    self._noteCreation(QX11Info, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11InfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QX11Info) -> None:
    """
    Notes what was given, for Qt's 'QX11Info::QX11Info(const QX11Info
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qx11info.html#QX11Info

    Parameters
    ----------

    other : QX11Info
      Passed on as a value: Qt reads the C++ QX11Info, which stays Python's
      own.
    """
    #  QX11Info::QX11Info(const QX11Info &other)
    self._noteCreation(QX11Info, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QX11InfoC1ERKS_', self._valueOf(other),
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
