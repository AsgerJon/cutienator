"""
Qt3DAnimation::Animation::Channel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/fcurve_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DAnimation::Animation::Channel to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QJsonObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonObject = WAIT['QJsonObject']


class Channel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::Channel: a plain Python
  object standing in front of one C++ Qt3DAnimation::Animation::Channel.

  C++ hands a Qt3DAnimation::Animation::Channel around as a copy, so every
  C++ Qt3DAnimation::Animation::Channel behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::Channel that has a ritual
  and that Python can call so far, 2 names in all: 'read', 'setFromQChannel'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DAnimation::Animation::Channel that Python can read are attributes,
  3 in all: 'name', 'jointIndex', 'channelComponents'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::Channel::~Channel()': the destructor:
    Python removes its C++ Qt3DAnimation::Animation::Channel by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::Channel is created at the first use,
    not by 'Qt3DAnimation::Animation::Channel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::Channel back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::Channel.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::Channel'

  #  Qt's '~Qt3DAnimation::Animation::Channel()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::Animation::Channel
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation9Animation7ChannelD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::Channel, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  jointIndex = Field()
  channelComponents = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DAnimation::Animation::Channel::name'.
    """
    #  reads the data member QString Qt3DAnimation::Animation::Channel::name
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation7Channel4name',
    )

  @jointIndex.GET
  def _getJointIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    Qt3DAnimation::Animation::Channel::jointIndex'.
    """
    #  reads the data member qsizetype
    #      Qt3DAnimation::Animation::Channel::jointIndex
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation7Channel10jointIndex',
    )

  @channelComponents.GET
  def _getChannelComponents(
      self,
  ) -> QList[Qt3DAnimation.Animation.ChannelComponent]:
    """
    Reads Qt's data member
    'QVector<Qt3DAnimation::Animation::ChannelComponent>
    Qt3DAnimation::Animation::Channel::channelComponents' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::Channel. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector<ChannelComponent>
    #      Qt3DAnimation::Animation::Channel::channelComponents
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation7Channel17channelComponents',
    )
    return QList[Qt3DAnimation.Animation.ChannelComponent]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::Animation::Channel::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString Qt3DAnimation::Animation::Channel::name
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation7Channel4name', value,
    )

  @jointIndex.SET
  def _setJointIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    Qt3DAnimation::Animation::Channel::jointIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('jointIndex', value, int)
    #  writes the data member qsizetype
    #      Qt3DAnimation::Animation::Channel::jointIndex
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation7Channel10jointIndex', value,
    )

  @channelComponents.SET
  def _setChannelComponents(
      self,
      value: QList[Qt3DAnimation.Animation.ChannelComponent],
  ) -> None:
    """
    Writes Qt's data member
    'QVector<Qt3DAnimation::Animation::ChannelComponent>
    Qt3DAnimation::Animation::Channel::channelComponents'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.ChannelComponent](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.ChannelComponent]):
      raise TypeException(
          'channelComponents', value, QList[Qt3DAnimation.Animation.ChannelComponent])
    #  writes the data member QVector<ChannelComponent>
    #      Qt3DAnimation::Animation::Channel::channelComponents
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation7Channel17channelComponents',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DAnimation.QChannel'])
  def setFromQChannel(self, qch: Qt3DAnimation.QChannel) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::Channel::setFromQChannel(const
    QChannel &qch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channel.html

    Parameters
    ----------

    qch : Qt3DAnimation.QChannel
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QChannel, which
      stays Python's own.
    """
    #  void Qt3DAnimation::Animation::Channel::setFromQChannel(const QChannel
    #      &qch)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation7Channel15setFromQChannelERKNS_8'
        'QChannelE',
        self._valueOf(qch),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Channel:
    """
    Gives a new Qt3DAnimation::Animation::Channel made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::Channel of its own, which
    Python owns, holding what this one holds.
    """
    return Channel(self)

  def __deepcopy__(self, memo: dict) -> Channel:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::Channel whole."""
    return Channel(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::Channel::Channel()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channel.html#Channel
    """
    #  Qt3DAnimation::Animation::Channel::Channel()
    self._noteCreation(Channel, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation9Animation7ChannelC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Channel) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::Channel::Channel(const
    Qt3DAnimation::Animation::Channel &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channel.html#Channel

    Parameters
    ----------

    other : Channel
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::Channel, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::Channel::Channel(const
    #      Qt3DAnimation::Animation::Channel &other)
    self._noteCreation(Channel, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation7ChannelC1ERKS1_',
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

  @overload(QJsonObject)
  def read(self, json: QJsonObject) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::Channel::read(const
    QJsonObject &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-channel.html#read

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::Channel::read(const QJsonObject &json)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation7Channel4readERK11QJsonObject',
        self._valueOf(json),
    )


#  Qt's 'QList<Qt3DAnimation::Animation::Channel>': the list of
#  Qt3DAnimation::Animation::Channel, which 'QList[Channel]' gives. It is
#  made here, so that there is one as soon as there can be a
#  Qt3DAnimation::Animation::Channel.
QList.createSpecialization(
    Channel, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__Channel',
    add='ritual_list_add_Qt3DAnimation__Animation__Channel',
    size='ritual_list_size_Qt3DAnimation__Animation__Channel',
    at='ritual_list_at_Qt3DAnimation__Animation__Channel',
    drop='ritual_list_drop_Qt3DAnimation__Animation__Channel',
)
