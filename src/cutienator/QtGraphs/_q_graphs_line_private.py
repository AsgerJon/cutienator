"""
QGraphsLinePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qgraphstheme_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGraphsLinePrivate to be private: it declares the class in a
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
from ..QtCore import QSharedData


class QGraphsLinePrivate(QSharedData):
  """
  The cute side of Qt's QGraphsLinePrivate: a plain Python object standing in
  front of one C++ QGraphsLinePrivate.

  It is built on the cute 'QSharedData', as Qt's QGraphsLinePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QGraphsLinePrivate around as a copy, so every C++
  QGraphsLinePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGraphsLinePrivate that has a ritual and that Python
  can call so far, 3 names in all: 'resetCustomBits', '__eq__', '__ne__'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QGraphsLinePrivate that Python can read are attributes, 9 in all:
  'm_mainColor', 'm_subColor', 'm_mainWidth', 'm_subWidth',
  'm_labelTextColor', 'm_mainThemeColor', 'm_subThemeColor',
  'm_labelTextThemeColor', 'm_bits'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphsLinePrivate::~QGraphsLinePrivate()': the destructor: Python
    removes its C++ QGraphsLinePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGraphsLinePrivate is created at the first use, not by
    'QGraphsLinePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphsLinePrivate back gives a copy the ritual made
    for Python, in a new cute QGraphsLinePrivate.
  """

  #  The classes Qt writes inside QGraphsLinePrivate, each a class in here as
  #  in C++.

  class QGraphsLineCustomField(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphsLinePrivate::QGraphsLineCustomField: a plain
    Python object standing in front of one C++
    QGraphsLinePrivate::QGraphsLineCustomField.

    C++ hands a QGraphsLinePrivate::QGraphsLineCustomField around as a copy,
    so every C++ QGraphsLinePrivate::QGraphsLineCustomField behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QGraphsLinePrivate::QGraphsLineCustomField yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QGraphsLinePrivate::QGraphsLineCustomField that Python can read are
    attributes, 3 in all: 'mainColorCustom', 'subColorCustom',
    'labelTextColorCustom'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QGraphsLinePrivate::QGraphsLineCustomField::~QGraphsLineCustomField(
      )': the destructor: Python removes its C++
      QGraphsLinePrivate::QGraphsLineCustomField by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QGraphsLinePrivate::QGraphsLineCustomField is created at the
      first use, not by 'QGraphsLinePrivate::QGraphsLineCustomField(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphsLinePrivate::QGraphsLineCustomField back
      gives a copy the ritual made for Python, in a new cute
      QGraphsLinePrivate::QGraphsLineCustomField.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphsLinePrivate::QGraphsLineCustomField'

    #  Qt's '~QGraphsLinePrivate::QGraphsLineCustomField()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QGraphsLinePrivate::QGraphsLineCustomField behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN18QGraphsLinePrivate22QGraphsLineCustomFieldD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphsLinePrivate::QGraphsLineCustomField,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    mainColorCustom = Field()
    subColorCustom = Field()
    labelTextColorCustom = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mainColorCustom.GET
    def _getMainColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsLinePrivate::QGraphsLineCustomField::mainColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsLinePrivate::QGraphsLineCustomField::mainColorCustom
      return self.uglySide.call(
          'ritual_get_18QGraphsLinePrivate22QGraphsLineCustomField15mainCol'
          'orCustom',
      )

    @subColorCustom.GET
    def _getSubColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsLinePrivate::QGraphsLineCustomField::subColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsLinePrivate::QGraphsLineCustomField::subColorCustom
      return self.uglySide.call(
          'ritual_get_18QGraphsLinePrivate22QGraphsLineCustomField14subColo'
          'rCustom',
      )

    @labelTextColorCustom.GET
    def _getLabelTextColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsLinePrivate::QGraphsLineCustomField::labelTextColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsLinePrivate::QGraphsLineCustomField::labelTextColorCustom
      return self.uglySide.call(
          'ritual_get_18QGraphsLinePrivate22QGraphsLineCustomField20labelTe'
          'xtColorCustom',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mainColorCustom.SET
    def _setMainColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsLinePrivate::QGraphsLineCustomField::mainColorCustom'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('mainColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsLinePrivate::QGraphsLineCustomField::mainColorCustom
      self.uglySide.call(
          'ritual_set_18QGraphsLinePrivate22QGraphsLineCustomField15mainCol'
          'orCustom',
          value,
      )

    @subColorCustom.SET
    def _setSubColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsLinePrivate::QGraphsLineCustomField::subColorCustom'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('subColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsLinePrivate::QGraphsLineCustomField::subColorCustom
      self.uglySide.call(
          'ritual_set_18QGraphsLinePrivate22QGraphsLineCustomField14subColo'
          'rCustom',
          value,
      )

    @labelTextColorCustom.SET
    def _setLabelTextColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsLinePrivate::QGraphsLineCustomField::labelTextColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('labelTextColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsLinePrivate::QGraphsLineCustomField::labelTextColorCustom
      self.uglySide.call(
          'ritual_set_18QGraphsLinePrivate22QGraphsLineCustomField20labelTe'
          'xtColorCustom',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QGraphsLineCustomField:
      """
      Gives a new QGraphsLinePrivate::QGraphsLineCustomField made by Qt's
      copy constructor: a C++ QGraphsLinePrivate::QGraphsLineCustomField of
      its own, which Python owns, holding what this one holds.
      """
      return QGraphsLinePrivate.QGraphsLineCustomField(self)

    def __deepcopy__(self, memo: dict) -> QGraphsLineCustomField:
      """As '__copy__': C++ copies a QGraphsLinePrivate::QGraphsLineCustomField whole."""
      return QGraphsLinePrivate.QGraphsLineCustomField(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphsLinePrivate::QGraphsLineCustomField::QGraphsLineCustomField()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphslineprivate-qgraphslinecustomfield.html
      """
      #  QGraphsLinePrivate::QGraphsLineCustomField::QGraphsLineCustomField()
      self._noteCreation(
          QGraphsLinePrivate.QGraphsLineCustomField,
          lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN18QGraphsLinePrivate22QGraphsLineCustomFieldC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QGraphsLinePrivate.QGraphsLineCustomField,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGraphsLinePrivate::QGraphsLineCustomField::QGraphsLineCustomField(
      const QGraphsLinePrivate::QGraphsLineCustomField &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphslineprivate-qgraphslinecustomfield.html

      Parameters
      ----------

      other : QGraphsLinePrivate.QGraphsLineCustomField
        Passed on as a value: Qt reads the C++
        QGraphsLinePrivate::QGraphsLineCustomField, which stays Python's own.
      """
      #  QGraphsLinePrivate::QGraphsLineCustomField::
      #      QGraphsLineCustomField(const
      #      QGraphsLinePrivate::QGraphsLineCustomField &other)
      self._noteCreation(
          QGraphsLinePrivate.QGraphsLineCustomField,
          lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN18QGraphsLinePrivate22QGraphsLineCustomFieldC1ERKS0'
              '_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphsLinePrivate'

  #  Qt's '~QGraphsLinePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QGraphsLinePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGraphsLinePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphsLinePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mainColor = Field()
  m_subColor = Field()
  m_mainWidth = Field()
  m_subWidth = Field()
  m_labelTextColor = Field()
  m_mainThemeColor = Field()
  m_subThemeColor = Field()
  m_labelTextThemeColor = Field()
  m_bits = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mainColor.GET
  def _getM_mainColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsLinePrivate::m_mainColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphsLinePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QGraphsLinePrivate::m_mainColor
    address = self.uglySide.call(
        'ritual_get_18QGraphsLinePrivate11m_mainColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_subColor.GET
  def _getM_subColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsLinePrivate::m_subColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphsLinePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QGraphsLinePrivate::m_subColor
    address = self.uglySide.call(
        'ritual_get_18QGraphsLinePrivate10m_subColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_mainWidth.GET
  def _getM_mainWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphsLinePrivate::m_mainWidth'.
    """
    #  reads the data member qreal QGraphsLinePrivate::m_mainWidth
    return self.uglySide.call('ritual_get_18QGraphsLinePrivate11m_mainWidth')

  @m_subWidth.GET
  def _getM_subWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphsLinePrivate::m_subWidth'.
    """
    #  reads the data member qreal QGraphsLinePrivate::m_subWidth
    return self.uglySide.call('ritual_get_18QGraphsLinePrivate10m_subWidth')

  @m_labelTextColor.GET
  def _getM_labelTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsLinePrivate::m_labelTextColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsLinePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QGraphsLinePrivate::m_labelTextColor
    address = self.uglySide.call(
        'ritual_get_18QGraphsLinePrivate16m_labelTextColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_mainThemeColor.GET
  def _getM_mainThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsLinePrivate::m_mainThemeColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsLinePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QGraphsLinePrivate::m_mainThemeColor
    address = self.uglySide.call(
        'ritual_get_18QGraphsLinePrivate16m_mainThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_subThemeColor.GET
  def _getM_subThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsLinePrivate::m_subThemeColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsLinePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QGraphsLinePrivate::m_subThemeColor
    address = self.uglySide.call(
        'ritual_get_18QGraphsLinePrivate15m_subThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelTextThemeColor.GET
  def _getM_labelTextThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsLinePrivate::m_labelTextThemeColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsLinePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QGraphsLinePrivate::m_labelTextThemeColor
    address = self.uglySide.call(
        'ritual_get_18QGraphsLinePrivate21m_labelTextThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_bits.GET
  def _getM_bits(self) -> QGraphsLineCustomField:
    """
    Reads Qt's data member 'QGraphsLinePrivate::QGraphsLineCustomField
    QGraphsLinePrivate::m_bits' in place: what it gives stands for the member
    itself, and a change made through it changes this QGraphsLinePrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QGraphsLineCustomField
    #      QGraphsLinePrivate::m_bits
    address = self.uglySide.call('ritual_get_18QGraphsLinePrivate6m_bits')
    return QGraphsLinePrivate.QGraphsLineCustomField._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mainColor.SET
  def _setM_mainColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsLinePrivate::m_mainColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_mainColor', value, QColor)
    #  writes the data member QColor QGraphsLinePrivate::m_mainColor
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate11m_mainColor', self._valueOf(value),
    )

  @m_subColor.SET
  def _setM_subColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsLinePrivate::m_subColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_subColor', value, QColor)
    #  writes the data member QColor QGraphsLinePrivate::m_subColor
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate10m_subColor', self._valueOf(value),
    )

  @m_mainWidth.SET
  def _setM_mainWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphsLinePrivate::m_mainWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_mainWidth', value, int, float)
    #  writes the data member qreal QGraphsLinePrivate::m_mainWidth
    self.uglySide.call('ritual_set_18QGraphsLinePrivate11m_mainWidth', value)

  @m_subWidth.SET
  def _setM_subWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphsLinePrivate::m_subWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_subWidth', value, int, float)
    #  writes the data member qreal QGraphsLinePrivate::m_subWidth
    self.uglySide.call('ritual_set_18QGraphsLinePrivate10m_subWidth', value)

  @m_labelTextColor.SET
  def _setM_labelTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsLinePrivate::m_labelTextColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelTextColor', value, QColor)
    #  writes the data member QColor QGraphsLinePrivate::m_labelTextColor
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate16m_labelTextColor',
        self._valueOf(value),
    )

  @m_mainThemeColor.SET
  def _setM_mainThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsLinePrivate::m_mainThemeColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_mainThemeColor', value, QColor)
    #  writes the data member QColor QGraphsLinePrivate::m_mainThemeColor
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate16m_mainThemeColor',
        self._valueOf(value),
    )

  @m_subThemeColor.SET
  def _setM_subThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsLinePrivate::m_subThemeColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_subThemeColor', value, QColor)
    #  writes the data member QColor QGraphsLinePrivate::m_subThemeColor
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate15m_subThemeColor',
        self._valueOf(value),
    )

  @m_labelTextThemeColor.SET
  def _setM_labelTextThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsLinePrivate::m_labelTextThemeColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelTextThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsLinePrivate::m_labelTextThemeColor
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate21m_labelTextThemeColor',
        self._valueOf(value),
    )

  @m_bits.SET
  def _setM_bits(self, value: QGraphsLineCustomField) -> None:
    """
    Writes Qt's data member 'QGraphsLinePrivate::QGraphsLineCustomField
    QGraphsLinePrivate::m_bits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGraphsLinePrivate.QGraphsLineCustomField):
      raise TypeException(
          'm_bits', value, QGraphsLinePrivate.QGraphsLineCustomField)
    #  writes the data member QGraphsLineCustomField
    #      QGraphsLinePrivate::m_bits
    self.uglySide.call(
        'ritual_set_18QGraphsLinePrivate6m_bits', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphsLinePrivate:
    """
    Gives a new QGraphsLinePrivate made by Qt's copy constructor: a C++
    QGraphsLinePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QGraphsLinePrivate(self)

  def __deepcopy__(self, memo: dict) -> QGraphsLinePrivate:
    """As '__copy__': C++ copies a QGraphsLinePrivate whole."""
    return QGraphsLinePrivate(self)

  @overload(THIS)
  def __eq__(self, rhs: QGraphsLinePrivate) -> bool:
    """
    Calls Qt's 'bool operator==(const QGraphsLinePrivate &lhs, const
    QGraphsLinePrivate &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphslineprivate.html#operator==

    Parameters
    ----------

    rhs : QGraphsLinePrivate
      Passed on as a value: Qt reads the C++ QGraphsLinePrivate, which stays
      Python's own.
    """
    #  bool operator==(const QGraphsLinePrivate &lhs, const
    #      QGraphsLinePrivate &rhs)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZeqRK18QGraphsLinePrivateS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QGraphsLinePrivate) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGraphsLinePrivate &lhs, const
    QGraphsLinePrivate &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphslineprivate.html#operator!=

    Parameters
    ----------

    rhs : QGraphsLinePrivate
      Passed on as a value: Qt reads the C++ QGraphsLinePrivate, which stays
      Python's own.
    """
    #  bool operator!=(const QGraphsLinePrivate &lhs, const
    #      QGraphsLinePrivate &rhs)
    return Rituals.callFrom(
        'QtGraphs', 'ritual_ZneRK18QGraphsLinePrivateS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphsLinePrivate::QGraphsLinePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphslineprivate.html#QGraphsLinePrivate
    """
    #  QGraphsLinePrivate::QGraphsLinePrivate()
    self._noteCreation(QGraphsLinePrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN18QGraphsLinePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGraphsLinePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGraphsLinePrivate::QGraphsLinePrivate(const QGraphsLinePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphslineprivate.html#QGraphsLinePrivate

    Parameters
    ----------

    other : QGraphsLinePrivate
      Passed on as a value: Qt reads the C++ QGraphsLinePrivate, which stays
      Python's own.
    """
    #  QGraphsLinePrivate::QGraphsLinePrivate(const QGraphsLinePrivate
    #      &other)
    self._noteCreation(QGraphsLinePrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN18QGraphsLinePrivateC1ERKS_',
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

  def resetCustomBits(self) -> None:
    """
    Calls Qt's 'void QGraphsLinePrivate::resetCustomBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphslineprivate.html#resetCustomBits
    """
    #  void QGraphsLinePrivate::resetCustomBits()
    self.uglySide.call('ritual_ZN18QGraphsLinePrivate15resetCustomBitsEv')
