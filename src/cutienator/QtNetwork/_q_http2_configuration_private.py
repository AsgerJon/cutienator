"""
QHttp2ConfigurationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttp2configuration_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttp2ConfigurationPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QHttp2Configuration
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttp2Configuration = WAIT['QHttp2Configuration']


class QHttp2ConfigurationPrivate(QSharedData):
  """
  The cute side of Qt's QHttp2ConfigurationPrivate: a plain Python object
  standing in front of one C++ QHttp2ConfigurationPrivate.

  It is built on the cute 'QSharedData', as Qt's QHttp2ConfigurationPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QHttp2ConfigurationPrivate around as a copy, so every C++
  QHttp2ConfigurationPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QHttp2ConfigurationPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'get'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QHttp2ConfigurationPrivate that Python can read are attributes, 7 in all:
  'sessionWindowSize', 'streamWindowSize', 'maxFrameSize',
  'maxConcurrentStreams', 'maxHeaderListSize', 'pushEnabled',
  'huffmanCompressionEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHttp2ConfigurationPrivate
    *QHttp2ConfigurationPrivate::get(const QHttp2Configuration &config)':
    takes in Python what 'QHttp2ConfigurationPrivate
    *QHttp2ConfigurationPrivate::get(QHttp2Configuration &config)' takes.
  - Qt's 'QHttp2ConfigurationPrivate::~QHttp2ConfigurationPrivate()': the
    destructor: Python removes its C++ QHttp2ConfigurationPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QHttp2ConfigurationPrivate is created at the first use, not by
    'QHttp2ConfigurationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttp2ConfigurationPrivate back gives a copy the
    ritual made for Python, in a new cute QHttp2ConfigurationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QHttp2Configuration)
  def get(
      config: QHttp2Configuration,
  ) -> Optional[QHttp2ConfigurationPrivate]:
    """
    Calls Qt's 'QHttp2ConfigurationPrivate
    *QHttp2ConfigurationPrivate::get(QHttp2Configuration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp2configurationprivate.html#get

    Parameters
    ----------

    config : QHttp2Configuration
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QHttp2ConfigurationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttp2ConfigurationPrivate
    #      *QHttp2ConfigurationPrivate::get(QHttp2Configuration &config)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN26QHttp2ConfigurationPrivate3getER19QHttp2Configuration',
        CuteMixin._addressOf(config),
    )
    return QHttp2ConfigurationPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttp2ConfigurationPrivate'

  #  Qt's '~QHttp2ConfigurationPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QHttp2ConfigurationPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QHttp2ConfigurationPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttp2ConfigurationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sessionWindowSize = Field()
  streamWindowSize = Field()
  maxFrameSize = Field()
  maxConcurrentStreams = Field()
  maxHeaderListSize = Field()
  pushEnabled = Field()
  huffmanCompressionEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sessionWindowSize.GET
  def _getSessionWindowSize(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::sessionWindowSize'.
    """
    #  reads the data member unsigned int
    #      QHttp2ConfigurationPrivate::sessionWindowSize
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate17sessionWindowSize',
    )

  @streamWindowSize.GET
  def _getStreamWindowSize(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::streamWindowSize'.
    """
    #  reads the data member unsigned int
    #      QHttp2ConfigurationPrivate::streamWindowSize
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate16streamWindowSize',
    )

  @maxFrameSize.GET
  def _getMaxFrameSize(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::maxFrameSize'.
    """
    #  reads the data member unsigned int
    #      QHttp2ConfigurationPrivate::maxFrameSize
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate12maxFrameSize',
    )

  @maxConcurrentStreams.GET
  def _getMaxConcurrentStreams(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::maxConcurrentStreams'.
    """
    #  reads the data member unsigned int
    #      QHttp2ConfigurationPrivate::maxConcurrentStreams
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate20maxConcurrentStreams',
    )

  @maxHeaderListSize.GET
  def _getMaxHeaderListSize(self) -> int:
    """
    Reads Qt's data member 'quint32
    QHttp2ConfigurationPrivate::maxHeaderListSize'.
    """
    #  reads the data member quint32
    #      QHttp2ConfigurationPrivate::maxHeaderListSize
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate17maxHeaderListSize',
    )

  @pushEnabled.GET
  def _getPushEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QHttp2ConfigurationPrivate::pushEnabled'.
    """
    #  reads the data member bool QHttp2ConfigurationPrivate::pushEnabled
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate11pushEnabled',
    )

  @huffmanCompressionEnabled.GET
  def _getHuffmanCompressionEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttp2ConfigurationPrivate::huffmanCompressionEnabled'.
    """
    #  reads the data member bool
    #      QHttp2ConfigurationPrivate::huffmanCompressionEnabled
    return self.uglySide.call(
        'ritual_get_26QHttp2ConfigurationPrivate25huffmanCompressionEnabled',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sessionWindowSize.SET
  def _setSessionWindowSize(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::sessionWindowSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sessionWindowSize', value, int)
    #  writes the data member unsigned int
    #      QHttp2ConfigurationPrivate::sessionWindowSize
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate17sessionWindowSize', value,
    )

  @streamWindowSize.SET
  def _setStreamWindowSize(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::streamWindowSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('streamWindowSize', value, int)
    #  writes the data member unsigned int
    #      QHttp2ConfigurationPrivate::streamWindowSize
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate16streamWindowSize', value,
    )

  @maxFrameSize.SET
  def _setMaxFrameSize(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::maxFrameSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxFrameSize', value, int)
    #  writes the data member unsigned int
    #      QHttp2ConfigurationPrivate::maxFrameSize
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate12maxFrameSize', value,
    )

  @maxConcurrentStreams.SET
  def _setMaxConcurrentStreams(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QHttp2ConfigurationPrivate::maxConcurrentStreams'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxConcurrentStreams', value, int)
    #  writes the data member unsigned int
    #      QHttp2ConfigurationPrivate::maxConcurrentStreams
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate20maxConcurrentStreams',
        value,
    )

  @maxHeaderListSize.SET
  def _setMaxHeaderListSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QHttp2ConfigurationPrivate::maxHeaderListSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxHeaderListSize', value, int)
    #  writes the data member quint32
    #      QHttp2ConfigurationPrivate::maxHeaderListSize
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate17maxHeaderListSize', value,
    )

  @pushEnabled.SET
  def _setPushEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttp2ConfigurationPrivate::pushEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pushEnabled', value, bool)
    #  writes the data member bool QHttp2ConfigurationPrivate::pushEnabled
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate11pushEnabled', value,
    )

  @huffmanCompressionEnabled.SET
  def _setHuffmanCompressionEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttp2ConfigurationPrivate::huffmanCompressionEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('huffmanCompressionEnabled', value, bool)
    #  writes the data member bool
    #      QHttp2ConfigurationPrivate::huffmanCompressionEnabled
    self.uglySide.call(
        'ritual_set_26QHttp2ConfigurationPrivate25huffmanCompressionEnabled',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttp2ConfigurationPrivate:
    """
    Gives a new QHttp2ConfigurationPrivate made by Qt's copy constructor: a
    C++ QHttp2ConfigurationPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QHttp2ConfigurationPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHttp2ConfigurationPrivate:
    """As '__copy__': C++ copies a QHttp2ConfigurationPrivate whole."""
    return QHttp2ConfigurationPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttp2ConfigurationPrivate::QHttp2ConfigurationPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp2configurationprivate.html
    """
    #  QHttp2ConfigurationPrivate::QHttp2ConfigurationPrivate()
    self._noteCreation(QHttp2ConfigurationPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN26QHttp2ConfigurationPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttp2ConfigurationPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHttp2ConfigurationPrivate::QHttp2ConfigurationPrivate(const
    QHttp2ConfigurationPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttp2configurationprivate.html

    Parameters
    ----------

    other : QHttp2ConfigurationPrivate
      Passed on as a value: Qt reads the C++ QHttp2ConfigurationPrivate,
      which stays Python's own.
    """
    #  QHttp2ConfigurationPrivate::QHttp2ConfigurationPrivate(const
    #      QHttp2ConfigurationPrivate &other)
    self._noteCreation(QHttp2ConfigurationPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN26QHttp2ConfigurationPrivateC1ERKS_',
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
