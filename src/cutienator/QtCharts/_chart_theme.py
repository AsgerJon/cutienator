"""
ChartTheme binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/charttheme_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means ChartTheme to be private: it declares the class in a header it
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
from . import QChart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QBrush, QColor, QFont, QGradient, QLinearGradient, QPen


class ChartTheme(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ChartTheme: a plain Python object standing in front
  of one C++ ChartTheme.

  C++ hands a ChartTheme around as a copy, so every C++ ChartTheme behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ChartTheme that has a ritual and that Python can
  call so far, 15 names in all: 'id', 'seriesGradients', 'seriesColors',
  'chartBackgroundGradient', 'masterFont', 'labelFont', 'labelBrush',
  'axisLinePen', 'backgroundShadesPen', 'outlinePen',
  'backgroundShadesBrush', 'backgroundShades',
  'isBackgroundDropShadowEnabled', 'gridLinePen', 'minorGridLinePen'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  ChartTheme that Python can read are attributes, 15 in all: 'm_id',
  'm_seriesColors', 'm_seriesGradients', 'm_chartBackgroundGradient',
  'm_masterFont', 'm_labelFont', 'm_labelBrush', 'm_axisLinePen',
  'm_backgroundShadesPen', 'm_outlinePen', 'm_backgroundShadesBrush',
  'm_backgroundShades', 'm_backgroundDropShadowEnabled', 'm_gridLinePen',
  'm_minorGridLinePen'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ChartTheme::~ChartTheme()': the destructor: Python removes its C++
    ChartTheme by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ChartTheme is created at the first use, not by 'ChartTheme(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ChartTheme back gives a copy the ritual made for
    Python, in a new cute ChartTheme.
  """

  #  The enums Qt writes inside ChartTheme, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class BackgroundShadesMode(CuteNum):
    """
    The enum 'ChartTheme::BackgroundShadesMode' of Qt, with the 4 names Qt
    gives in it.
    """

    BackgroundShadesNone = Kee[int](0)
    BackgroundShadesVertical = Kee[int](1)
    BackgroundShadesHorizontal = Kee[int](2)
    BackgroundShadesBoth = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ChartTheme'

  #  Qt's '~ChartTheme()'. Naming it makes this a value class: Python owns
  #  every C++ ChartTheme behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10ChartThemeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ChartTheme, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_id = Field()
  m_seriesColors = Field()
  m_seriesGradients = Field()
  m_chartBackgroundGradient = Field()
  m_masterFont = Field()
  m_labelFont = Field()
  m_labelBrush = Field()
  m_axisLinePen = Field()
  m_backgroundShadesPen = Field()
  m_outlinePen = Field()
  m_backgroundShadesBrush = Field()
  m_backgroundShades = Field()
  m_backgroundDropShadowEnabled = Field()
  m_gridLinePen = Field()
  m_minorGridLinePen = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> QChart.ChartTheme:
    """
    Reads Qt's data member 'QChart::ChartTheme ChartTheme::m_id'.
    """
    #  reads the data member QChart::ChartTheme ChartTheme::m_id
    return QChart.ChartTheme(self.uglySide.call(
        'ritual_get_10ChartTheme4m_id',
    ))

  @m_seriesColors.GET
  def _getM_seriesColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor> ChartTheme::m_seriesColors' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ChartTheme. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QColor> ChartTheme::m_seriesColors
    address = self.uglySide.call('ritual_get_10ChartTheme14m_seriesColors')
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @m_seriesGradients.GET
  def _getM_seriesGradients(self) -> QList[QGradient]:
    """
    Reads Qt's data member 'QList<QGradient> ChartTheme::m_seriesGradients'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ChartTheme. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QGradient> ChartTheme::m_seriesGradients
    address = self.uglySide.call(
        'ritual_get_10ChartTheme17m_seriesGradients',
    )
    from ..QtGui import QGradient
    return QList[QGradient]._cuteInside(address, self)

  @m_chartBackgroundGradient.GET
  def _getM_chartBackgroundGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    ChartTheme::m_chartBackgroundGradient' in place: what it gives stands for
    the member itself, and a change made through it changes this ChartTheme.
    It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      ChartTheme::m_chartBackgroundGradient
    address = self.uglySide.call(
        'ritual_get_10ChartTheme25m_chartBackgroundGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_masterFont.GET
  def _getM_masterFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont ChartTheme::m_masterFont' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QFont ChartTheme::m_masterFont
    address = self.uglySide.call('ritual_get_10ChartTheme12m_masterFont')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_labelFont.GET
  def _getM_labelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont ChartTheme::m_labelFont' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QFont ChartTheme::m_labelFont
    address = self.uglySide.call('ritual_get_10ChartTheme11m_labelFont')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_labelBrush.GET
  def _getM_labelBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush ChartTheme::m_labelBrush' in place: what
    it gives stands for the member itself, and a change made through it
    changes this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush ChartTheme::m_labelBrush
    address = self.uglySide.call('ritual_get_10ChartTheme12m_labelBrush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_axisLinePen.GET
  def _getM_axisLinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen ChartTheme::m_axisLinePen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QPen ChartTheme::m_axisLinePen
    address = self.uglySide.call('ritual_get_10ChartTheme13m_axisLinePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_backgroundShadesPen.GET
  def _getM_backgroundShadesPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen ChartTheme::m_backgroundShadesPen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QPen ChartTheme::m_backgroundShadesPen
    address = self.uglySide.call(
        'ritual_get_10ChartTheme21m_backgroundShadesPen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_outlinePen.GET
  def _getM_outlinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen ChartTheme::m_outlinePen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QPen ChartTheme::m_outlinePen
    address = self.uglySide.call('ritual_get_10ChartTheme12m_outlinePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_backgroundShadesBrush.GET
  def _getM_backgroundShadesBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush ChartTheme::m_backgroundShadesBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ChartTheme. It keeps this object alive while it
    is held.
    """
    #  reads the data member QBrush ChartTheme::m_backgroundShadesBrush
    address = self.uglySide.call(
        'ritual_get_10ChartTheme23m_backgroundShadesBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_backgroundShades.GET
  def _getM_backgroundShades(self) -> BackgroundShadesMode:
    """
    Reads Qt's data member 'ChartTheme::BackgroundShadesMode
    ChartTheme::m_backgroundShades'.
    """
    #  reads the data member BackgroundShadesMode
    #      ChartTheme::m_backgroundShades
    return ChartTheme.BackgroundShadesMode(self.uglySide.call(
        'ritual_get_10ChartTheme18m_backgroundShades',
    ))

  @m_backgroundDropShadowEnabled.GET
  def _getM_backgroundDropShadowEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool ChartTheme::m_backgroundDropShadowEnabled'.
    """
    #  reads the data member bool ChartTheme::m_backgroundDropShadowEnabled
    return self.uglySide.call(
        'ritual_get_10ChartTheme29m_backgroundDropShadowEnabled',
    )

  @m_gridLinePen.GET
  def _getM_gridLinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen ChartTheme::m_gridLinePen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QPen ChartTheme::m_gridLinePen
    address = self.uglySide.call('ritual_get_10ChartTheme13m_gridLinePen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_minorGridLinePen.GET
  def _getM_minorGridLinePen(self) -> QPen:
    """
    Reads Qt's data member 'QPen ChartTheme::m_minorGridLinePen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this ChartTheme. It keeps this object alive while it is held.
    """
    #  reads the data member QPen ChartTheme::m_minorGridLinePen
    address = self.uglySide.call(
        'ritual_get_10ChartTheme18m_minorGridLinePen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  def id(self) -> QChart.ChartTheme:
    """
    Calls Qt's 'QChart::ChartTheme ChartTheme::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#id

    Returns
    -------

    QChart.ChartTheme
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QChart.ChartTheme(number)' gives.
    """
    #  QChart::ChartTheme ChartTheme::id() const
    return QChart.ChartTheme(self.uglySide.call(
        'ritual_ZNK10ChartTheme2idEv',
    ))

  def seriesGradients(self) -> QList[QGradient]:
    """
    Calls Qt's 'QList<QGradient> ChartTheme::seriesGradients() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#seriesGradients

    Returns
    -------

    QList[QGradient]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGradient> ChartTheme::seriesGradients() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme15seriesGradientsEv')
    from ..QtGui import QGradient
    return QList[QGradient]._cuteOwning(address)

  def seriesColors(self) -> QList[QColor]:
    """
    Calls Qt's 'QList<QColor> ChartTheme::seriesColors() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#seriesColors

    Returns
    -------

    QList[QColor]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QColor> ChartTheme::seriesColors() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme12seriesColorsEv')
    from ..QtGui import QColor
    return QList[QColor]._cuteOwning(address)

  def chartBackgroundGradient(self) -> QLinearGradient:
    """
    Calls Qt's 'QLinearGradient ChartTheme::chartBackgroundGradient() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/charttheme.html#chartBackgroundGradient

    Returns
    -------

    QLinearGradient
      A new cute QLinearGradient around the copy Qt gave back. Python owns
      it.
    """
    #  QLinearGradient ChartTheme::chartBackgroundGradient() const
    address = self.uglySide.call(
        'ritual_ZNK10ChartTheme23chartBackgroundGradientEv',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteOwning(address)

  def masterFont(self) -> QFont:
    """
    Calls Qt's 'QFont ChartTheme::masterFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#masterFont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont ChartTheme::masterFont() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme10masterFontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def labelFont(self) -> QFont:
    """
    Calls Qt's 'QFont ChartTheme::labelFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#labelFont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont ChartTheme::labelFont() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme9labelFontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def labelBrush(self) -> QBrush:
    """
    Calls Qt's 'QBrush ChartTheme::labelBrush() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#labelBrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush ChartTheme::labelBrush() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme10labelBrushEv')
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def axisLinePen(self) -> QPen:
    """
    Calls Qt's 'QPen ChartTheme::axisLinePen() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#axisLinePen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen ChartTheme::axisLinePen() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme11axisLinePenEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def backgroundShadesPen(self) -> QPen:
    """
    Calls Qt's 'QPen ChartTheme::backgroundShadesPen() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/charttheme.html#backgroundShadesPen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen ChartTheme::backgroundShadesPen() const
    address = self.uglySide.call(
        'ritual_ZNK10ChartTheme19backgroundShadesPenEv',
    )
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def outlinePen(self) -> QPen:
    """
    Calls Qt's 'QPen ChartTheme::outlinePen() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#outlinePen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen ChartTheme::outlinePen() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme10outlinePenEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def backgroundShadesBrush(self) -> QBrush:
    """
    Calls Qt's 'QBrush ChartTheme::backgroundShadesBrush() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/charttheme.html#backgroundShadesBrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush ChartTheme::backgroundShadesBrush() const
    address = self.uglySide.call(
        'ritual_ZNK10ChartTheme21backgroundShadesBrushEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def backgroundShades(self) -> BackgroundShadesMode:
    """
    Calls Qt's 'BackgroundShadesMode ChartTheme::backgroundShades() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#backgroundShades

    Returns
    -------

    BackgroundShadesMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'BackgroundShadesMode(number)' gives.
    """
    #  BackgroundShadesMode ChartTheme::backgroundShades() const
    return ChartTheme.BackgroundShadesMode(self.uglySide.call(
        'ritual_ZNK10ChartTheme16backgroundShadesEv',
    ))

  def isBackgroundDropShadowEnabled(self) -> bool:
    """
    Calls Qt's 'bool ChartTheme::isBackgroundDropShadowEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/charttheme.html#isBackgroundDropShadowEnabled
    """
    #  bool ChartTheme::isBackgroundDropShadowEnabled() const
    return self.uglySide.call(
        'ritual_ZNK10ChartTheme29isBackgroundDropShadowEnabledEv',
    )

  def gridLinePen(self) -> QPen:
    """
    Calls Qt's 'QPen ChartTheme::gridLinePen() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#gridLinePen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen ChartTheme::gridLinePen() const
    address = self.uglySide.call('ritual_ZNK10ChartTheme11gridLinePenEv')
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  def minorGridLinePen(self) -> QPen:
    """
    Calls Qt's 'QPen ChartTheme::minorGridLinePen() const'.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#minorGridLinePen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen ChartTheme::minorGridLinePen() const
    address = self.uglySide.call(
        'ritual_ZNK10ChartTheme16minorGridLinePenEv',
    )
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: QChart.ChartTheme) -> None:
    """
    Writes Qt's data member 'QChart::ChartTheme ChartTheme::m_id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QChart.ChartTheme):
      raise TypeException('m_id', value, QChart.ChartTheme)
    #  writes the data member QChart::ChartTheme ChartTheme::m_id
    self.uglySide.call('ritual_set_10ChartTheme4m_id', value.value)

  @m_seriesColors.SET
  def _setM_seriesColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor> ChartTheme::m_seriesColors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('m_seriesColors', value, QList[QColor])
    #  writes the data member QList<QColor> ChartTheme::m_seriesColors
    self.uglySide.call(
        'ritual_set_10ChartTheme14m_seriesColors', self._valueOf(value),
    )

  @m_seriesGradients.SET
  def _setM_seriesGradients(self, value: QList[QGradient]) -> None:
    """
    Writes Qt's data member 'QList<QGradient> ChartTheme::m_seriesGradients'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QGradient
    if isinstance(value, (list, tuple)):
      value = QList[QGradient](value)
    if not isinstance(value, QList[QGradient]):
      raise TypeException('m_seriesGradients', value, QList[QGradient])
    #  writes the data member QList<QGradient> ChartTheme::m_seriesGradients
    self.uglySide.call(
        'ritual_set_10ChartTheme17m_seriesGradients', self._valueOf(value),
    )

  @m_chartBackgroundGradient.SET
  def _setM_chartBackgroundGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    ChartTheme::m_chartBackgroundGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException(
          'm_chartBackgroundGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      ChartTheme::m_chartBackgroundGradient
    self.uglySide.call(
        'ritual_set_10ChartTheme25m_chartBackgroundGradient',
        self._valueOf(value),
    )

  @m_masterFont.SET
  def _setM_masterFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont ChartTheme::m_masterFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_masterFont', value, QFont)
    #  writes the data member QFont ChartTheme::m_masterFont
    self.uglySide.call(
        'ritual_set_10ChartTheme12m_masterFont', self._valueOf(value),
    )

  @m_labelFont.SET
  def _setM_labelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont ChartTheme::m_labelFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_labelFont', value, QFont)
    #  writes the data member QFont ChartTheme::m_labelFont
    self.uglySide.call(
        'ritual_set_10ChartTheme11m_labelFont', self._valueOf(value),
    )

  @m_labelBrush.SET
  def _setM_labelBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush ChartTheme::m_labelBrush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_labelBrush', value, QBrush)
    #  writes the data member QBrush ChartTheme::m_labelBrush
    self.uglySide.call(
        'ritual_set_10ChartTheme12m_labelBrush', self._valueOf(value),
    )

  @m_axisLinePen.SET
  def _setM_axisLinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen ChartTheme::m_axisLinePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_axisLinePen', value, QPen)
    #  writes the data member QPen ChartTheme::m_axisLinePen
    self.uglySide.call(
        'ritual_set_10ChartTheme13m_axisLinePen', self._valueOf(value),
    )

  @m_backgroundShadesPen.SET
  def _setM_backgroundShadesPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen ChartTheme::m_backgroundShadesPen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_backgroundShadesPen', value, QPen)
    #  writes the data member QPen ChartTheme::m_backgroundShadesPen
    self.uglySide.call(
        'ritual_set_10ChartTheme21m_backgroundShadesPen',
        self._valueOf(value),
    )

  @m_outlinePen.SET
  def _setM_outlinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen ChartTheme::m_outlinePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_outlinePen', value, QPen)
    #  writes the data member QPen ChartTheme::m_outlinePen
    self.uglySide.call(
        'ritual_set_10ChartTheme12m_outlinePen', self._valueOf(value),
    )

  @m_backgroundShadesBrush.SET
  def _setM_backgroundShadesBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush ChartTheme::m_backgroundShadesBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_backgroundShadesBrush', value, QBrush)
    #  writes the data member QBrush ChartTheme::m_backgroundShadesBrush
    self.uglySide.call(
        'ritual_set_10ChartTheme23m_backgroundShadesBrush',
        self._valueOf(value),
    )

  @m_backgroundShades.SET
  def _setM_backgroundShades(self, value: BackgroundShadesMode) -> None:
    """
    Writes Qt's data member 'ChartTheme::BackgroundShadesMode
    ChartTheme::m_backgroundShades'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, ChartTheme.BackgroundShadesMode):
      raise TypeException(
          'm_backgroundShades', value, ChartTheme.BackgroundShadesMode)
    #  writes the data member BackgroundShadesMode
    #      ChartTheme::m_backgroundShades
    self.uglySide.call(
        'ritual_set_10ChartTheme18m_backgroundShades', value.value,
    )

  @m_backgroundDropShadowEnabled.SET
  def _setM_backgroundDropShadowEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ChartTheme::m_backgroundDropShadowEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_backgroundDropShadowEnabled', value, bool)
    #  writes the data member bool ChartTheme::m_backgroundDropShadowEnabled
    self.uglySide.call(
        'ritual_set_10ChartTheme29m_backgroundDropShadowEnabled', value,
    )

  @m_gridLinePen.SET
  def _setM_gridLinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen ChartTheme::m_gridLinePen'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_gridLinePen', value, QPen)
    #  writes the data member QPen ChartTheme::m_gridLinePen
    self.uglySide.call(
        'ritual_set_10ChartTheme13m_gridLinePen', self._valueOf(value),
    )

  @m_minorGridLinePen.SET
  def _setM_minorGridLinePen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen ChartTheme::m_minorGridLinePen'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_minorGridLinePen', value, QPen)
    #  writes the data member QPen ChartTheme::m_minorGridLinePen
    self.uglySide.call(
        'ritual_set_10ChartTheme18m_minorGridLinePen', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ChartTheme:
    """
    Gives a new ChartTheme made by Qt's copy constructor: a C++ ChartTheme of
    its own, which Python owns, holding what this one holds.
    """
    return ChartTheme(self)

  def __deepcopy__(self, memo: dict) -> ChartTheme:
    """As '__copy__': C++ copies a ChartTheme whole."""
    return ChartTheme(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QChart.ChartTheme)
  def __init__(
      self,
      id: QChart.ChartTheme = QChart.ChartTheme.ChartThemeLight,
  ) -> None:
    """
    Notes what was given, for Qt's 'ChartTheme::ChartTheme(QChart::ChartTheme
    id)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#ChartTheme

    Parameters
    ----------

    id : QChart.ChartTheme
      Passed on as its number. May be left out, as in Qt: it is then
      QChart.ChartTheme.ChartThemeLight.
    """
    #  ChartTheme::ChartTheme(QChart::ChartTheme id)
    self._noteCreation(ChartTheme, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN10ChartThemeC1EN6QChart10ChartThemeE',
        id.value,
    ))

  @overload(THIS)
  def __init__(self, other: ChartTheme) -> None:
    """
    Notes what was given, for Qt's 'ChartTheme::ChartTheme(const ChartTheme
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/charttheme.html#ChartTheme

    Parameters
    ----------

    other : ChartTheme
      Passed on as a value: Qt reads the C++ ChartTheme, which stays Python's
      own.
    """
    #  ChartTheme::ChartTheme(const ChartTheme &other)
    self._noteCreation(ChartTheme, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN10ChartThemeC1ERKS_', self._valueOf(other),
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
