"""
QCanMessageDescriptionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcanmessagedescription_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanMessageDescriptionPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QCanMessageDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanMessageDescription = WAIT['QCanMessageDescription']


class QCanMessageDescriptionPrivate(QSharedData):
  """
  The cute side of Qt's QCanMessageDescriptionPrivate: a plain Python object
  standing in front of one C++ QCanMessageDescriptionPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QCanMessageDescriptionPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QCanMessageDescriptionPrivate around as a copy, so every C++
  QCanMessageDescriptionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QCanMessageDescriptionPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'isShared', 'get'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanMessageDescriptionPrivate that Python can read are attributes, 5 in
  all: 'name', 'transmitter', 'comment', 'size', 'messageSignals'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanMessageDescriptionPrivate::~QCanMessageDescriptionPrivate()':
    the destructor: Python removes its C++ QCanMessageDescriptionPrivate by
    it, and has no other use for it.
  - Qt's 'reads the data member QtCanBus::UniqueId
    QCanMessageDescriptionPrivate::id': gives the enum 'QtCanBus::UniqueId',
    whose class cannot be named here.

  What to expect
  --------------

  - The C++ QCanMessageDescriptionPrivate is created at the first use, not by
    'QCanMessageDescriptionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanMessageDescriptionPrivate back gives a copy the
    ritual made for Python, in a new cute QCanMessageDescriptionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanMessageDescription)
  def get(
      desc: QCanMessageDescription,
  ) -> Optional[QCanMessageDescriptionPrivate]:
    """
    Calls Qt's 'QCanMessageDescriptionPrivate
    *QCanMessageDescriptionPrivate::get(const QCanMessageDescription &desc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanmessagedescriptionprivate.html#get

    Parameters
    ----------

    desc : QCanMessageDescription
      Passed on as a value: Qt reads the C++ QCanMessageDescription, which
      stays Python's own.

    Returns
    -------

    Optional[QCanMessageDescriptionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanMessageDescriptionPrivate
    #      *QCanMessageDescriptionPrivate::get(const QCanMessageDescription
    #      &desc)
    address = Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN29QCanMessageDescriptionPrivate3getERK22QCanMessageDescri'
        'ption',
        CuteMixin._valueOf(desc),
    )
    return QCanMessageDescriptionPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanMessageDescriptionPrivate'

  #  Qt's '~QCanMessageDescriptionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QCanMessageDescriptionPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QCanMessageDescriptionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanMessageDescriptionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  transmitter = Field()
  comment = Field()
  size = Field()
  messageSignals = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QCanMessageDescriptionPrivate::name'.
    """
    #  reads the data member QString QCanMessageDescriptionPrivate::name
    return self.uglySide.call(
        'ritual_get_29QCanMessageDescriptionPrivate4name',
    )

  @transmitter.GET
  def _getTransmitter(self) -> str:
    """
    Reads Qt's data member 'QString
    QCanMessageDescriptionPrivate::transmitter'.
    """
    #  reads the data member QString
    #      QCanMessageDescriptionPrivate::transmitter
    return self.uglySide.call(
        'ritual_get_29QCanMessageDescriptionPrivate11transmitter',
    )

  @comment.GET
  def _getComment(self) -> str:
    """
    Reads Qt's data member 'QString QCanMessageDescriptionPrivate::comment'.
    """
    #  reads the data member QString QCanMessageDescriptionPrivate::comment
    return self.uglySide.call(
        'ritual_get_29QCanMessageDescriptionPrivate7comment',
    )

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanMessageDescriptionPrivate::size'.
    """
    #  reads the data member quint8 QCanMessageDescriptionPrivate::size
    return self.uglySide.call(
        'ritual_get_29QCanMessageDescriptionPrivate4size',
    )

  @messageSignals.GET
  def _getMessageSignals(self) -> QHash[str, QCanSignalDescription]:
    """
    Reads Qt's data member 'QHash<QString, QCanSignalDescription>
    QCanMessageDescriptionPrivate::messageSignals' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCanMessageDescriptionPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QString, QCanSignalDescription>
    #      QCanMessageDescriptionPrivate::messageSignals
    address = self.uglySide.call(
        'ritual_get_29QCanMessageDescriptionPrivate14messageSignals',
    )
    from . import QCanSignalDescription
    return QHash[str, QCanSignalDescription]._cuteInside(address, self)

  def isShared(self) -> bool:
    """
    Calls Qt's 'bool QCanMessageDescriptionPrivate::isShared() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanmessagedescriptionprivate.html#isShared
    """
    #  bool QCanMessageDescriptionPrivate::isShared() const
    return self.uglySide.call(
        'ritual_ZNK29QCanMessageDescriptionPrivate8isSharedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanMessageDescriptionPrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QCanMessageDescriptionPrivate::name
    self.uglySide.call(
        'ritual_set_29QCanMessageDescriptionPrivate4name', value,
    )

  @transmitter.SET
  def _setTransmitter(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QCanMessageDescriptionPrivate::transmitter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('transmitter', value, str)
    #  writes the data member QString
    #      QCanMessageDescriptionPrivate::transmitter
    self.uglySide.call(
        'ritual_set_29QCanMessageDescriptionPrivate11transmitter', value,
    )

  @comment.SET
  def _setComment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanMessageDescriptionPrivate::comment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('comment', value, str)
    #  writes the data member QString QCanMessageDescriptionPrivate::comment
    self.uglySide.call(
        'ritual_set_29QCanMessageDescriptionPrivate7comment', value,
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanMessageDescriptionPrivate::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member quint8 QCanMessageDescriptionPrivate::size
    self.uglySide.call(
        'ritual_set_29QCanMessageDescriptionPrivate4size', value,
    )

  @messageSignals.SET
  def _setMessageSignals(
      self,
      value: QHash[str, QCanSignalDescription],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QString, QCanSignalDescription>
    QCanMessageDescriptionPrivate::messageSignals'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCanSignalDescription
    if isinstance(value, (list, tuple)):
      value = QHash[str, QCanSignalDescription](value)
    if not isinstance(value, QHash[str, QCanSignalDescription]):
      raise TypeException(
          'messageSignals', value, QHash[str, QCanSignalDescription])
    #  writes the data member QHash<QString, QCanSignalDescription>
    #      QCanMessageDescriptionPrivate::messageSignals
    self.uglySide.call(
        'ritual_set_29QCanMessageDescriptionPrivate14messageSignals',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanMessageDescriptionPrivate:
    """
    Gives a new QCanMessageDescriptionPrivate made by Qt's copy constructor:
    a C++ QCanMessageDescriptionPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QCanMessageDescriptionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanMessageDescriptionPrivate:
    """As '__copy__': C++ copies a QCanMessageDescriptionPrivate whole."""
    return QCanMessageDescriptionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanMessageDescriptionPrivate::QCanMessageDescriptionPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanmessagedescriptionprivate.html
    """
    #  QCanMessageDescriptionPrivate::QCanMessageDescriptionPrivate()
    self._noteCreation(
        QCanMessageDescriptionPrivate, lambda: Rituals.callFrom(
            'QtSerialBus', 'ritual_ZN29QCanMessageDescriptionPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QCanMessageDescriptionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanMessageDescriptionPrivate::QCanMessageDescriptionPrivate(const
    QCanMessageDescriptionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanmessagedescriptionprivate.html

    Parameters
    ----------

    other : QCanMessageDescriptionPrivate
      Passed on as a value: Qt reads the C++ QCanMessageDescriptionPrivate,
      which stays Python's own.
    """
    #  QCanMessageDescriptionPrivate::QCanMessageDescriptionPrivate(const
    #      QCanMessageDescriptionPrivate &other)
    self._noteCreation(
        QCanMessageDescriptionPrivate, lambda: Rituals.callFrom(
            'QtSerialBus', 'ritual_ZN29QCanMessageDescriptionPrivateC1ERKS_',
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
