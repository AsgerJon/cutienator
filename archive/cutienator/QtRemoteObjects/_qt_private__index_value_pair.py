"""
QtPrivate::IndexValuePair binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodeltypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtPrivate::IndexValuePair to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList


class IndexValuePair(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::IndexValuePair: a plain Python object
  standing in front of one C++ QtPrivate::IndexValuePair.

  C++ hands a QtPrivate::IndexValuePair around as a copy, so every C++
  QtPrivate::IndexValuePair behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtPrivate::IndexValuePair that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', '__ne__'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QtPrivate::IndexValuePair that Python can read are attributes, 6 in all:
  'index', 'data', 'flags', 'hasChildren', 'children', 'size'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::IndexValuePair::IndexValuePair(const IndexList index_,
    const QVariantList &data_, bool hasChildren_, const Qt::ItemFlags
    &flags_, const QSize &size_)': names 'Qt::ItemFlags', which has no cute
    class yet.
  - Qt's 'QtPrivate::IndexValuePair::~IndexValuePair()': the destructor:
    Python removes its C++ QtPrivate::IndexValuePair by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtPrivate::IndexValuePair is created at the first use, not by
    'QtPrivate::IndexValuePair(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::IndexValuePair back gives a copy the
    ritual made for Python, in a new cute QtPrivate::IndexValuePair.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::IndexValuePair'

  #  Qt's '~QtPrivate::IndexValuePair()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::IndexValuePair behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate14IndexValuePairD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::IndexValuePair, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  index = Field()
  data = Field()
  flags = Field()
  hasChildren = Field()
  children = Field()
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> QList[QtPrivate.ModelIndex]:
    """
    Reads Qt's data member 'QtPrivate::IndexList
    QtPrivate::IndexValuePair::index' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QtPrivate::IndexValuePair. It keeps this object alive while it is held.
    """
    #  reads the data member IndexList QtPrivate::IndexValuePair::index
    address = self.uglySide.call(
        'ritual_get_9QtPrivate14IndexValuePair5index',
    )
    return QList[QtPrivate.ModelIndex]._cuteInside(address, self)

  @data.GET
  def _getData(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList QtPrivate::IndexValuePair::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtPrivate::IndexValuePair. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariantList QtPrivate::IndexValuePair::data
    address = self.uglySide.call(
        'ritual_get_9QtPrivate14IndexValuePair4data',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @flags.GET
  def _getFlags(self) -> Qt.ItemFlags:
    """
    Reads Qt's data member 'Qt::ItemFlags QtPrivate::IndexValuePair::flags'.
    """
    #  reads the data member Qt::ItemFlags QtPrivate::IndexValuePair::flags
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_get_9QtPrivate14IndexValuePair5flags',
    ))

  @hasChildren.GET
  def _getHasChildren(self) -> bool:
    """
    Reads Qt's data member 'bool QtPrivate::IndexValuePair::hasChildren'.
    """
    #  reads the data member bool QtPrivate::IndexValuePair::hasChildren
    return self.uglySide.call(
        'ritual_get_9QtPrivate14IndexValuePair11hasChildren',
    )

  @children.GET
  def _getChildren(self) -> QList[IndexValuePair]:
    """
    Reads Qt's data member 'QList<QtPrivate::IndexValuePair>
    QtPrivate::IndexValuePair::children' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QtPrivate::IndexValuePair. It keeps this object alive while it is held.
    """
    #  reads the data member QList<IndexValuePair>
    #      QtPrivate::IndexValuePair::children
    address = self.uglySide.call(
        'ritual_get_9QtPrivate14IndexValuePair8children',
    )
    return QList[IndexValuePair]._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QtPrivate::IndexValuePair::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtPrivate::IndexValuePair. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QtPrivate::IndexValuePair::size
    address = self.uglySide.call(
        'ritual_get_9QtPrivate14IndexValuePair4size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: QList[QtPrivate.ModelIndex]) -> None:
    """
    Writes Qt's data member 'QtPrivate::IndexList
    QtPrivate::IndexValuePair::index'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QtPrivate.ModelIndex](value)
    if not isinstance(value, QList[QtPrivate.ModelIndex]):
      raise TypeException('index', value, QList[QtPrivate.ModelIndex])
    #  writes the data member IndexList QtPrivate::IndexValuePair::index
    self.uglySide.call(
        'ritual_set_9QtPrivate14IndexValuePair5index', self._valueOf(value),
    )

  @data.SET
  def _setData(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList QtPrivate::IndexValuePair::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('data', value, QList[QVariant])
    #  writes the data member QVariantList QtPrivate::IndexValuePair::data
    self.uglySide.call(
        'ritual_set_9QtPrivate14IndexValuePair4data', self._valueOf(value),
    )

  @flags.SET
  def _setFlags(self, value: Qt.ItemFlags) -> None:
    """
    Writes Qt's data member 'Qt::ItemFlags QtPrivate::IndexValuePair::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ItemFlags):
      raise TypeException('flags', value, Qt.ItemFlags)
    #  writes the data member Qt::ItemFlags QtPrivate::IndexValuePair::flags
    self.uglySide.call(
        'ritual_set_9QtPrivate14IndexValuePair5flags', value.value,
    )

  @hasChildren.SET
  def _setHasChildren(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtPrivate::IndexValuePair::hasChildren'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasChildren', value, bool)
    #  writes the data member bool QtPrivate::IndexValuePair::hasChildren
    self.uglySide.call(
        'ritual_set_9QtPrivate14IndexValuePair11hasChildren', value,
    )

  @children.SET
  def _setChildren(self, value: QList[IndexValuePair]) -> None:
    """
    Writes Qt's data member 'QList<QtPrivate::IndexValuePair>
    QtPrivate::IndexValuePair::children'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[IndexValuePair](value)
    if not isinstance(value, QList[IndexValuePair]):
      raise TypeException('children', value, QList[IndexValuePair])
    #  writes the data member QList<IndexValuePair>
    #      QtPrivate::IndexValuePair::children
    self.uglySide.call(
        'ritual_set_9QtPrivate14IndexValuePair8children',
        self._valueOf(value),
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QtPrivate::IndexValuePair::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QtPrivate::IndexValuePair::size
    self.uglySide.call(
        'ritual_set_9QtPrivate14IndexValuePair4size', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> IndexValuePair:
    """
    Gives a new QtPrivate::IndexValuePair made by Qt's copy constructor: a
    C++ QtPrivate::IndexValuePair of its own, which Python owns, holding what
    this one holds.
    """
    return IndexValuePair(self)

  def __deepcopy__(self, memo: dict) -> IndexValuePair:
    """As '__copy__': C++ copies a QtPrivate::IndexValuePair whole."""
    return IndexValuePair(self)

  @overload(THIS)
  def __eq__(self, other: IndexValuePair) -> bool:
    """
    Calls Qt's 'bool QtPrivate::IndexValuePair::operator==(const
    IndexValuePair &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-indexvaluepair.html#operator==

    Parameters
    ----------

    other : IndexValuePair
      Passed on as a value: Qt reads the C++ QtPrivate::IndexValuePair, which
      stays Python's own.
    """
    #  bool QtPrivate::IndexValuePair::operator==(const IndexValuePair
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate14IndexValuePaireqERKS0_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: IndexValuePair) -> bool:
    """
    Calls Qt's 'bool QtPrivate::IndexValuePair::operator!=(const
    IndexValuePair &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-indexvaluepair.html#operator!=

    Parameters
    ----------

    other : IndexValuePair
      Passed on as a value: Qt reads the C++ QtPrivate::IndexValuePair, which
      stays Python's own.
    """
    #  bool QtPrivate::IndexValuePair::operator!=(const IndexValuePair
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK9QtPrivate14IndexValuePairneERKS0_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: IndexValuePair) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::IndexValuePair::IndexValuePair(const
    QtPrivate::IndexValuePair &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-indexvaluepair.html#IndexValuePair

    Parameters
    ----------

    other : IndexValuePair
      Passed on as a value: Qt reads the C++ QtPrivate::IndexValuePair, which
      stays Python's own.
    """
    #  QtPrivate::IndexValuePair::IndexValuePair(const
    #      QtPrivate::IndexValuePair &other)
    self._noteCreation(IndexValuePair, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9QtPrivate14IndexValuePairC1ERKS0_',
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


#  Qt's 'QList<QtPrivate::IndexValuePair>': the list of
#  QtPrivate::IndexValuePair, which 'QList[IndexValuePair]' gives. It is made
#  here, so that there is one as soon as there can be a
#  QtPrivate::IndexValuePair.
QList.createSpecialization(
    IndexValuePair, 'value',
    make='ritual_list_make_QtPrivate__IndexValuePair',
    add='ritual_list_add_QtPrivate__IndexValuePair',
    size='ritual_list_size_QtPrivate__IndexValuePair',
    at='ritual_list_at_QtPrivate__IndexValuePair',
    drop='ritual_list_drop_QtPrivate__IndexValuePair',
)
