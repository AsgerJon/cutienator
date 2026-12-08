"""
Q3DThemePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dtheme_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DThemePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import Q3DTheme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Q3DThemePrivate(QObject):
  """
  The cute side of Qt's Q3DThemePrivate: a plain Python object standing in
  front of one C++ Q3DThemePrivate.

  It is built on the cute 'QObject', as Qt's Q3DThemePrivate is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Q3DThemePrivate that has a ritual and that Python
  can call so far, 9 names in all: 'metaObject', 'tr', 'resetDirtyBits',
  'sync', 'isDefaultTheme', 'setDefaultTheme', 'isForcePredefinedType',
  'setForcePredefinedType', 'needRender'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's Q3DThemePrivate that Python
  can read are attributes, 26 in all: 'm_themeId', 'm_dirtyBits',
  'm_baseColors', 'm_backgroundColor', 'm_windowColor', 'm_textColor',
  'm_textBackgroundColor', 'm_gridLineColor', 'm_singleHighlightColor',
  'm_multiHighlightColor', 'm_lightColor', 'm_baseGradients',
  'm_singleHighlightGradient', 'm_multiHighlightGradient', 'm_lightStrength',
  'm_ambientLightStrength', 'm_highlightLightStrength', 'm_labelBorders',
  'm_colorStyle', 'm_font', 'm_backgoundEnabled', 'm_gridEnabled',
  'm_labelBackground', 'm_isDefaultTheme', 'm_forcePredefinedType', 'q_ptr';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Q3DThemePrivate::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Q3DThemePrivate::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'Q3DThemePrivate::~Q3DThemePrivate()': the destructor: Python never
    removes a C++ Q3DThemePrivate.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Q3DThemePrivate is created at the first use, not by
    'Q3DThemePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Q3DThemePrivate.
  - Qt tells when it has removed the C++ Q3DThemePrivate. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString Q3DThemePrivate::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dthemeprivate.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Q3DThemePrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN15Q3DThemePrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DThemePrivate'
  #  The signals Qt declares in Q3DThemePrivate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('needRender',)

  #  What C++ makes a Q3DThemePrivate of, unasked, where a Q3DThemePrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a Q3DThemePrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Q3DTheme',)

  #  A C++ Q3DThemePrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Q3DThemePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DThemePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_themeId = Field()
  m_dirtyBits = Field()
  m_baseColors = Field()
  m_backgroundColor = Field()
  m_windowColor = Field()
  m_textColor = Field()
  m_textBackgroundColor = Field()
  m_gridLineColor = Field()
  m_singleHighlightColor = Field()
  m_multiHighlightColor = Field()
  m_lightColor = Field()
  m_baseGradients = Field()
  m_singleHighlightGradient = Field()
  m_multiHighlightGradient = Field()
  m_lightStrength = Field()
  m_ambientLightStrength = Field()
  m_highlightLightStrength = Field()
  m_labelBorders = Field()
  m_colorStyle = Field()
  m_font = Field()
  m_backgoundEnabled = Field()
  m_gridEnabled = Field()
  m_labelBackground = Field()
  m_isDefaultTheme = Field()
  m_forcePredefinedType = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_themeId.GET
  def _getM_themeId(self) -> Q3DTheme.Theme:
    """
    Reads Qt's data member 'Q3DTheme::Theme Q3DThemePrivate::m_themeId'.
    """
    #  reads the data member Q3DTheme::Theme Q3DThemePrivate::m_themeId
    return Q3DTheme.Theme(self.uglySide.call(
        'ritual_get_15Q3DThemePrivate9m_themeId',
    ))

  @m_dirtyBits.GET
  def _getM_dirtyBits(self) -> Q3DThemeDirtyBitField:
    """
    Reads Qt's data member 'Q3DThemeDirtyBitField
    Q3DThemePrivate::m_dirtyBits' in place: what it gives stands for the
    member itself, and a change made through it changes this Q3DThemePrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member Q3DThemeDirtyBitField
    #      Q3DThemePrivate::m_dirtyBits
    address = self.uglySide.call('ritual_get_15Q3DThemePrivate11m_dirtyBits')
    from . import Q3DThemeDirtyBitField
    return Q3DThemeDirtyBitField._cuteInside(address, self)

  @m_baseColors.GET
  def _getM_baseColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor> Q3DThemePrivate::m_baseColors' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DThemePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QColor> Q3DThemePrivate::m_baseColors
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate12m_baseColors',
    )
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @m_backgroundColor.GET
  def _getM_backgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_backgroundColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DThemePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_backgroundColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate17m_backgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_windowColor.GET
  def _getM_windowColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_windowColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Q3DThemePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_windowColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate13m_windowColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_textColor.GET
  def _getM_textColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_textColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Q3DThemePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_textColor
    address = self.uglySide.call('ritual_get_15Q3DThemePrivate11m_textColor')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_textBackgroundColor.GET
  def _getM_textBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_textBackgroundColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DThemePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_textBackgroundColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate21m_textBackgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_gridLineColor.GET
  def _getM_gridLineColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_gridLineColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DThemePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_gridLineColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate15m_gridLineColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_singleHighlightColor.GET
  def _getM_singleHighlightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_singleHighlightColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Q3DThemePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_singleHighlightColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate22m_singleHighlightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_multiHighlightColor.GET
  def _getM_multiHighlightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_multiHighlightColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DThemePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_multiHighlightColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate21m_multiHighlightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_lightColor.GET
  def _getM_lightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor Q3DThemePrivate::m_lightColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Q3DThemePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor Q3DThemePrivate::m_lightColor
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate12m_lightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_baseGradients.GET
  def _getM_baseGradients(self) -> QList[QLinearGradient]:
    """
    Reads Qt's data member 'QList<QLinearGradient>
    Q3DThemePrivate::m_baseGradients' in place: what it gives stands for the
    member itself, and a change made through it changes this Q3DThemePrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QLinearGradient>
    #      Q3DThemePrivate::m_baseGradients
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate15m_baseGradients',
    )
    from ..QtGui import QLinearGradient
    return QList[QLinearGradient]._cuteInside(address, self)

  @m_singleHighlightGradient.GET
  def _getM_singleHighlightGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    Q3DThemePrivate::m_singleHighlightGradient' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Q3DThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      Q3DThemePrivate::m_singleHighlightGradient
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate25m_singleHighlightGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_multiHighlightGradient.GET
  def _getM_multiHighlightGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    Q3DThemePrivate::m_multiHighlightGradient' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Q3DThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      Q3DThemePrivate::m_multiHighlightGradient
    address = self.uglySide.call(
        'ritual_get_15Q3DThemePrivate24m_multiHighlightGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_lightStrength.GET
  def _getM_lightStrength(self) -> float:
    """
    Reads Qt's data member 'float Q3DThemePrivate::m_lightStrength'.
    """
    #  reads the data member float Q3DThemePrivate::m_lightStrength
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate15m_lightStrength',
    )

  @m_ambientLightStrength.GET
  def _getM_ambientLightStrength(self) -> float:
    """
    Reads Qt's data member 'float Q3DThemePrivate::m_ambientLightStrength'.
    """
    #  reads the data member float Q3DThemePrivate::m_ambientLightStrength
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate22m_ambientLightStrength',
    )

  @m_highlightLightStrength.GET
  def _getM_highlightLightStrength(self) -> float:
    """
    Reads Qt's data member 'float Q3DThemePrivate::m_highlightLightStrength'.
    """
    #  reads the data member float Q3DThemePrivate::m_highlightLightStrength
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate24m_highlightLightStrength',
    )

  @m_labelBorders.GET
  def _getM_labelBorders(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemePrivate::m_labelBorders'.
    """
    #  reads the data member bool Q3DThemePrivate::m_labelBorders
    return self.uglySide.call('ritual_get_15Q3DThemePrivate14m_labelBorders')

  @m_colorStyle.GET
  def _getM_colorStyle(self) -> Q3DTheme.ColorStyle:
    """
    Reads Qt's data member 'Q3DTheme::ColorStyle
    Q3DThemePrivate::m_colorStyle'.
    """
    #  reads the data member Q3DTheme::ColorStyle
    #      Q3DThemePrivate::m_colorStyle
    return Q3DTheme.ColorStyle(self.uglySide.call(
        'ritual_get_15Q3DThemePrivate12m_colorStyle',
    ))

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont Q3DThemePrivate::m_font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Q3DThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont Q3DThemePrivate::m_font
    address = self.uglySide.call('ritual_get_15Q3DThemePrivate6m_font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_backgoundEnabled.GET
  def _getM_backgoundEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemePrivate::m_backgoundEnabled'.
    """
    #  reads the data member bool Q3DThemePrivate::m_backgoundEnabled
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate18m_backgoundEnabled',
    )

  @m_gridEnabled.GET
  def _getM_gridEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemePrivate::m_gridEnabled'.
    """
    #  reads the data member bool Q3DThemePrivate::m_gridEnabled
    return self.uglySide.call('ritual_get_15Q3DThemePrivate13m_gridEnabled')

  @m_labelBackground.GET
  def _getM_labelBackground(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemePrivate::m_labelBackground'.
    """
    #  reads the data member bool Q3DThemePrivate::m_labelBackground
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate17m_labelBackground',
    )

  @m_isDefaultTheme.GET
  def _getM_isDefaultTheme(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemePrivate::m_isDefaultTheme'.
    """
    #  reads the data member bool Q3DThemePrivate::m_isDefaultTheme
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate16m_isDefaultTheme',
    )

  @m_forcePredefinedType.GET
  def _getM_forcePredefinedType(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemePrivate::m_forcePredefinedType'.
    """
    #  reads the data member bool Q3DThemePrivate::m_forcePredefinedType
    return self.uglySide.call(
        'ritual_get_15Q3DThemePrivate21m_forcePredefinedType',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[Q3DTheme]:
    """
    Reads Qt's data member 'Q3DTheme * Q3DThemePrivate::q_ptr'.
    """
    #  reads the data member Q3DTheme * Q3DThemePrivate::q_ptr
    address = self.uglySide.call('ritual_get_15Q3DThemePrivate5q_ptr')
    return Q3DTheme._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Q3DThemePrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dthemeprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Q3DThemePrivate::metaObject() const
    address = self.uglySide.call('ritual_ZNK15Q3DThemePrivate10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_themeId.SET
  def _setM_themeId(self, value: Q3DTheme.Theme) -> None:
    """
    Writes Qt's data member 'Q3DTheme::Theme Q3DThemePrivate::m_themeId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Q3DTheme.Theme):
      raise TypeException('m_themeId', value, Q3DTheme.Theme)
    #  writes the data member Q3DTheme::Theme Q3DThemePrivate::m_themeId
    self.uglySide.call('ritual_set_15Q3DThemePrivate9m_themeId', value.value)

  @m_dirtyBits.SET
  def _setM_dirtyBits(self, value: Q3DThemeDirtyBitField) -> None:
    """
    Writes Qt's data member 'Q3DThemeDirtyBitField
    Q3DThemePrivate::m_dirtyBits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Q3DThemeDirtyBitField
    if not isinstance(value, Q3DThemeDirtyBitField):
      raise TypeException('m_dirtyBits', value, Q3DThemeDirtyBitField)
    #  writes the data member Q3DThemeDirtyBitField
    #      Q3DThemePrivate::m_dirtyBits
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate11m_dirtyBits', self._valueOf(value),
    )

  @m_baseColors.SET
  def _setM_baseColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor> Q3DThemePrivate::m_baseColors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('m_baseColors', value, QList[QColor])
    #  writes the data member QList<QColor> Q3DThemePrivate::m_baseColors
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate12m_baseColors', self._valueOf(value),
    )

  @m_backgroundColor.SET
  def _setM_backgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_backgroundColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_backgroundColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_backgroundColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate17m_backgroundColor',
        self._valueOf(value),
    )

  @m_windowColor.SET
  def _setM_windowColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_windowColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_windowColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_windowColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate13m_windowColor', self._valueOf(value),
    )

  @m_textColor.SET
  def _setM_textColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_textColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_textColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_textColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate11m_textColor', self._valueOf(value),
    )

  @m_textBackgroundColor.SET
  def _setM_textBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_textBackgroundColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_textBackgroundColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_textBackgroundColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate21m_textBackgroundColor',
        self._valueOf(value),
    )

  @m_gridLineColor.SET
  def _setM_gridLineColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_gridLineColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_gridLineColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_gridLineColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate15m_gridLineColor',
        self._valueOf(value),
    )

  @m_singleHighlightColor.SET
  def _setM_singleHighlightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_singleHighlightColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_singleHighlightColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_singleHighlightColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate22m_singleHighlightColor',
        self._valueOf(value),
    )

  @m_multiHighlightColor.SET
  def _setM_multiHighlightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_multiHighlightColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_multiHighlightColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_multiHighlightColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate21m_multiHighlightColor',
        self._valueOf(value),
    )

  @m_lightColor.SET
  def _setM_lightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor Q3DThemePrivate::m_lightColor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_lightColor', value, QColor)
    #  writes the data member QColor Q3DThemePrivate::m_lightColor
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate12m_lightColor', self._valueOf(value),
    )

  @m_baseGradients.SET
  def _setM_baseGradients(self, value: QList[QLinearGradient]) -> None:
    """
    Writes Qt's data member 'QList<QLinearGradient>
    Q3DThemePrivate::m_baseGradients'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if isinstance(value, (list, tuple)):
      value = QList[QLinearGradient](value)
    if not isinstance(value, QList[QLinearGradient]):
      raise TypeException('m_baseGradients', value, QList[QLinearGradient])
    #  writes the data member QList<QLinearGradient>
    #      Q3DThemePrivate::m_baseGradients
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate15m_baseGradients',
        self._valueOf(value),
    )

  @m_singleHighlightGradient.SET
  def _setM_singleHighlightGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    Q3DThemePrivate::m_singleHighlightGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException(
          'm_singleHighlightGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      Q3DThemePrivate::m_singleHighlightGradient
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate25m_singleHighlightGradient',
        self._valueOf(value),
    )

  @m_multiHighlightGradient.SET
  def _setM_multiHighlightGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    Q3DThemePrivate::m_multiHighlightGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException('m_multiHighlightGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      Q3DThemePrivate::m_multiHighlightGradient
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate24m_multiHighlightGradient',
        self._valueOf(value),
    )

  @m_lightStrength.SET
  def _setM_lightStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DThemePrivate::m_lightStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lightStrength', value, int, float)
    #  writes the data member float Q3DThemePrivate::m_lightStrength
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate15m_lightStrength', value,
    )

  @m_ambientLightStrength.SET
  def _setM_ambientLightStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float Q3DThemePrivate::m_ambientLightStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_ambientLightStrength', value, int, float)
    #  writes the data member float Q3DThemePrivate::m_ambientLightStrength
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate22m_ambientLightStrength', value,
    )

  @m_highlightLightStrength.SET
  def _setM_highlightLightStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Q3DThemePrivate::m_highlightLightStrength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_highlightLightStrength', value, int, float)
    #  writes the data member float Q3DThemePrivate::m_highlightLightStrength
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate24m_highlightLightStrength', value,
    )

  @m_labelBorders.SET
  def _setM_labelBorders(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemePrivate::m_labelBorders'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelBorders', value, bool)
    #  writes the data member bool Q3DThemePrivate::m_labelBorders
    self.uglySide.call('ritual_set_15Q3DThemePrivate14m_labelBorders', value)

  @m_colorStyle.SET
  def _setM_colorStyle(self, value: Q3DTheme.ColorStyle) -> None:
    """
    Writes Qt's data member 'Q3DTheme::ColorStyle
    Q3DThemePrivate::m_colorStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Q3DTheme.ColorStyle):
      raise TypeException('m_colorStyle', value, Q3DTheme.ColorStyle)
    #  writes the data member Q3DTheme::ColorStyle
    #      Q3DThemePrivate::m_colorStyle
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate12m_colorStyle', value.value,
    )

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont Q3DThemePrivate::m_font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont Q3DThemePrivate::m_font
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate6m_font', self._valueOf(value),
    )

  @m_backgoundEnabled.SET
  def _setM_backgoundEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemePrivate::m_backgoundEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_backgoundEnabled', value, bool)
    #  writes the data member bool Q3DThemePrivate::m_backgoundEnabled
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate18m_backgoundEnabled', value,
    )

  @m_gridEnabled.SET
  def _setM_gridEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemePrivate::m_gridEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridEnabled', value, bool)
    #  writes the data member bool Q3DThemePrivate::m_gridEnabled
    self.uglySide.call('ritual_set_15Q3DThemePrivate13m_gridEnabled', value)

  @m_labelBackground.SET
  def _setM_labelBackground(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemePrivate::m_labelBackground'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelBackground', value, bool)
    #  writes the data member bool Q3DThemePrivate::m_labelBackground
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate17m_labelBackground', value,
    )

  @m_isDefaultTheme.SET
  def _setM_isDefaultTheme(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemePrivate::m_isDefaultTheme'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDefaultTheme', value, bool)
    #  writes the data member bool Q3DThemePrivate::m_isDefaultTheme
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate16m_isDefaultTheme', value,
    )

  @m_forcePredefinedType.SET
  def _setM_forcePredefinedType(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemePrivate::m_forcePredefinedType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_forcePredefinedType', value, bool)
    #  writes the data member bool Q3DThemePrivate::m_forcePredefinedType
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate21m_forcePredefinedType', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: Q3DTheme) -> None:
    """
    Writes Qt's data member 'Q3DTheme * Q3DThemePrivate::q_ptr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Q3DTheme, NoneType)):
      raise TypeException('q_ptr', value, Q3DTheme, NoneType)
    #  writes the data member Q3DTheme * Q3DThemePrivate::q_ptr
    self.uglySide.call(
        'ritual_set_15Q3DThemePrivate5q_ptr', self._addressOf(value),
    )

  @overload(bool)
  def setDefaultTheme(self, isDefault: bool) -> None:
    """
    Calls Qt's 'void Q3DThemePrivate::setDefaultTheme(bool isDefault)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemeprivate.html#setDefaultTheme

    Parameters
    ----------

    isDefault : bool
      Passed on as it is.
    """
    #  void Q3DThemePrivate::setDefaultTheme(bool isDefault)
    self.uglySide.call(
        'ritual_ZN15Q3DThemePrivate15setDefaultThemeEb', isDefault,
    )

  @overload(bool)
  def setForcePredefinedType(self, enable: bool) -> None:
    """
    Calls Qt's 'void Q3DThemePrivate::setForcePredefinedType(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemeprivate.html#setForcePredefinedType

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void Q3DThemePrivate::setForcePredefinedType(bool enable)
    self.uglySide.call(
        'ritual_ZN15Q3DThemePrivate22setForcePredefinedTypeEb', enable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Q3DTheme)
  @overload(NoneType)
  def __init__(self, q: Optional[Q3DTheme]) -> None:
    """
    Notes what was given, for Qt's 'Q3DThemePrivate::Q3DThemePrivate(Q3DTheme
    *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemeprivate.html#Q3DThemePrivate

    Parameters
    ----------

    q : Optional[Q3DTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Q3DThemePrivate::Q3DThemePrivate(Q3DTheme *q)
    self._noteCreation(Q3DThemePrivate, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN15Q3DThemePrivateC1EP8Q3DTheme',
        self._addressOf(q),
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

  def resetDirtyBits(self) -> None:
    """
    Calls Qt's 'void Q3DThemePrivate::resetDirtyBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemeprivate.html#resetDirtyBits
    """
    #  void Q3DThemePrivate::resetDirtyBits()
    self.uglySide.call('ritual_ZN15Q3DThemePrivate14resetDirtyBitsEv')

  @overload(THIS)
  def sync(self, other: Q3DThemePrivate) -> bool:
    """
    Calls Qt's 'bool Q3DThemePrivate::sync(Q3DThemePrivate &other)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dthemeprivate.html#sync

    Parameters
    ----------

    other : Q3DThemePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Q3DThemePrivate::sync(Q3DThemePrivate &other)
    return self.uglySide.call(
        'ritual_ZN15Q3DThemePrivate4syncERS_', self._addressOf(other),
    )

  def isDefaultTheme(self) -> bool:
    """
    Calls Qt's 'bool Q3DThemePrivate::isDefaultTheme()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemeprivate.html#isDefaultTheme
    """
    #  bool Q3DThemePrivate::isDefaultTheme()
    return self.uglySide.call('ritual_ZN15Q3DThemePrivate14isDefaultThemeEv')

  def isForcePredefinedType(self) -> bool:
    """
    Calls Qt's 'bool Q3DThemePrivate::isForcePredefinedType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemeprivate.html#isForcePredefinedType
    """
    #  bool Q3DThemePrivate::isForcePredefinedType()
    return self.uglySide.call(
        'ritual_ZN15Q3DThemePrivate21isForcePredefinedTypeEv',
    )

  def needRender(self) -> None:
    """
    Calls Qt's 'void Q3DThemePrivate::needRender()'.

    Qt's own words: https://doc.qt.io/qt-6/q3dthemeprivate.html#needRender
    """
    #  void Q3DThemePrivate::needRender()
    self.uglySide.call('ritual_ZN15Q3DThemePrivate10needRenderEv')
