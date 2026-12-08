"""
QAbstract3DSeriesChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qabstract3dseries_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstract3DSeriesChangeBitField to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAbstract3DSeriesChangeBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstract3DSeriesChangeBitField: a plain Python
  object standing in front of one C++ QAbstract3DSeriesChangeBitField.

  C++ hands a QAbstract3DSeriesChangeBitField around as a copy, so every C++
  QAbstract3DSeriesChangeBitField behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QAbstract3DSeriesChangeBitField yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAbstract3DSeriesChangeBitField that Python can read are attributes, 16 in
  all: 'meshChanged', 'meshSmoothChanged', 'meshRotationChanged',
  'userDefinedMeshChanged', 'colorStyleChanged', 'baseColorChanged',
  'baseGradientChanged', 'singleHighlightColorChanged',
  'singleHighlightGradientChanged', 'multiHighlightColorChanged',
  'multiHighlightGradientChanged', 'lightingModeChanged', 'nameChanged',
  'itemLabelChanged', 'itemLabelVisibilityChanged', 'visibilityChanged'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QAbstract3DSeriesChangeBitField::~QAbstract3DSeriesChangeBitField()':
    the destructor: Python removes its C++ QAbstract3DSeriesChangeBitField by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAbstract3DSeriesChangeBitField is created at the first use, not
    by 'QAbstract3DSeriesChangeBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstract3DSeriesChangeBitField back gives a copy the
    ritual made for Python, in a new cute QAbstract3DSeriesChangeBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstract3DSeriesChangeBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  Qt's '~QAbstract3DSeriesChangeBitField()'. Naming it makes this a value
  #  class: Python owns every C++ QAbstract3DSeriesChangeBitField behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QAbstract3DSeriesChangeBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstract3DSeriesChangeBitField, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  meshChanged = Field()
  meshSmoothChanged = Field()
  meshRotationChanged = Field()
  userDefinedMeshChanged = Field()
  colorStyleChanged = Field()
  baseColorChanged = Field()
  baseGradientChanged = Field()
  singleHighlightColorChanged = Field()
  singleHighlightGradientChanged = Field()
  multiHighlightColorChanged = Field()
  multiHighlightGradientChanged = Field()
  lightingModeChanged = Field()
  nameChanged = Field()
  itemLabelChanged = Field()
  itemLabelVisibilityChanged = Field()
  visibilityChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @meshChanged.GET
  def _getMeshChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::meshChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::meshChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField11meshChanged',
    )

  @meshSmoothChanged.GET
  def _getMeshSmoothChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::meshSmoothChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::meshSmoothChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField17meshSmoothChanged',
    )

  @meshRotationChanged.GET
  def _getMeshRotationChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::meshRotationChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::meshRotationChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField19meshRotationChanged',
    )

  @userDefinedMeshChanged.GET
  def _getUserDefinedMeshChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::userDefinedMeshChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::userDefinedMeshChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField22userDefinedMeshChang'
        'ed',
    )

  @colorStyleChanged.GET
  def _getColorStyleChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::colorStyleChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::colorStyleChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField17colorStyleChanged',
    )

  @baseColorChanged.GET
  def _getBaseColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::baseColorChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::baseColorChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField16baseColorChanged',
    )

  @baseGradientChanged.GET
  def _getBaseGradientChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::baseGradientChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::baseGradientChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField19baseGradientChanged',
    )

  @singleHighlightColorChanged.GET
  def _getSingleHighlightColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::singleHighlightColorChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::singleHighlightColorChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField27singleHighlightColor'
        'Changed',
    )

  @singleHighlightGradientChanged.GET
  def _getSingleHighlightGradientChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::singleHighlightGradientChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::singleHighlightGradientChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField30singleHighlightGradi'
        'entChanged',
    )

  @multiHighlightColorChanged.GET
  def _getMultiHighlightColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::multiHighlightColorChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::multiHighlightColorChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField26multiHighlightColorC'
        'hanged',
    )

  @multiHighlightGradientChanged.GET
  def _getMultiHighlightGradientChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::multiHighlightGradientChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::multiHighlightGradientChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField29multiHighlightGradie'
        'ntChanged',
    )

  @lightingModeChanged.GET
  def _getLightingModeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::lightingModeChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::lightingModeChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField19lightingModeChanged',
    )

  @nameChanged.GET
  def _getNameChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::nameChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::nameChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField11nameChanged',
    )

  @itemLabelChanged.GET
  def _getItemLabelChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::itemLabelChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::itemLabelChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField16itemLabelChanged',
    )

  @itemLabelVisibilityChanged.GET
  def _getItemLabelVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::itemLabelVisibilityChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::itemLabelVisibilityChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField26itemLabelVisibilityC'
        'hanged',
    )

  @visibilityChanged.GET
  def _getVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::visibilityChanged'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesChangeBitField::visibilityChanged
    return self.uglySide.call(
        'ritual_get_31QAbstract3DSeriesChangeBitField17visibilityChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @meshChanged.SET
  def _setMeshChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::meshChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('meshChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::meshChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField11meshChanged', value,
    )

  @meshSmoothChanged.SET
  def _setMeshSmoothChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::meshSmoothChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('meshSmoothChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::meshSmoothChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField17meshSmoothChanged',
        value,
    )

  @meshRotationChanged.SET
  def _setMeshRotationChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::meshRotationChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('meshRotationChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::meshRotationChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField19meshRotationChanged',
        value,
    )

  @userDefinedMeshChanged.SET
  def _setUserDefinedMeshChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::userDefinedMeshChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('userDefinedMeshChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::userDefinedMeshChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField22userDefinedMeshChang'
        'ed',
        value,
    )

  @colorStyleChanged.SET
  def _setColorStyleChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::colorStyleChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorStyleChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::colorStyleChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField17colorStyleChanged',
        value,
    )

  @baseColorChanged.SET
  def _setBaseColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::baseColorChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseColorChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::baseColorChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField16baseColorChanged',
        value,
    )

  @baseGradientChanged.SET
  def _setBaseGradientChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::baseGradientChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseGradientChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::baseGradientChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField19baseGradientChanged',
        value,
    )

  @singleHighlightColorChanged.SET
  def _setSingleHighlightColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::singleHighlightColorChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightColorChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::singleHighlightColorChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField27singleHighlightColor'
        'Changed',
        value,
    )

  @singleHighlightGradientChanged.SET
  def _setSingleHighlightGradientChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::singleHighlightGradientChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightGradientChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::singleHighlightGradientChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField30singleHighlightGradi'
        'entChanged',
        value,
    )

  @multiHighlightColorChanged.SET
  def _setMultiHighlightColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::multiHighlightColorChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightColorChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::multiHighlightColorChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField26multiHighlightColorC'
        'hanged',
        value,
    )

  @multiHighlightGradientChanged.SET
  def _setMultiHighlightGradientChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::multiHighlightGradientChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightGradientChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::multiHighlightGradientChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField29multiHighlightGradie'
        'ntChanged',
        value,
    )

  @lightingModeChanged.SET
  def _setLightingModeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::lightingModeChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lightingModeChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::lightingModeChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField19lightingModeChanged',
        value,
    )

  @nameChanged.SET
  def _setNameChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::nameChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('nameChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::nameChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField11nameChanged', value,
    )

  @itemLabelChanged.SET
  def _setItemLabelChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::itemLabelChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemLabelChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::itemLabelChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField16itemLabelChanged',
        value,
    )

  @itemLabelVisibilityChanged.SET
  def _setItemLabelVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::itemLabelVisibilityChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemLabelVisibilityChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::itemLabelVisibilityChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField26itemLabelVisibilityC'
        'hanged',
        value,
    )

  @visibilityChanged.SET
  def _setVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesChangeBitField::visibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visibilityChanged', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesChangeBitField::visibilityChanged
    self.uglySide.call(
        'ritual_set_31QAbstract3DSeriesChangeBitField17visibilityChanged',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstract3DSeriesChangeBitField:
    """
    Gives a new QAbstract3DSeriesChangeBitField made by Qt's copy
    constructor: a C++ QAbstract3DSeriesChangeBitField of its own, which
    Python owns, holding what this one holds.
    """
    return QAbstract3DSeriesChangeBitField(self)

  def __deepcopy__(self, memo: dict) -> QAbstract3DSeriesChangeBitField:
    """As '__copy__': C++ copies a QAbstract3DSeriesChangeBitField whole."""
    return QAbstract3DSeriesChangeBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstract3DSeriesChangeBitField::QAbstract3DSeriesChangeBitField()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dserieschangebitfield.html
    """
    #  QAbstract3DSeriesChangeBitField::QAbstract3DSeriesChangeBitField()
    self._noteCreation(
        QAbstract3DSeriesChangeBitField, lambda: Rituals.callFrom(
            'QtGraphs', 'ritual_ZN31QAbstract3DSeriesChangeBitFieldC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAbstract3DSeriesChangeBitField) -> None:
    """
    Notes what was given, for Qt's
    'QAbstract3DSeriesChangeBitField::QAbstract3DSeriesChangeBitField(const
    QAbstract3DSeriesChangeBitField &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dserieschangebitfield.html

    Parameters
    ----------

    other : QAbstract3DSeriesChangeBitField
      Passed on as a value: Qt reads the C++ QAbstract3DSeriesChangeBitField,
      which stays Python's own.
    """
    #  QAbstract3DSeriesChangeBitField::QAbstract3DSeriesChangeBitField(const
    #      QAbstract3DSeriesChangeBitField &other)
    self._noteCreation(
        QAbstract3DSeriesChangeBitField, lambda: Rituals.callFrom(
            'QtGraphs', 'ritual_ZN31QAbstract3DSeriesChangeBitFieldC1ERKS_',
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
