"""
QTextBlockData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocument_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextBlockData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextBlockData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextBlockData: a plain Python object standing in
  front of one C++ QTextBlockData.

  C++ hands a QTextBlockData around as a copy, so every C++ QTextBlockData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextBlockData that has a ritual and that Python can
  call so far, 3 names in all: 'initialize', 'invalidate', 'free'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QTextBlockData that Python can read are attributes, 6 in all: 'format',
  'layout', 'userData', 'userState', 'revision', 'hidden'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextBlockData::~QTextBlockData()': the destructor: Python removes
    its C++ QTextBlockData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextBlockData is created at the first use, not by
    'QTextBlockData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextBlockData back gives a copy the ritual made for
    Python, in a new cute QTextBlockData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextBlockData'

  #  Qt's '~QTextBlockData()'. Naming it makes this a value class: Python
  #  owns every C++ QTextBlockData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QTextBlockDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextBlockData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  format = Field()
  layout = Field()
  userData = Field()
  userState = Field()
  revision = Field()
  hidden = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.GET
  def _getFormat(self) -> int:
    """
    Reads Qt's data member 'int QTextBlockData::format'.
    """
    #  reads the data member int QTextBlockData::format
    return self.uglySide.call('ritual_get_14QTextBlockData6format')

  @layout.GET
  def _getLayout(self) -> Optional[QTextLayout]:
    """
    Reads Qt's data member 'QTextLayout * QTextBlockData::layout'.
    """
    #  reads the data member QTextLayout * QTextBlockData::layout
    address = self.uglySide.call('ritual_get_14QTextBlockData6layout')
    from . import QTextLayout
    return QTextLayout._cuteAt(address)

  @userData.GET
  def _getUserData(self) -> Optional[QTextBlockUserData]:
    """
    Reads Qt's data member 'QTextBlockUserData * QTextBlockData::userData'.
    """
    #  reads the data member QTextBlockUserData * QTextBlockData::userData
    address = self.uglySide.call('ritual_get_14QTextBlockData8userData')
    from . import QTextBlockUserData
    return QTextBlockUserData._cuteAt(address)

  @userState.GET
  def _getUserState(self) -> int:
    """
    Reads Qt's data member 'int QTextBlockData::userState'.
    """
    #  reads the data member int QTextBlockData::userState
    return self.uglySide.call('ritual_get_14QTextBlockData9userState')

  @revision.GET
  def _getRevision(self) -> int:
    """
    Reads Qt's data member 'int QTextBlockData::revision'.
    """
    #  reads the data member int QTextBlockData::revision
    return self.uglySide.call('ritual_get_14QTextBlockData8revision')

  @hidden.GET
  def _getHidden(self) -> int:
    """
    Reads Qt's data member 'uint QTextBlockData::hidden'.
    """
    #  reads the data member uint QTextBlockData::hidden
    return self.uglySide.call('ritual_get_14QTextBlockData6hidden')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @format.SET
  def _setFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextBlockData::format'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('format', value, int)
    #  writes the data member int QTextBlockData::format
    self.uglySide.call('ritual_set_14QTextBlockData6format', value)

  @layout.SET
  def _setLayout(self, value: QTextLayout) -> None:
    """
    Writes Qt's data member 'QTextLayout * QTextBlockData::layout'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTextLayout
    if not isinstance(value, (QTextLayout, NoneType)):
      raise TypeException('layout', value, QTextLayout, NoneType)
    #  writes the data member QTextLayout * QTextBlockData::layout
    self.uglySide.call(
        'ritual_set_14QTextBlockData6layout', self._addressOf(value),
    )

  @userData.SET
  def _setUserData(self, value: QTextBlockUserData) -> None:
    """
    Writes Qt's data member 'QTextBlockUserData * QTextBlockData::userData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextBlockUserData
    if not isinstance(value, (QTextBlockUserData, NoneType)):
      raise TypeException('userData', value, QTextBlockUserData, NoneType)
    #  writes the data member QTextBlockUserData * QTextBlockData::userData
    self.uglySide.call(
        'ritual_set_14QTextBlockData8userData', self._addressOf(value),
    )

  @userState.SET
  def _setUserState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextBlockData::userState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userState', value, int)
    #  writes the data member int QTextBlockData::userState
    self.uglySide.call('ritual_set_14QTextBlockData9userState', value)

  @revision.SET
  def _setRevision(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextBlockData::revision'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('revision', value, int)
    #  writes the data member int QTextBlockData::revision
    self.uglySide.call('ritual_set_14QTextBlockData8revision', value)

  @hidden.SET
  def _setHidden(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextBlockData::hidden'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hidden', value, int)
    #  writes the data member uint QTextBlockData::hidden
    self.uglySide.call('ritual_set_14QTextBlockData6hidden', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextBlockData:
    """
    Gives a new QTextBlockData made by Qt's copy constructor: a C++
    QTextBlockData of its own, which Python owns, holding what this one
    holds.
    """
    return QTextBlockData(self)

  def __deepcopy__(self, memo: dict) -> QTextBlockData:
    """As '__copy__': C++ copies a QTextBlockData whole."""
    return QTextBlockData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextBlockData::QTextBlockData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockdata.html#QTextBlockData
    """
    #  QTextBlockData::QTextBlockData()
    self._noteCreation(QTextBlockData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QTextBlockDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextBlockData) -> None:
    """
    Notes what was given, for Qt's 'QTextBlockData::QTextBlockData(const
    QTextBlockData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockdata.html#QTextBlockData

    Parameters
    ----------

    other : QTextBlockData
      Passed on as a value: Qt reads the C++ QTextBlockData, which stays
      Python's own.
    """
    #  QTextBlockData::QTextBlockData(const QTextBlockData &other)
    self._noteCreation(QTextBlockData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QTextBlockDataC1ERKS_', self._valueOf(other),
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QTextBlockData::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockdata.html#initialize
    """
    #  void QTextBlockData::initialize()
    self.uglySide.call('ritual_ZN14QTextBlockData10initializeEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QTextBlockData::invalidate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockdata.html#invalidate
    """
    #  void QTextBlockData::invalidate() const
    self.uglySide.call('ritual_ZNK14QTextBlockData10invalidateEv')

  def free(self) -> None:
    """
    Calls Qt's 'void QTextBlockData::free()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockdata.html#free
    """
    #  void QTextBlockData::free()
    self.uglySide.call('ritual_ZN14QTextBlockData4freeEv')
