"""
QFileOpenEvent binding of the Qt C++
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
from ..QtCore import QEvent, QIODeviceBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QFile, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFile = WAIT['QFile']
  QUrl = WAIT['QUrl']


class QFileOpenEvent(QEvent):
  """
  The cute side of Qt's QFileOpenEvent: a plain Python object standing in
  front of one C++ QFileOpenEvent.

  It is built on the cute 'QEvent', as Qt's QFileOpenEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QFileOpenEvent around as a copy, so every C++ QFileOpenEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFileOpenEvent that has a ritual and that Python can
  call so far, 4 names in all: 'clone', 'file', 'url', 'openFile'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QFileOpenEvent that Python can read are attributes, 2 in all: 'm_file',
  'm_url'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFileOpenEvent &QFileOpenEvent::operator=(const QFileOpenEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QFileOpenEvent::~QFileOpenEvent()': the destructor: Python removes
    its C++ QFileOpenEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QFileOpenEvent is created at the first use, not by
    'QFileOpenEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFileOpenEvent back gives a copy the ritual made for
    Python, in a new cute QFileOpenEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileOpenEvent'

  #  A C++ QFileOpenEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFileOpenEvent'

  #  Qt's '~QFileOpenEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QFileOpenEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QFileOpenEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileOpenEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_file = Field()
  m_url = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_file.GET
  def _getM_file(self) -> str:
    """
    Reads Qt's data member 'QString QFileOpenEvent::m_file'.
    """
    #  reads the data member QString QFileOpenEvent::m_file
    return self.uglySide.call('ritual_get_14QFileOpenEvent6m_file')

  @m_url.GET
  def _getM_url(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QFileOpenEvent::m_url' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFileOpenEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QFileOpenEvent::m_url
    address = self.uglySide.call('ritual_get_14QFileOpenEvent5m_url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  def clone(self) -> Optional[QFileOpenEvent]:
    """
    Calls Qt's 'QFileOpenEvent *QFileOpenEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#clone

    Returns
    -------

    Optional[QFileOpenEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFileOpenEvent *QFileOpenEvent::clone() const
    ritual = 'ritual_ZNK14QFileOpenEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QFileOpenEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QFileOpenEvent._cuteAt(address)

  def file(self) -> str:
    """
    Calls Qt's 'QString QFileOpenEvent::file() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#file

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileOpenEvent::file() const
    return self.uglySide.call('ritual_ZNK14QFileOpenEvent4fileEv')

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QFileOpenEvent::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QFileOpenEvent::url() const
    address = self.uglySide.call('ritual_ZNK14QFileOpenEvent3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(QFile, QIODeviceBase.OpenMode)
  def openFile(self, file: QFile, flags: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool QFileOpenEvent::openFile(QFile &file,
    QIODevice::OpenMode flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#openFile

    Parameters
    ----------

    file : QFile
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    flags : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  bool QFileOpenEvent::openFile(QFile &file, QIODevice::OpenMode flags)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QFileOpenEvent8openFileER5QFile6QFlagsIN13QIODeviceBas'
        'e12OpenModeFlagEE',
        self._addressOf(file), flags.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_file.SET
  def _setM_file(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileOpenEvent::m_file'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_file', value, str)
    #  writes the data member QString QFileOpenEvent::m_file
    self.uglySide.call('ritual_set_14QFileOpenEvent6m_file', value)

  @m_url.SET
  def _setM_url(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QFileOpenEvent::m_url'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_url', value, QUrl)
    #  writes the data member QUrl QFileOpenEvent::m_url
    self.uglySide.call(
        'ritual_set_14QFileOpenEvent5m_url', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFileOpenEvent:
    """
    Gives a new QFileOpenEvent made by Qt's copy constructor: a C++
    QFileOpenEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QFileOpenEvent(self)

  def __deepcopy__(self, memo: dict) -> QFileOpenEvent:
    """As '__copy__': C++ copies a QFileOpenEvent whole."""
    return QFileOpenEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QFileOpenEvent) -> None:
    """
    Notes what was given, for Qt's 'QFileOpenEvent::QFileOpenEvent(const
    QFileOpenEvent &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#QFileOpenEvent

    Parameters
    ----------

    a0 : QFileOpenEvent
      Passed on as a value: Qt reads the C++ QFileOpenEvent, which stays
      Python's own.
    """
    #  QFileOpenEvent::QFileOpenEvent(const QFileOpenEvent &a0)
    self._noteCreation(QFileOpenEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QFileOpenEventC1ERKS_', self._valueOf(a0),
    ))

  @overload(str)
  def __init__(self, file: str) -> None:
    """
    Notes what was given, for Qt's 'QFileOpenEvent::QFileOpenEvent(const
    QString &file)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#QFileOpenEvent

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QFileOpenEvent::QFileOpenEvent(const QString &file)
    self._noteCreation(QFileOpenEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QFileOpenEventC1ERK7QString', file,
    ))

  @overload(QUrl)
  def __init__(self, url: QUrl) -> None:
    """
    Notes what was given, for Qt's 'QFileOpenEvent::QFileOpenEvent(const QUrl
    &url)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfileopenevent.html#QFileOpenEvent

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QFileOpenEvent::QFileOpenEvent(const QUrl &url)
    self._noteCreation(QFileOpenEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QFileOpenEventC1ERK4QUrl', self._valueOf(url),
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
