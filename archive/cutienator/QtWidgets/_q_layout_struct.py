"""
QLayoutStruct binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlayoutengine_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QLayoutStruct to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QLayoutStruct(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLayoutStruct: a plain Python object standing in
  front of one C++ QLayoutStruct.

  C++ hands a QLayoutStruct around as a copy, so every C++ QLayoutStruct
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLayoutStruct that has a ritual and that Python can
  call so far, 3 names in all: 'init', 'smartSizeHint', 'effectiveSpacer'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QLayoutStruct that Python can read are attributes, 10 in all:
  'stretch', 'sizeHint', 'maximumSize', 'minimumSize', 'spacing',
  'expansive', 'empty', 'done', 'pos', 'size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLayoutStruct::~QLayoutStruct()': the destructor: Python removes
    its C++ QLayoutStruct by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLayoutStruct is created at the first use, not by
    'QLayoutStruct(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLayoutStruct back gives a copy the ritual made for
    Python, in a new cute QLayoutStruct.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLayoutStruct'

  #  Qt's '~QLayoutStruct()'. Naming it makes this a value class: Python owns
  #  every C++ QLayoutStruct behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QLayoutStructD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLayoutStruct, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  stretch = Field()
  sizeHint = Field()
  maximumSize = Field()
  minimumSize = Field()
  spacing = Field()
  expansive = Field()
  empty = Field()
  done = Field()
  pos = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stretch.GET
  def _getStretch(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::stretch'.
    """
    #  reads the data member int QLayoutStruct::stretch
    return self.uglySide.call('ritual_get_13QLayoutStruct7stretch')

  @sizeHint.GET
  def _getSizeHint(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::sizeHint'.
    """
    #  reads the data member int QLayoutStruct::sizeHint
    return self.uglySide.call('ritual_get_13QLayoutStruct8sizeHint')

  @maximumSize.GET
  def _getMaximumSize(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::maximumSize'.
    """
    #  reads the data member int QLayoutStruct::maximumSize
    return self.uglySide.call('ritual_get_13QLayoutStruct11maximumSize')

  @minimumSize.GET
  def _getMinimumSize(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::minimumSize'.
    """
    #  reads the data member int QLayoutStruct::minimumSize
    return self.uglySide.call('ritual_get_13QLayoutStruct11minimumSize')

  @spacing.GET
  def _getSpacing(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::spacing'.
    """
    #  reads the data member int QLayoutStruct::spacing
    return self.uglySide.call('ritual_get_13QLayoutStruct7spacing')

  @expansive.GET
  def _getExpansive(self) -> bool:
    """
    Reads Qt's data member 'bool QLayoutStruct::expansive'.
    """
    #  reads the data member bool QLayoutStruct::expansive
    return self.uglySide.call('ritual_get_13QLayoutStruct9expansive')

  @empty.GET
  def _getEmpty(self) -> bool:
    """
    Reads Qt's data member 'bool QLayoutStruct::empty'.
    """
    #  reads the data member bool QLayoutStruct::empty
    return self.uglySide.call('ritual_get_13QLayoutStruct5empty')

  @done.GET
  def _getDone(self) -> bool:
    """
    Reads Qt's data member 'bool QLayoutStruct::done'.
    """
    #  reads the data member bool QLayoutStruct::done
    return self.uglySide.call('ritual_get_13QLayoutStruct4done')

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::pos'.
    """
    #  reads the data member int QLayoutStruct::pos
    return self.uglySide.call('ritual_get_13QLayoutStruct3pos')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'int QLayoutStruct::size'.
    """
    #  reads the data member int QLayoutStruct::size
    return self.uglySide.call('ritual_get_13QLayoutStruct4size')

  @overload(int)
  def effectiveSpacer(self, uniformSpacer: int) -> int:
    """
    Calls Qt's 'int QLayoutStruct::effectiveSpacer(int uniformSpacer) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutstruct.html#effectiveSpacer

    Parameters
    ----------

    uniformSpacer : int
      Passed on as it is.
    """
    #  int QLayoutStruct::effectiveSpacer(int uniformSpacer) const
    return self.uglySide.call(
        'ritual_ZNK13QLayoutStruct15effectiveSpacerEi', uniformSpacer,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stretch.SET
  def _setStretch(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::stretch'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stretch', value, int)
    #  writes the data member int QLayoutStruct::stretch
    self.uglySide.call('ritual_set_13QLayoutStruct7stretch', value)

  @sizeHint.SET
  def _setSizeHint(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::sizeHint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeHint', value, int)
    #  writes the data member int QLayoutStruct::sizeHint
    self.uglySide.call('ritual_set_13QLayoutStruct8sizeHint', value)

  @maximumSize.SET
  def _setMaximumSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::maximumSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumSize', value, int)
    #  writes the data member int QLayoutStruct::maximumSize
    self.uglySide.call('ritual_set_13QLayoutStruct11maximumSize', value)

  @minimumSize.SET
  def _setMinimumSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::minimumSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimumSize', value, int)
    #  writes the data member int QLayoutStruct::minimumSize
    self.uglySide.call('ritual_set_13QLayoutStruct11minimumSize', value)

  @spacing.SET
  def _setSpacing(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::spacing'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('spacing', value, int)
    #  writes the data member int QLayoutStruct::spacing
    self.uglySide.call('ritual_set_13QLayoutStruct7spacing', value)

  @expansive.SET
  def _setExpansive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLayoutStruct::expansive'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('expansive', value, bool)
    #  writes the data member bool QLayoutStruct::expansive
    self.uglySide.call('ritual_set_13QLayoutStruct9expansive', value)

  @empty.SET
  def _setEmpty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLayoutStruct::empty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('empty', value, bool)
    #  writes the data member bool QLayoutStruct::empty
    self.uglySide.call('ritual_set_13QLayoutStruct5empty', value)

  @done.SET
  def _setDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QLayoutStruct::done'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('done', value, bool)
    #  writes the data member bool QLayoutStruct::done
    self.uglySide.call('ritual_set_13QLayoutStruct4done', value)

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member int QLayoutStruct::pos
    self.uglySide.call('ritual_set_13QLayoutStruct3pos', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLayoutStruct::size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member int QLayoutStruct::size
    self.uglySide.call('ritual_set_13QLayoutStruct4size', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLayoutStruct:
    """
    Gives a new QLayoutStruct made by Qt's copy constructor: a C++
    QLayoutStruct of its own, which Python owns, holding what this one holds.
    """
    return QLayoutStruct(self)

  def __deepcopy__(self, memo: dict) -> QLayoutStruct:
    """As '__copy__': C++ copies a QLayoutStruct whole."""
    return QLayoutStruct(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLayoutStruct::QLayoutStruct()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutstruct.html#QLayoutStruct
    """
    #  QLayoutStruct::QLayoutStruct()
    self._noteCreation(QLayoutStruct, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QLayoutStructC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLayoutStruct) -> None:
    """
    Notes what was given, for Qt's 'QLayoutStruct::QLayoutStruct(const
    QLayoutStruct &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutstruct.html#QLayoutStruct

    Parameters
    ----------

    other : QLayoutStruct
      Passed on as a value: Qt reads the C++ QLayoutStruct, which stays
      Python's own.
    """
    #  QLayoutStruct::QLayoutStruct(const QLayoutStruct &other)
    self._noteCreation(QLayoutStruct, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QLayoutStructC1ERKS_', self._valueOf(other),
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

  @overload()
  @overload(int)
  @overload(int, int)
  def init(self, stretchFactor: int = 0, minSize: int = 0) -> None:
    """
    Calls Qt's 'void QLayoutStruct::init(int stretchFactor, int minSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutstruct.html#init

    Parameters
    ----------

    stretchFactor : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    minSize : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QLayoutStruct::init(int stretchFactor, int minSize)
    self.uglySide.call(
        'ritual_ZN13QLayoutStruct4initEii', stretchFactor, minSize,
    )

  def smartSizeHint(self) -> int:
    """
    Calls Qt's 'int QLayoutStruct::smartSizeHint()'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutstruct.html#smartSizeHint
    """
    #  int QLayoutStruct::smartSizeHint()
    return self.uglySide.call('ritual_ZN13QLayoutStruct13smartSizeHintEv')


#  Qt's 'QList<QLayoutStruct>': the list of QLayoutStruct, which
#  'QList[QLayoutStruct]' gives. It is made here, so that there is one as
#  soon as there can be a QLayoutStruct.
QList.createSpecialization(
    QLayoutStruct, 'value',
    make='ritual_list_make_QLayoutStruct',
    add='ritual_list_add_QLayoutStruct',
    size='ritual_list_size_QLayoutStruct',
    at='ritual_list_at_QLayoutStruct',
    drop='ritual_list_drop_QLayoutStruct',
)
