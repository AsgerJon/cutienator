"""
CoapFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapconnection_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means CoapFrame to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class CoapFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CoapFrame: a plain Python object standing in front of
  one C++ CoapFrame.

  C++ hands a CoapFrame around as a copy, so every C++ CoapFrame behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CoapFrame yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's CoapFrame that Python can read are
  attributes, 3 in all: 'currentPdu', 'host', 'port'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CoapFrame::~CoapFrame()': the destructor: Python removes its C++
    CoapFrame by it, and has no other use for it.

  What to expect
  --------------

  - The C++ CoapFrame is created at the first use, not by 'CoapFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CoapFrame back gives a copy the ritual made for
    Python, in a new cute CoapFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CoapFrame'

  #  Qt's '~CoapFrame()'. Naming it makes this a value class: Python owns
  #  every C++ CoapFrame behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9CoapFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's CoapFrame, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  currentPdu = Field()
  host = Field()
  port = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPdu.GET
  def _getCurrentPdu(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray CoapFrame::currentPdu' in place: what
    it gives stands for the member itself, and a change made through it
    changes this CoapFrame. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray CoapFrame::currentPdu
    address = self.uglySide.call('ritual_get_9CoapFrame10currentPdu')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @host.GET
  def _getHost(self) -> str:
    """
    Reads Qt's data member 'QString CoapFrame::host'.
    """
    #  reads the data member QString CoapFrame::host
    return self.uglySide.call('ritual_get_9CoapFrame4host')

  @port.GET
  def _getPort(self) -> int:
    """
    Reads Qt's data member 'quint16 CoapFrame::port'.
    """
    #  reads the data member quint16 CoapFrame::port
    return self.uglySide.call('ritual_get_9CoapFrame4port')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPdu.SET
  def _setCurrentPdu(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray CoapFrame::currentPdu'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('currentPdu', value, QByteArray)
    #  writes the data member QByteArray CoapFrame::currentPdu
    self.uglySide.call(
        'ritual_set_9CoapFrame10currentPdu', self._valueOf(value),
    )

  @host.SET
  def _setHost(self, value: str) -> None:
    """
    Writes Qt's data member 'QString CoapFrame::host'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('host', value, str)
    #  writes the data member QString CoapFrame::host
    self.uglySide.call('ritual_set_9CoapFrame4host', value)

  @port.SET
  def _setPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 CoapFrame::port'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('port', value, int)
    #  writes the data member quint16 CoapFrame::port
    self.uglySide.call('ritual_set_9CoapFrame4port', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CoapFrame:
    """
    Gives a new CoapFrame made by Qt's copy constructor: a C++ CoapFrame of
    its own, which Python owns, holding what this one holds.
    """
    return CoapFrame(self)

  def __deepcopy__(self, memo: dict) -> CoapFrame:
    """As '__copy__': C++ copies a CoapFrame whole."""
    return CoapFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, str, int)
  def __init__(
      self,
      pdu: QByteArray,
      hostName: str,
      portNumber: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'CoapFrame::CoapFrame(const QByteArray
    &pdu, const QString &hostName, quint16 portNumber)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/coapframe.html#CoapFrame

    Parameters
    ----------

    pdu : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    hostName : str
      Passed on as it is: a QString is made of it for the call.

    portNumber : int
      Passed on as it is.
    """
    #  CoapFrame::CoapFrame(const QByteArray &pdu, const QString &hostName,
    #      quint16 portNumber)
    self._noteCreation(CoapFrame, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN9CoapFrameC1ERK10QByteArrayRK7QStringt',
        self._valueOf(pdu), hostName, portNumber,
    ))

  @overload(THIS)
  def __init__(self, other: CoapFrame) -> None:
    """
    Notes what was given, for Qt's 'CoapFrame::CoapFrame(const CoapFrame
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/coapframe.html#CoapFrame

    Parameters
    ----------

    other : CoapFrame
      Passed on as a value: Qt reads the C++ CoapFrame, which stays Python's
      own.
    """
    #  CoapFrame::CoapFrame(const CoapFrame &other)
    self._noteCreation(CoapFrame, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN9CoapFrameC1ERKS_', self._valueOf(other),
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
