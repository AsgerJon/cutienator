"""
QCoapMessagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapmessage_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCoapMessagePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QCoapMessage, QCoapOption

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QCoapMessagePrivate(QSharedData):
  """
  The cute side of Qt's QCoapMessagePrivate: a plain Python object standing
  in front of one C++ QCoapMessagePrivate.

  It is built on the cute 'QSharedData', as Qt's QCoapMessagePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QCoapMessagePrivate around as a copy, so every C++
  QCoapMessagePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCoapMessagePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'clone'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCoapMessagePrivate
  that Python can read are attributes, 6 in all: 'version', 'type',
  'messageId', 'token', 'options', 'payload'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCoapMessagePrivate::~QCoapMessagePrivate()': the destructor:
    Python removes its C++ QCoapMessagePrivate by it, and has no other use
    for it.
  - Qt's 'QList<QCoapOption>::const_iterator
    QCoapMessagePrivate::findOption(QCoapOption::OptionName name) const':
    gives an iterator of C++, 'QList<QCoapOption>::const_iterator', which has
    no cute class: '__iter__' goes through the elements where the class has
    'at' and 'size'.

  What to expect
  --------------

  - The C++ QCoapMessagePrivate is created at the first use, not by
    'QCoapMessagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCoapMessagePrivate back gives a copy the ritual made
    for Python, in a new cute QCoapMessagePrivate.
  - Each name of Qt's QCoapMessagePrivate that has no cute function yet,
    'findOption', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapMessagePrivate'

  #  What C++ makes a QCoapMessagePrivate of, unasked, where a
  #  QCoapMessagePrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QCoapMessagePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QCoapMessage.Type',)

  #  A C++ QCoapMessagePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapMessagePrivate'

  #  The functions Qt calls itself that QCoapMessagePrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'clone': (
          ('_ZNK19QCoapMessagePrivate5cloneEv',
           ('address', 'address', 'QtCoap:QCoapMessagePrivate'),
           ()),
      ),
  }

  #  Qt's '~QCoapMessagePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCoapMessagePrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QCoapMessagePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapMessagePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  version = Field()
  type = Field()
  messageId = Field()
  token = Field()
  options = Field()
  payload = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'quint8 QCoapMessagePrivate::version'.
    """
    #  reads the data member quint8 QCoapMessagePrivate::version
    return self.uglySide.call('ritual_get_19QCoapMessagePrivate7version')

  @type.GET
  def _getType(self) -> QCoapMessage.Type:
    """
    Reads Qt's data member 'QCoapMessage::Type QCoapMessagePrivate::type'.
    """
    #  reads the data member QCoapMessage::Type QCoapMessagePrivate::type
    return QCoapMessage.Type(self.uglySide.call(
        'ritual_get_19QCoapMessagePrivate4type',
    ))

  @messageId.GET
  def _getMessageId(self) -> int:
    """
    Reads Qt's data member 'quint16 QCoapMessagePrivate::messageId'.
    """
    #  reads the data member quint16 QCoapMessagePrivate::messageId
    return self.uglySide.call('ritual_get_19QCoapMessagePrivate9messageId')

  @token.GET
  def _getToken(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QCoapMessagePrivate::token' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCoapMessagePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QCoapMessagePrivate::token
    address = self.uglySide.call('ritual_get_19QCoapMessagePrivate5token')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @options.GET
  def _getOptions(self) -> QList[QCoapOption]:
    """
    Reads Qt's data member 'QList<QCoapOption> QCoapMessagePrivate::options'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCoapMessagePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QCoapOption> QCoapMessagePrivate::options
    address = self.uglySide.call('ritual_get_19QCoapMessagePrivate7options')
    return QList[QCoapOption]._cuteInside(address, self)

  @payload.GET
  def _getPayload(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QCoapMessagePrivate::payload' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCoapMessagePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QCoapMessagePrivate::payload
    address = self.uglySide.call('ritual_get_19QCoapMessagePrivate7payload')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def clone(self) -> Optional[QCoapMessagePrivate]:
    """
    Calls Qt's 'QCoapMessagePrivate *QCoapMessagePrivate::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcoapmessageprivate.html#clone

    Returns
    -------

    Optional[QCoapMessagePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapMessagePrivate *QCoapMessagePrivate::clone() const
    ritual = 'ritual_ZNK19QCoapMessagePrivate5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QCoapMessagePrivate5cloneEv'
    address = self.uglySide.call(ritual)
    return QCoapMessagePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCoapMessagePrivate::version'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member quint8 QCoapMessagePrivate::version
    self.uglySide.call('ritual_set_19QCoapMessagePrivate7version', value)

  @type.SET
  def _setType(self, value: QCoapMessage.Type) -> None:
    """
    Writes Qt's data member 'QCoapMessage::Type QCoapMessagePrivate::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCoapMessage.Type):
      raise TypeException('type', value, QCoapMessage.Type)
    #  writes the data member QCoapMessage::Type QCoapMessagePrivate::type
    self.uglySide.call('ritual_set_19QCoapMessagePrivate4type', value.value)

  @messageId.SET
  def _setMessageId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QCoapMessagePrivate::messageId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageId', value, int)
    #  writes the data member quint16 QCoapMessagePrivate::messageId
    self.uglySide.call('ritual_set_19QCoapMessagePrivate9messageId', value)

  @token.SET
  def _setToken(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QCoapMessagePrivate::token'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('token', value, QByteArray)
    #  writes the data member QByteArray QCoapMessagePrivate::token
    self.uglySide.call(
        'ritual_set_19QCoapMessagePrivate5token', self._valueOf(value),
    )

  @options.SET
  def _setOptions(self, value: QList[QCoapOption]) -> None:
    """
    Writes Qt's data member 'QList<QCoapOption>
    QCoapMessagePrivate::options'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCoapOption](value)
    if not isinstance(value, QList[QCoapOption]):
      raise TypeException('options', value, QList[QCoapOption])
    #  writes the data member QList<QCoapOption> QCoapMessagePrivate::options
    self.uglySide.call(
        'ritual_set_19QCoapMessagePrivate7options', self._valueOf(value),
    )

  @payload.SET
  def _setPayload(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QCoapMessagePrivate::payload'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('payload', value, QByteArray)
    #  writes the data member QByteArray QCoapMessagePrivate::payload
    self.uglySide.call(
        'ritual_set_19QCoapMessagePrivate7payload', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCoapMessagePrivate:
    """
    Gives a new QCoapMessagePrivate made by Qt's copy constructor: a C++
    QCoapMessagePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QCoapMessagePrivate(self)

  def __deepcopy__(self, memo: dict) -> QCoapMessagePrivate:
    """As '__copy__': C++ copies a QCoapMessagePrivate whole."""
    return QCoapMessagePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QCoapMessage.Type)
  def __init__(
      self,
      type: QCoapMessage.Type = QCoapMessage.Type.NonConfirmable,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessage::Type type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapmessageprivate.html#QCoapMessagePrivate

    Parameters
    ----------

    type : QCoapMessage.Type
      Passed on as its number. May be left out, as in Qt: it is then
      QCoapMessage.Type.NonConfirmable.
    """
    #  QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessage::Type type)
    self._noteCreation(QCoapMessagePrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN19QCoapMessagePrivateC1EN12QCoapMessage4TypeE',
        type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QCoapMessagePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCoapMessagePrivate::QCoapMessagePrivate(const QCoapMessagePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapmessageprivate.html#QCoapMessagePrivate

    Parameters
    ----------

    other : QCoapMessagePrivate
      Passed on as a value: Qt reads the C++ QCoapMessagePrivate, which stays
      Python's own.
    """
    #  QCoapMessagePrivate::QCoapMessagePrivate(const QCoapMessagePrivate
    #      &other)
    self._noteCreation(QCoapMessagePrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN19QCoapMessagePrivateC1ERKS_',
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

  @staticmethod
  def findOption(*__, **_) -> Never:
    """
    Qt's 'QList<QCoapOption>::const_iterator
    QCoapMessagePrivate::findOption(QCoapOption::OptionName name) const':
    gives an iterator of C++, 'QList<QCoapOption>::const_iterator', which has
    no cute class: '__iter__' goes through the elements where the class has
    'at' and 'size'.
    """
    raise NotImplementedError(
        "'QCoapMessagePrivate.findOption' has no cute function yet. Qt's "
        "'QList<QCoapOption>::const_iterator "
        "QCoapMessagePrivate::findOption(QCoapOption::OptionName name) "
        "const': gives an iterator of C++, "
        "'QList<QCoapOption>::const_iterator', which has no cute class: "
        "'__iter__' goes through the elements where the class has 'at' and "
        "'size'.")
