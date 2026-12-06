"""
QQStyleKitStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitstyle_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQStyleKitStyle to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QStringList
from . import QQStyleKitStyleAndThemeBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QFont, QPalette
  from . import QQStyleKitCustomTheme, QQStyleKitTheme
  from ..QtQml import QQmlComponent
  from ..QtQuick import QQuickPalette
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPalette = WAIT['QPalette']
  QQmlComponent = WAIT['QQmlComponent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQStyleKitStyle(QQStyleKitStyleAndThemeBase):
  """
  The cute side of Qt's QQStyleKitStyle: a plain Python object standing in
  front of one C++ QQStyleKitStyle.

  It is built on the cute 'QQStyleKitStyleAndThemeBase', as Qt's
  QQStyleKitStyle is built on Qt's QQStyleKitStyleAndThemeBase, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQStyleKitStyle that has a ritual and that Python
  can call so far, 34 names in all: 'metaObject', 'tr', 'palette',
  'fallbackStyle', 'setFallbackStyle', 'light', 'setLight', 'dark',
  'setDark', 'customThemes', 'availableThemeNames', 'customThemeNames',
  'setThemeName', 'themeName', 'theme', 'recreateTheme', 'loaded', 'current',
  'paletteForControlType', 'fontForControlType', 'paletteChanged',
  'fallbackStyleChanged', 'lightChanged', 'darkChanged', 'themeChanged',
  'themeNameChanged', 'availableThemeNamesChanged',
  'customThemeNamesChanged', 'componentComplete', 'parseThemes',
  'reapplyStyle', 'executeFallbackStyle', 'syncFromQPalette',
  'effectivePalette'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQStyleKitStyle that Python can read are
  attributes, 14 in all: 'm_completed', 'm_isUpdatingPalette',
  'm_hasVariations', 'm_light', 'm_dark', 'm_theme',
  'm_currentThemeComponent', 'm_paletteProxy', 'm_effectivePalette',
  'm_palette', 'm_themeName', 'm_effectiveThemeName',
  'm_availableThemeNames', 'm_customThemeNames'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQStyleKitStyle::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQStyleKitStyle::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QQStyleKitStyle::~QQStyleKitStyle()': the destructor: Python never
    removes a C++ QQStyleKitStyle.
  - Qt's 'writes the data member QPointer<QQmlComponent>
    QQStyleKitStyle::m_light': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QQmlComponent>
    QQStyleKitStyle::m_dark': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QQStyleKitTheme>
    QQStyleKitStyle::m_theme': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QQmlComponent>
    QQStyleKitStyle::m_currentThemeComponent': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickPalette>
    QQStyleKitStyle::m_palette': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  4 of the 42 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQStyleKitStyle is created at the first use, not by
    'QQStyleKitStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQStyleKitStyle.
  - Qt tells when it has removed the C++ QQStyleKitStyle. Every call on the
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
    Calls Qt's 'QString QQStyleKitStyle::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#tr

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
    #  QString QQStyleKitStyle::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtLabsStyleKit', 'ritual_ZN15QQStyleKitStyle2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def current() -> Optional[QQStyleKitStyle]:
    """
    Calls Qt's 'QQStyleKitStyle *QQStyleKitStyle::current()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#current

    Returns
    -------

    Optional[QQStyleKitStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitStyle *QQStyleKitStyle::current()
    address = Rituals.callFrom(
        'QtLabsStyleKit', 'ritual_ZN15QQStyleKitStyle7currentEv',
    )
    return QQStyleKitStyle._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQStyleKitStyle'
  #  The signals Qt declares in QQStyleKitStyle, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'paletteChanged', 'fallbackStyleChanged', 'lightChanged',
      'darkChanged', 'themeChanged', 'themeNameChanged',
      'availableThemeNamesChanged', 'customThemeNamesChanged',
  )

  #  What C++ makes a QQStyleKitStyle of, unasked, where a QQStyleKitStyle is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQStyleKitStyle is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQStyleKitStyle Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQStyleKitStyle'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQStyleKitStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_completed = Field()
  m_isUpdatingPalette = Field()
  m_hasVariations = Field()
  m_light = Field()
  m_dark = Field()
  m_theme = Field()
  m_currentThemeComponent = Field()
  m_paletteProxy = Field()
  m_effectivePalette = Field()
  m_palette = Field()
  m_themeName = Field()
  m_effectiveThemeName = Field()
  m_availableThemeNames = Field()
  m_customThemeNames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_completed.GET
  def _getM_completed(self) -> bool:
    """
    Reads Qt's data member 'bool QQStyleKitStyle::m_completed'.
    """
    #  reads the data member bool QQStyleKitStyle::m_completed
    return self.uglySide.call('ritual_get_15QQStyleKitStyle11m_completed')

  @m_isUpdatingPalette.GET
  def _getM_isUpdatingPalette(self) -> bool:
    """
    Reads Qt's data member 'bool QQStyleKitStyle::m_isUpdatingPalette'.
    """
    #  reads the data member bool QQStyleKitStyle::m_isUpdatingPalette
    return self.uglySide.call(
        'ritual_get_15QQStyleKitStyle19m_isUpdatingPalette',
    )

  @m_hasVariations.GET
  def _getM_hasVariations(self) -> bool:
    """
    Reads Qt's data member 'bool QQStyleKitStyle::m_hasVariations'.
    """
    #  reads the data member bool QQStyleKitStyle::m_hasVariations
    return self.uglySide.call(
        'ritual_get_15QQStyleKitStyle15m_hasVariations',
    )

  @m_light.GET
  def _getM_light(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QPointer<QQmlComponent>
    QQStyleKitStyle::m_light'.
    """
    #  reads the data member QPointer<QQmlComponent> QQStyleKitStyle::m_light
    address = self.uglySide.call('ritual_get_15QQStyleKitStyle7m_light')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_dark.GET
  def _getM_dark(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QPointer<QQmlComponent> QQStyleKitStyle::m_dark'.
    """
    #  reads the data member QPointer<QQmlComponent> QQStyleKitStyle::m_dark
    address = self.uglySide.call('ritual_get_15QQStyleKitStyle6m_dark')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_theme.GET
  def _getM_theme(self) -> Optional[QQStyleKitTheme]:
    """
    Reads Qt's data member 'QPointer<QQStyleKitTheme>
    QQStyleKitStyle::m_theme'.
    """
    #  reads the data member QPointer<QQStyleKitTheme>
    #      QQStyleKitStyle::m_theme
    address = self.uglySide.call('ritual_get_15QQStyleKitStyle7m_theme')
    from . import QQStyleKitTheme
    return QQStyleKitTheme._cuteAt(address)

  @m_currentThemeComponent.GET
  def _getM_currentThemeComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QPointer<QQmlComponent>
    QQStyleKitStyle::m_currentThemeComponent'.
    """
    #  reads the data member QPointer<QQmlComponent>
    #      QQStyleKitStyle::m_currentThemeComponent
    address = self.uglySide.call(
        'ritual_get_15QQStyleKitStyle23m_currentThemeComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_paletteProxy.GET
  def _getM_paletteProxy(self) -> Optional[QQuickPalette]:
    """
    Reads Qt's data member 'QQuickPalette * QQStyleKitStyle::m_paletteProxy'.
    """
    #  reads the data member QQuickPalette * QQStyleKitStyle::m_paletteProxy
    address = self.uglySide.call(
        'ritual_get_15QQStyleKitStyle14m_paletteProxy',
    )
    from ..QtQuick import QQuickPalette
    return QQuickPalette._cuteAt(address)

  @m_effectivePalette.GET
  def _getM_effectivePalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QQStyleKitStyle::m_effectivePalette' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQStyleKitStyle. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPalette QQStyleKitStyle::m_effectivePalette
    address = self.uglySide.call(
        'ritual_get_15QQStyleKitStyle18m_effectivePalette',
    )
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @m_palette.GET
  def _getM_palette(self) -> Optional[QQuickPalette]:
    """
    Reads Qt's data member 'QPointer<QQuickPalette>
    QQStyleKitStyle::m_palette'.
    """
    #  reads the data member QPointer<QQuickPalette>
    #      QQStyleKitStyle::m_palette
    address = self.uglySide.call('ritual_get_15QQStyleKitStyle9m_palette')
    from ..QtQuick import QQuickPalette
    return QQuickPalette._cuteAt(address)

  @m_themeName.GET
  def _getM_themeName(self) -> str:
    """
    Reads Qt's data member 'QString QQStyleKitStyle::m_themeName'.
    """
    #  reads the data member QString QQStyleKitStyle::m_themeName
    return self.uglySide.call('ritual_get_15QQStyleKitStyle11m_themeName')

  @m_effectiveThemeName.GET
  def _getM_effectiveThemeName(self) -> str:
    """
    Reads Qt's data member 'QString QQStyleKitStyle::m_effectiveThemeName'.
    """
    #  reads the data member QString QQStyleKitStyle::m_effectiveThemeName
    return self.uglySide.call(
        'ritual_get_15QQStyleKitStyle20m_effectiveThemeName',
    )

  @m_availableThemeNames.GET
  def _getM_availableThemeNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQStyleKitStyle::m_availableThemeNames' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQStyleKitStyle. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QQStyleKitStyle::m_availableThemeNames
    address = self.uglySide.call(
        'ritual_get_15QQStyleKitStyle21m_availableThemeNames',
    )
    return QStringList._cuteInside(address, self)

  @m_customThemeNames.GET
  def _getM_customThemeNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQStyleKitStyle::m_customThemeNames'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQStyleKitStyle. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList QQStyleKitStyle::m_customThemeNames
    address = self.uglySide.call(
        'ritual_get_15QQStyleKitStyle18m_customThemeNames',
    )
    return QStringList._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQStyleKitStyle::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQStyleKitStyle::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQStyleKitStyle10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def palette(self) -> Optional[QQuickPalette]:
    """
    Calls Qt's 'QQuickPalette *QQStyleKitStyle::palette() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#palette

    Returns
    -------

    Optional[QQuickPalette]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPalette *QQStyleKitStyle::palette() const
    address = self.uglySide.call('ritual_ZNK15QQStyleKitStyle7paletteEv')
    from ..QtQuick import QQuickPalette
    return QQuickPalette._cuteAt(address)

  def fallbackStyle(self) -> Optional[QQStyleKitStyle]:
    """
    Calls Qt's 'QQStyleKitStyle *QQStyleKitStyle::fallbackStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#fallbackStyle

    Returns
    -------

    Optional[QQStyleKitStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitStyle *QQStyleKitStyle::fallbackStyle() const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle13fallbackStyleEv',
    )
    return QQStyleKitStyle._cuteAt(address)

  def light(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQStyleKitStyle::light() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#light

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQStyleKitStyle::light() const
    address = self.uglySide.call('ritual_ZNK15QQStyleKitStyle5lightEv')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  def dark(self) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQStyleKitStyle::dark() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#dark

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQStyleKitStyle::dark() const
    address = self.uglySide.call('ritual_ZNK15QQStyleKitStyle4darkEv')
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  def customThemes(self) -> QList[QQStyleKitCustomTheme]:
    """
    Calls Qt's 'QList<QQStyleKitCustomTheme *>
    QQStyleKitStyle::customThemes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#customThemes

    Returns
    -------

    QList[QQStyleKitCustomTheme]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQStyleKitCustomTheme *> QQStyleKitStyle::customThemes() const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle12customThemesEv',
    )
    from . import QQStyleKitCustomTheme
    return QList[QQStyleKitCustomTheme]._cuteOwning(address)

  def availableThemeNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQStyleKitStyle::availableThemeNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#availableThemeNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQStyleKitStyle::availableThemeNames() const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle19availableThemeNamesEv',
    )
    return QStringList._cuteOwning(address)

  def customThemeNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQStyleKitStyle::customThemeNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#customThemeNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQStyleKitStyle::customThemeNames() const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle16customThemeNamesEv',
    )
    return QStringList._cuteOwning(address)

  def themeName(self) -> str:
    """
    Calls Qt's 'QString QQStyleKitStyle::themeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#themeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQStyleKitStyle::themeName() const
    return self.uglySide.call('ritual_ZNK15QQStyleKitStyle9themeNameEv')

  def theme(self) -> Optional[QQStyleKitTheme]:
    """
    Calls Qt's 'QQStyleKitTheme *QQStyleKitStyle::theme() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#theme

    Returns
    -------

    Optional[QQStyleKitTheme]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQStyleKitTheme *QQStyleKitStyle::theme() const
    address = self.uglySide.call('ritual_ZNK15QQStyleKitStyle5themeEv')
    from . import QQStyleKitTheme
    return QQStyleKitTheme._cuteAt(address)

  def loaded(self) -> bool:
    """
    Calls Qt's 'bool QQStyleKitStyle::loaded() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#loaded
    """
    #  bool QQStyleKitStyle::loaded() const
    return self.uglySide.call('ritual_ZNK15QQStyleKitStyle6loadedEv')

  @overload(int)
  def paletteForControlType(self, type: int) -> QPalette:
    """
    Calls Qt's 'QPalette
    QQStyleKitStyle::paletteForControlType(QQStyleKitExtendableControlType
    type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#paletteForControlType

    Parameters
    ----------

    type : int
      Passed on as it is.

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQStyleKitStyle::paletteForControlType(
    #      QQStyleKitExtendableControlType type) const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle21paletteForControlTypeEj', type,
    )
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  @overload(int)
  def fontForControlType(self, type: int) -> QFont:
    """
    Calls Qt's 'QFont
    QQStyleKitStyle::fontForControlType(QQStyleKitExtendableControlType type)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#fontForControlType

    Parameters
    ----------

    type : int
      Passed on as it is.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QQStyleKitStyle::fontForControlType(
    #      QQStyleKitExtendableControlType type) const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle18fontForControlTypeEj', type,
    )
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def effectivePalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQStyleKitStyle::effectivePalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#effectivePalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQStyleKitStyle::effectivePalette() const
    address = self.uglySide.call(
        'ritual_ZNK15QQStyleKitStyle16effectivePaletteEv',
    )
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_completed.SET
  def _setM_completed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQStyleKitStyle::m_completed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_completed', value, bool)
    #  writes the data member bool QQStyleKitStyle::m_completed
    self.uglySide.call('ritual_set_15QQStyleKitStyle11m_completed', value)

  @m_isUpdatingPalette.SET
  def _setM_isUpdatingPalette(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQStyleKitStyle::m_isUpdatingPalette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isUpdatingPalette', value, bool)
    #  writes the data member bool QQStyleKitStyle::m_isUpdatingPalette
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle19m_isUpdatingPalette', value,
    )

  @m_hasVariations.SET
  def _setM_hasVariations(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQStyleKitStyle::m_hasVariations'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasVariations', value, bool)
    #  writes the data member bool QQStyleKitStyle::m_hasVariations
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle15m_hasVariations', value,
    )

  @m_paletteProxy.SET
  def _setM_paletteProxy(self, value: QQuickPalette) -> None:
    """
    Writes Qt's data member 'QQuickPalette *
    QQStyleKitStyle::m_paletteProxy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickPalette
    if not isinstance(value, (QQuickPalette, NoneType)):
      raise TypeException('m_paletteProxy', value, QQuickPalette, NoneType)
    #  writes the data member QQuickPalette * QQStyleKitStyle::m_paletteProxy
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle14m_paletteProxy',
        self._addressOf(value),
    )

  @m_effectivePalette.SET
  def _setM_effectivePalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QQStyleKitStyle::m_effectivePalette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('m_effectivePalette', value, QPalette)
    #  writes the data member QPalette QQStyleKitStyle::m_effectivePalette
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle18m_effectivePalette',
        self._valueOf(value),
    )

  @m_themeName.SET
  def _setM_themeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQStyleKitStyle::m_themeName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_themeName', value, str)
    #  writes the data member QString QQStyleKitStyle::m_themeName
    self.uglySide.call('ritual_set_15QQStyleKitStyle11m_themeName', value)

  @m_effectiveThemeName.SET
  def _setM_effectiveThemeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQStyleKitStyle::m_effectiveThemeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_effectiveThemeName', value, str)
    #  writes the data member QString QQStyleKitStyle::m_effectiveThemeName
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle20m_effectiveThemeName', value,
    )

  @m_availableThemeNames.SET
  def _setM_availableThemeNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQStyleKitStyle::m_availableThemeNames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_availableThemeNames', value, QStringList)
    #  writes the data member QStringList
    #      QQStyleKitStyle::m_availableThemeNames
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle21m_availableThemeNames',
        self._valueOf(value),
    )

  @m_customThemeNames.SET
  def _setM_customThemeNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQStyleKitStyle::m_customThemeNames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_customThemeNames', value, QStringList)
    #  writes the data member QStringList QQStyleKitStyle::m_customThemeNames
    self.uglySide.call(
        'ritual_set_15QQStyleKitStyle18m_customThemeNames',
        self._valueOf(value),
    )

  @overload(THIS)
  @overload(NoneType)
  def setFallbackStyle(
      self,
      fallbackStyle: Optional[QQStyleKitStyle],
  ) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::setFallbackStyle(QQStyleKitStyle
    *fallbackStyle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#setFallbackStyle

    Parameters
    ----------

    fallbackStyle : Optional[QQStyleKitStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQStyleKitStyle::setFallbackStyle(QQStyleKitStyle *fallbackStyle)
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle16setFallbackStyleEPS_',
        self._addressOf(fallbackStyle),
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setLight(self, lightTheme: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::setLight(QQmlComponent *lightTheme)'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#setLight

    Parameters
    ----------

    lightTheme : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQStyleKitStyle::setLight(QQmlComponent *lightTheme)
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle8setLightEP13QQmlComponent',
        self._addressOf(lightTheme),
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def setDark(self, darkTheme: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::setDark(QQmlComponent *darkTheme)'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#setDark

    Parameters
    ----------

    darkTheme : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQStyleKitStyle::setDark(QQmlComponent *darkTheme)
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle7setDarkEP13QQmlComponent',
        self._addressOf(darkTheme),
    )

  @overload(str)
  def setThemeName(self, themeName: str) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::setThemeName(const QString
    &themeName)'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#setThemeName

    Parameters
    ----------

    themeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQStyleKitStyle::setThemeName(const QString &themeName)
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle12setThemeNameERK7QString', themeName,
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QQStyleKitStyle::QQStyleKitStyle(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#QQStyleKitStyle

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQStyleKitStyle::QQStyleKitStyle(QObject *parent)
    self._noteCreation(QQStyleKitStyle, lambda: Rituals.callFrom(
        'QtLabsStyleKit', 'ritual_ZN15QQStyleKitStyleC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def recreateTheme(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::recreateTheme()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#recreateTheme
    """
    #  void QQStyleKitStyle::recreateTheme()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle13recreateThemeEv')

  def paletteChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::paletteChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#paletteChanged
    """
    #  void QQStyleKitStyle::paletteChanged()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle14paletteChangedEv')

  def fallbackStyleChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::fallbackStyleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#fallbackStyleChanged
    """
    #  void QQStyleKitStyle::fallbackStyleChanged()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle20fallbackStyleChangedEv')

  def lightChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::lightChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#lightChanged
    """
    #  void QQStyleKitStyle::lightChanged()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle12lightChangedEv')

  def darkChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::darkChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#darkChanged
    """
    #  void QQStyleKitStyle::darkChanged()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle11darkChangedEv')

  def themeChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::themeChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#themeChanged
    """
    #  void QQStyleKitStyle::themeChanged()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle12themeChangedEv')

  def themeNameChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::themeNameChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#themeNameChanged
    """
    #  void QQStyleKitStyle::themeNameChanged()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle16themeNameChangedEv')

  def availableThemeNamesChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::availableThemeNamesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#availableThemeNamesChanged
    """
    #  void QQStyleKitStyle::availableThemeNamesChanged()
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle26availableThemeNamesChangedEv',
    )

  def customThemeNamesChanged(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::customThemeNamesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#customThemeNamesChanged
    """
    #  void QQStyleKitStyle::customThemeNamesChanged()
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle23customThemeNamesChangedEv',
    )

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#componentComplete
    """
    #  void QQStyleKitStyle::componentComplete()
    ritual = 'ritual_ZN15QQStyleKitStyle17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QQStyleKitStyle17componentCompleteEv'
    self.uglySide.call(ritual)

  def parseThemes(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::parseThemes()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#parseThemes
    """
    #  void QQStyleKitStyle::parseThemes()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle11parseThemesEv')

  def reapplyStyle(self) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::reapplyStyle()'.

    Qt's own words: https://doc.qt.io/qt-6/qqstylekitstyle.html#reapplyStyle
    """
    #  void QQStyleKitStyle::reapplyStyle()
    self.uglySide.call('ritual_ZN15QQStyleKitStyle12reapplyStyleEv')

  @overload()
  @overload(bool)
  def executeFallbackStyle(self, complete: bool = False) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::executeFallbackStyle(bool complete)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#executeFallbackStyle

    Parameters
    ----------

    complete : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQStyleKitStyle::executeFallbackStyle(bool complete)
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle20executeFallbackStyleEb', complete,
    )

  @overload(QPalette)
  def syncFromQPalette(self, palette: QPalette) -> None:
    """
    Calls Qt's 'void QQStyleKitStyle::syncFromQPalette(const QPalette
    &palette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqstylekitstyle.html#syncFromQPalette

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QQStyleKitStyle::syncFromQPalette(const QPalette &palette)
    self.uglySide.call(
        'ritual_ZN15QQStyleKitStyle16syncFromQPaletteERK8QPalette',
        self._valueOf(palette),
    )
