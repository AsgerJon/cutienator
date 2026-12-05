"""
QPixmapStyleDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPixmapStyleDescriptor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash


class QPixmapStyleDescriptor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPixmapStyleDescriptor: a plain Python object
  standing in front of one C++ QPixmapStyleDescriptor.

  C++ hands a QPixmapStyleDescriptor around as a copy, so every C++
  QPixmapStyleDescriptor behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPixmapStyleDescriptor yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QPixmapStyleDescriptor
  that Python can read are attributes, 4 in all: 'fileName', 'size',
  'margins', 'tileRules'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPixmapStyleDescriptor::~QPixmapStyleDescriptor()': the destructor:
    Python removes its C++ QPixmapStyleDescriptor by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPixmapStyleDescriptor is created at the first use, not by
    'QPixmapStyleDescriptor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPixmapStyleDescriptor back gives a copy the ritual
    made for Python, in a new cute QPixmapStyleDescriptor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPixmapStyleDescriptor'

  #  Qt's '~QPixmapStyleDescriptor()'. Naming it makes this a value class:
  #  Python owns every C++ QPixmapStyleDescriptor behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QPixmapStyleDescriptorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPixmapStyleDescriptor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fileName = Field()
  size = Field()
  margins = Field()
  tileRules = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString QPixmapStyleDescriptor::fileName'.
    """
    #  reads the data member QString QPixmapStyleDescriptor::fileName
    return self.uglySide.call('ritual_get_22QPixmapStyleDescriptor8fileName')

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QPixmapStyleDescriptor::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPixmapStyleDescriptor. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QPixmapStyleDescriptor::size
    address = self.uglySide.call('ritual_get_22QPixmapStyleDescriptor4size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @margins.GET
  def _getMargins(self) -> QMargins:
    """
    Reads Qt's data member 'QMargins QPixmapStyleDescriptor::margins' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPixmapStyleDescriptor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMargins QPixmapStyleDescriptor::margins
    address = self.uglySide.call(
        'ritual_get_22QPixmapStyleDescriptor7margins',
    )
    from ..QtCore import QMargins
    return QMargins._cuteInside(address, self)

  @tileRules.GET
  def _getTileRules(self) -> QTileRules:
    """
    Reads Qt's data member 'QTileRules QPixmapStyleDescriptor::tileRules' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPixmapStyleDescriptor. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTileRules QPixmapStyleDescriptor::tileRules
    address = self.uglySide.call(
        'ritual_get_22QPixmapStyleDescriptor9tileRules',
    )
    from . import QTileRules
    return QTileRules._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.SET
  def _setFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPixmapStyleDescriptor::fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fileName', value, str)
    #  writes the data member QString QPixmapStyleDescriptor::fileName
    self.uglySide.call('ritual_set_22QPixmapStyleDescriptor8fileName', value)

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QPixmapStyleDescriptor::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QPixmapStyleDescriptor::size
    self.uglySide.call(
        'ritual_set_22QPixmapStyleDescriptor4size', self._valueOf(value),
    )

  @margins.SET
  def _setMargins(self, value: QMargins) -> None:
    """
    Writes Qt's data member 'QMargins QPixmapStyleDescriptor::margins'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMargins
    if not isinstance(value, QMargins):
      raise TypeException('margins', value, QMargins)
    #  writes the data member QMargins QPixmapStyleDescriptor::margins
    self.uglySide.call(
        'ritual_set_22QPixmapStyleDescriptor7margins',
        self._valueOf(value, 'QMargins'),
    )

  @tileRules.SET
  def _setTileRules(self, value: QTileRules) -> None:
    """
    Writes Qt's data member 'QTileRules QPixmapStyleDescriptor::tileRules'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTileRules
    if not isinstance(value, QTileRules):
      raise TypeException('tileRules', value, QTileRules)
    #  writes the data member QTileRules QPixmapStyleDescriptor::tileRules
    self.uglySide.call(
        'ritual_set_22QPixmapStyleDescriptor9tileRules',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPixmapStyleDescriptor:
    """
    Gives a new QPixmapStyleDescriptor made by Qt's copy constructor: a C++
    QPixmapStyleDescriptor of its own, which Python owns, holding what this
    one holds.
    """
    return QPixmapStyleDescriptor(self)

  def __deepcopy__(self, memo: dict) -> QPixmapStyleDescriptor:
    """As '__copy__': C++ copies a QPixmapStyleDescriptor whole."""
    return QPixmapStyleDescriptor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapStyleDescriptor::QPixmapStyleDescriptor()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstyledescriptor.html#QPixmapStyleDescriptor
    """
    #  QPixmapStyleDescriptor::QPixmapStyleDescriptor()
    self._noteCreation(QPixmapStyleDescriptor, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QPixmapStyleDescriptorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPixmapStyleDescriptor) -> None:
    """
    Notes what was given, for Qt's
    'QPixmapStyleDescriptor::QPixmapStyleDescriptor(const
    QPixmapStyleDescriptor &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixmapstyledescriptor.html#QPixmapStyleDescriptor

    Parameters
    ----------

    other : QPixmapStyleDescriptor
      Passed on as a value: Qt reads the C++ QPixmapStyleDescriptor, which
      stays Python's own.
    """
    #  QPixmapStyleDescriptor::QPixmapStyleDescriptor(const
    #      QPixmapStyleDescriptor &other)
    self._noteCreation(QPixmapStyleDescriptor, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QPixmapStyleDescriptorC1ERKS_',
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


#  Qt's 'QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>',
#  which 'QHash[QPixmapStyle.ControlDescriptor, QPixmapStyleDescriptor]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
from . import QPixmapStyle
QHash.createSpecialization(
    QPixmapStyle.ControlDescriptor, QPixmapStyleDescriptor, 'value',
    keyCrossing='enum',
    make='ritual_map_make_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    put='ritual_map_put_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    size='ritual_map_size_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    key='ritual_map_key_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    value='ritual_map_value_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    has='ritual_map_has_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    get='ritual_map_get_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
    drop='ritual_map_drop_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor',
)
