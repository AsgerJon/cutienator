"""
QIconDirInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QIconDirInfo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QIconDirInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIconDirInfo: a plain Python object standing in front
  of one C++ QIconDirInfo.

  C++ hands a QIconDirInfo around as a copy, so every C++ QIconDirInfo behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QIconDirInfo yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QIconDirInfo that Python can
  read are attributes, 8 in all: 'path', 'size', 'maxSize', 'minSize',
  'threshold', 'scale', 'type', 'context'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconDirInfo::~QIconDirInfo()': the destructor: Python removes its
    C++ QIconDirInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QIconDirInfo is created at the first use, not by
    'QIconDirInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIconDirInfo back gives a copy the ritual made for
    Python, in a new cute QIconDirInfo.
  """

  #  The enums Qt writes inside QIconDirInfo, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Context(CuteNum):
    """
    The enum 'QIconDirInfo::Context' of Qt, with the 3 names Qt gives in it.
    """

    UnknownContext = Kee[int](0)
    Applications = Kee[int](1)
    MimeTypes = Kee[int](2)

  class Type(CuteNum):
    """
    The enum 'QIconDirInfo::Type' of Qt, with the 4 names Qt gives in it.
    """

    Fixed = Kee[int](0)
    Scalable = Kee[int](1)
    Threshold = Kee[int](2)
    Fallback = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconDirInfo'

  #  What C++ makes a QIconDirInfo of, unasked, where a QIconDirInfo is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QIconDirInfo is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QIconDirInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QIconDirInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QIconDirInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIconDirInfo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  path = Field()
  size = Field()
  maxSize = Field()
  minSize = Field()
  threshold = Field()
  scale = Field()
  type = Field()
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString QIconDirInfo::path'.
    """
    #  reads the data member QString QIconDirInfo::path
    return self.uglySide.call('ritual_get_12QIconDirInfo4path')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'short QIconDirInfo::size'.
    """
    #  reads the data member short QIconDirInfo::size
    return self.uglySide.call('ritual_get_12QIconDirInfo4size')

  @maxSize.GET
  def _getMaxSize(self) -> int:
    """
    Reads Qt's data member 'short QIconDirInfo::maxSize'.
    """
    #  reads the data member short QIconDirInfo::maxSize
    return self.uglySide.call('ritual_get_12QIconDirInfo7maxSize')

  @minSize.GET
  def _getMinSize(self) -> int:
    """
    Reads Qt's data member 'short QIconDirInfo::minSize'.
    """
    #  reads the data member short QIconDirInfo::minSize
    return self.uglySide.call('ritual_get_12QIconDirInfo7minSize')

  @threshold.GET
  def _getThreshold(self) -> int:
    """
    Reads Qt's data member 'short QIconDirInfo::threshold'.
    """
    #  reads the data member short QIconDirInfo::threshold
    return self.uglySide.call('ritual_get_12QIconDirInfo9threshold')

  @scale.GET
  def _getScale(self) -> int:
    """
    Reads Qt's data member 'short QIconDirInfo::scale'.
    """
    #  reads the data member short QIconDirInfo::scale
    return self.uglySide.call('ritual_get_12QIconDirInfo5scale')

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QIconDirInfo::Type QIconDirInfo::type'.
    """
    #  reads the data member Type QIconDirInfo::type
    return QIconDirInfo.Type(self.uglySide.call(
        'ritual_get_12QIconDirInfo4type',
    ))

  @context.GET
  def _getContext(self) -> Context:
    """
    Reads Qt's data member 'QIconDirInfo::Context QIconDirInfo::context'.
    """
    #  reads the data member Context QIconDirInfo::context
    return QIconDirInfo.Context(self.uglySide.call(
        'ritual_get_12QIconDirInfo7context',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIconDirInfo::path'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('path', value, str)
    #  writes the data member QString QIconDirInfo::path
    self.uglySide.call('ritual_set_12QIconDirInfo4path', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'short QIconDirInfo::size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member short QIconDirInfo::size
    self.uglySide.call('ritual_set_12QIconDirInfo4size', value)

  @maxSize.SET
  def _setMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'short QIconDirInfo::maxSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxSize', value, int)
    #  writes the data member short QIconDirInfo::maxSize
    self.uglySide.call('ritual_set_12QIconDirInfo7maxSize', value)

  @minSize.SET
  def _setMinSize(self, value: int) -> None:
    """
    Writes Qt's data member 'short QIconDirInfo::minSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minSize', value, int)
    #  writes the data member short QIconDirInfo::minSize
    self.uglySide.call('ritual_set_12QIconDirInfo7minSize', value)

  @threshold.SET
  def _setThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'short QIconDirInfo::threshold'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('threshold', value, int)
    #  writes the data member short QIconDirInfo::threshold
    self.uglySide.call('ritual_set_12QIconDirInfo9threshold', value)

  @scale.SET
  def _setScale(self, value: int) -> None:
    """
    Writes Qt's data member 'short QIconDirInfo::scale'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scale', value, int)
    #  writes the data member short QIconDirInfo::scale
    self.uglySide.call('ritual_set_12QIconDirInfo5scale', value)

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QIconDirInfo::Type QIconDirInfo::type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIconDirInfo.Type):
      raise TypeException('type', value, QIconDirInfo.Type)
    #  writes the data member Type QIconDirInfo::type
    self.uglySide.call('ritual_set_12QIconDirInfo4type', value.value)

  @context.SET
  def _setContext(self, value: Context) -> None:
    """
    Writes Qt's data member 'QIconDirInfo::Context QIconDirInfo::context'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIconDirInfo.Context):
      raise TypeException('context', value, QIconDirInfo.Context)
    #  writes the data member Context QIconDirInfo::context
    self.uglySide.call('ritual_set_12QIconDirInfo7context', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIconDirInfo:
    """
    Gives a new QIconDirInfo made by Qt's copy constructor: a C++
    QIconDirInfo of its own, which Python owns, holding what this one holds.
    """
    return QIconDirInfo(self)

  def __deepcopy__(self, memo: dict) -> QIconDirInfo:
    """As '__copy__': C++ copies a QIconDirInfo whole."""
    return QIconDirInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(str)
  def __init__(self, _path: str = '') -> None:
    """
    Notes what was given, for Qt's 'QIconDirInfo::QIconDirInfo(const QString
    &_path)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qicondirinfo.html#QIconDirInfo

    Parameters
    ----------

    _path : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QIconDirInfo::QIconDirInfo(const QString &_path)
    self._noteCreation(QIconDirInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QIconDirInfoC1ERK7QString', _path,
    ))

  @overload(THIS)
  def __init__(self, other: QIconDirInfo) -> None:
    """
    Notes what was given, for Qt's 'QIconDirInfo::QIconDirInfo(const
    QIconDirInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qicondirinfo.html#QIconDirInfo

    Parameters
    ----------

    other : QIconDirInfo
      Passed on as a value: Qt reads the C++ QIconDirInfo, which stays
      Python's own.
    """
    #  QIconDirInfo::QIconDirInfo(const QIconDirInfo &other)
    self._noteCreation(QIconDirInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QIconDirInfoC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QIconDirInfo>': the list of QIconDirInfo, which
#  'QList[QIconDirInfo]' gives. It is made here, so that there is one as soon
#  as there can be a QIconDirInfo.
QList.createSpecialization(
    QIconDirInfo, 'value',
    make='ritual_list_make_QIconDirInfo',
    add='ritual_list_add_QIconDirInfo',
    size='ritual_list_size_QIconDirInfo',
    at='ritual_list_at_QIconDirInfo',
    drop='ritual_list_drop_QIconDirInfo',
)
