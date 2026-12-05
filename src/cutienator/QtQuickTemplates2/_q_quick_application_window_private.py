"""
QQuickApplicationWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickapplicationwindow_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickApplicationWindowPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickWindowQmlImplPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QRectF
  from ..QtGui import QFont, QPalette
  from ..QtQuick import QQuickGeometryChange, QQuickItem
  from . import QQuickApplicationWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QObject = WAIT['QObject']
  QPalette = WAIT['QPalette']
  QQuickApplicationWindow = WAIT['QQuickApplicationWindow']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickApplicationWindowPrivate(QQuickWindowQmlImplPrivate):
  """
  The cute side of Qt's QQuickApplicationWindowPrivate: a plain Python object
  standing in front of one C++ QQuickApplicationWindowPrivate.

  It is built on the cute 'QQuickWindowQmlImplPrivate', as Qt's
  QQuickApplicationWindowPrivate is built on Qt's QQuickWindowQmlImplPrivate,
  and has everything that class has. Qt's QQuickApplicationWindowPrivate is
  built on Qt's QSafeQuickItemChangeListener<QQuickApplicationWindowPrivate>
  as well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickApplicationWindowPrivate that has a ritual and
  that Python can call so far, 19 names in all: 'q_func', 'get',
  'updateHasBackgroundFlags', 'relayout', 'itemGeometryChanged',
  'itemVisibilityChanged', 'itemImplicitWidthChanged',
  'itemImplicitHeightChanged', 'windowPalette', 'updateFont',
  'setFont_helper', 'resolveFont', '_q_updateActiveFocus',
  'setActiveFocusControl', 'contentData_append', 'cancelBackground',
  'executeBackground', 'defaultPalette', 'updateChildrenPalettes'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickApplicationWindowPrivate that Python can read are attributes, 10 in
  all: 'control', 'menuBar', 'header', 'footer', 'font', 'locale',
  'activeFocusControl', 'insideRelayout', 'hasBackgroundWidth',
  'hasBackgroundHeight'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickApplicationWindow
    *QQuickApplicationWindowPrivate::q_func() const': takes in Python what
    'QQuickApplicationWindow *QQuickApplicationWindowPrivate::q_func()'
    takes.
  - Qt's 'QQmlListProperty<QObject>
    QQuickApplicationWindowPrivate::contentData()': gives a type Python has
    no way to take yet.

  What to expect
  --------------

  - The C++ QQuickApplicationWindowPrivate is created at the first use, not
    by 'QQuickApplicationWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickApplicationWindowPrivate.
  - Each name of Qt's QQuickApplicationWindowPrivate that has no cute
    function yet, 'contentData', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickApplicationWindow)
  @overload(NoneType)
  def get(
      window: Optional[QQuickApplicationWindow],
  ) -> Optional[QQuickApplicationWindowPrivate]:
    """
    Calls Qt's 'QQuickApplicationWindowPrivate
    *QQuickApplicationWindowPrivate::get(QQuickApplicationWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#get

    Parameters
    ----------

    window : Optional[QQuickApplicationWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickApplicationWindowPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickApplicationWindowPrivate
    #      *QQuickApplicationWindowPrivate::get(QQuickApplicationWindow
    #      *window)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN30QQuickApplicationWindowPrivate3getEP23QQuickApplication'
        'Window',
        CuteMixin._addressOf(window),
    )
    return QQuickApplicationWindowPrivate._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def contentData_append(
      prop: Optional[int],
      obj: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::contentData_append(
    QQmlListProperty<QObject> *prop, QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickApplicationWindowPrivate::contentData_append(
    #      QQmlListProperty<QObject> *prop, QObject *obj)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN30QQuickApplicationWindowPrivate18contentData_appendEP16Q'
        'QmlListPropertyI7QObjectEPS1_',
        prop, CuteMixin._addressOf(obj, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickApplicationWindowPrivate'

  #  A C++ QQuickApplicationWindowPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickApplicationWindowPrivate'

  #  The functions Qt calls itself that QQuickApplicationWindowPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN30QQuickApplicationWindowPrivate19itemGeometryChangedEP10QQu'
           'ickItem20QQuickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'itemVisibilityChanged': (
          ('_ZN30QQuickApplicationWindowPrivate21itemVisibilityChangedEP10Q'
           'QuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemImplicitWidthChanged': (
          ('_ZN30QQuickApplicationWindowPrivate24itemImplicitWidthChangedEP'
           '10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'itemImplicitHeightChanged': (
          ('_ZN30QQuickApplicationWindowPrivate25itemImplicitHeightChangedE'
           'P10QQuickItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'defaultPalette': (
          ('_ZNK30QQuickApplicationWindowPrivate14defaultPaletteEv',
           ('address', 'value', 'QtGui:QPalette'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickApplicationWindowPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  control = Field()
  menuBar = Field()
  header = Field()
  footer = Field()
  font = Field()
  locale = Field()
  activeFocusControl = Field()
  insideRelayout = Field()
  hasBackgroundWidth = Field()
  hasBackgroundHeight = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.GET
  def _getControl(self) -> Optional[QQuickControl]:
    """
    Reads Qt's data member 'QQuickControl *
    QQuickApplicationWindowPrivate::control'.
    """
    #  reads the data member QQuickControl *
    #      QQuickApplicationWindowPrivate::control
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate7control',
    )
    from . import QQuickControl
    return QQuickControl._cuteAt(address)

  @menuBar.GET
  def _getMenuBar(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::menuBar'.
    """
    #  reads the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::menuBar
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate7menuBar',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @header.GET
  def _getHeader(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::header'.
    """
    #  reads the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::header
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate6header',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @footer.GET
  def _getFooter(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::footer'.
    """
    #  reads the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::footer
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate6footer',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickApplicationWindowPrivate::font' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickApplicationWindowPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QFont QQuickApplicationWindowPrivate::font
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate4font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QQuickApplicationWindowPrivate::locale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickApplicationWindowPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QLocale QQuickApplicationWindowPrivate::locale
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate6locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @activeFocusControl.GET
  def _getActiveFocusControl(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::activeFocusControl'.
    """
    #  reads the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::activeFocusControl
    address = self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate18activeFocusControl',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @insideRelayout.GET
  def _getInsideRelayout(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickApplicationWindowPrivate::insideRelayout'.
    """
    #  reads the data member bool
    #      QQuickApplicationWindowPrivate::insideRelayout
    return self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate14insideRelayout',
    )

  @hasBackgroundWidth.GET
  def _getHasBackgroundWidth(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickApplicationWindowPrivate::hasBackgroundWidth'.
    """
    #  reads the data member bool
    #      QQuickApplicationWindowPrivate::hasBackgroundWidth
    return self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate18hasBackgroundWidth',
    )

  @hasBackgroundHeight.GET
  def _getHasBackgroundHeight(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickApplicationWindowPrivate::hasBackgroundHeight'.
    """
    #  reads the data member bool
    #      QQuickApplicationWindowPrivate::hasBackgroundHeight
    return self.uglySide.call(
        'ritual_get_30QQuickApplicationWindowPrivate19hasBackgroundHeight',
    )

  def windowPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickApplicationWindowPrivate::windowPalette()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#windowPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickApplicationWindowPrivate::windowPalette() const
    ritual = 'ritual_ZNK30QQuickApplicationWindowPrivate13windowPaletteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QQuickApplicationWindowPrivate13windowPaletteEv')
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickApplicationWindowPrivate::defaultPalette()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickApplicationWindowPrivate::defaultPalette() const
    ritual = 'ritual_ZNK30QQuickApplicationWindowPrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK30QQuickApplicationWindowPrivate14defaultPaletteEv')
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.SET
  def _setControl(self, value: QQuickControl) -> None:
    """
    Writes Qt's data member 'QQuickControl *
    QQuickApplicationWindowPrivate::control'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickControl
    if not isinstance(value, (QQuickControl, NoneType)):
      raise TypeException('control', value, QQuickControl, NoneType)
    #  writes the data member QQuickControl *
    #      QQuickApplicationWindowPrivate::control
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate7control',
        self._addressOf(value),
    )

  @menuBar.SET
  def _setMenuBar(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::menuBar'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('menuBar', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::menuBar
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate7menuBar',
        self._addressOf(value),
    )

  @header.SET
  def _setHeader(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::header'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('header', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::header
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate6header',
        self._addressOf(value),
    )

  @footer.SET
  def _setFooter(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::footer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('footer', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::footer
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate6footer',
        self._addressOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickApplicationWindowPrivate::font'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQuickApplicationWindowPrivate::font
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate4font',
        self._valueOf(value),
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QQuickApplicationWindowPrivate::locale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QQuickApplicationWindowPrivate::locale
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate6locale',
        self._valueOf(value),
    )

  @activeFocusControl.SET
  def _setActiveFocusControl(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickApplicationWindowPrivate::activeFocusControl'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('activeFocusControl', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickApplicationWindowPrivate::activeFocusControl
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate18activeFocusControl',
        self._addressOf(value),
    )

  @insideRelayout.SET
  def _setInsideRelayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickApplicationWindowPrivate::insideRelayout'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideRelayout', value, bool)
    #  writes the data member bool
    #      QQuickApplicationWindowPrivate::insideRelayout
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate14insideRelayout', value,
    )

  @hasBackgroundWidth.SET
  def _setHasBackgroundWidth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickApplicationWindowPrivate::hasBackgroundWidth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasBackgroundWidth', value, bool)
    #  writes the data member bool
    #      QQuickApplicationWindowPrivate::hasBackgroundWidth
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate18hasBackgroundWidth',
        value,
    )

  @hasBackgroundHeight.SET
  def _setHasBackgroundHeight(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickApplicationWindowPrivate::hasBackgroundHeight'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasBackgroundHeight', value, bool)
    #  writes the data member bool
    #      QQuickApplicationWindowPrivate::hasBackgroundHeight
    self.uglySide.call(
        'ritual_set_30QQuickApplicationWindowPrivate19hasBackgroundHeight',
        value,
    )

  @overload(QFont)
  def setFont_helper(self, f: QFont) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::setFont_helper(const
    QFont &f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#setFont_helper

    Parameters
    ----------

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickApplicationWindowPrivate::setFont_helper(const QFont &f)
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate14setFont_helperERK5QFont',
        self._valueOf(f),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setActiveFocusControl(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::setActiveFocusControl(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickApplicationWindowPrivate::setActiveFocusControl(QQuickItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate21setActiveFocusControlEP'
        '10QQuickItem',
        self._addressOf(item),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickApplicationWindowPrivate::QQuickApplicationWindowPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html
    """
    #  QQuickApplicationWindowPrivate::QQuickApplicationWindowPrivate()
    self._noteCreation(
        QQuickApplicationWindowPrivate, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN30QQuickApplicationWindowPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickApplicationWindow]:
    """
    Calls Qt's 'QQuickApplicationWindow
    *QQuickApplicationWindowPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#q_func

    Returns
    -------

    Optional[QQuickApplicationWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickApplicationWindow *QQuickApplicationWindowPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate6q_funcEv',
    )
    from . import QQuickApplicationWindow
    return QQuickApplicationWindow._cuteAt(address)

  def updateHasBackgroundFlags(self) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::updateHasBackgroundFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html
    """
    #  void QQuickApplicationWindowPrivate::updateHasBackgroundFlags()
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate24updateHasBackgroundFlag'
        'sEv',
    )

  def relayout(self) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::relayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#relayout
    """
    #  void QQuickApplicationWindowPrivate::relayout()
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate8relayoutEv',
    )

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      diff: QRectF,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::itemGeometryChanged(QQuickItem *item,
    QQuickGeometryChange change, const QRectF &diff)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    diff : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickApplicationWindowPrivate::itemGeometryChanged(QQuickItem
    #      *item, QQuickGeometryChange change, const QRectF &diff)
    ritual = (
        'ritual_ZN30QQuickApplicationWindowPrivate19itemGeometryChangedEP10'
        'QQuickItem20QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuickApplicationWindowPrivate19itemGeometryChang'
          'edEP10QQuickItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change), self._valueOf(diff),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemVisibilityChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::itemVisibilityChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickApplicationWindowPrivate::itemVisibilityChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN30QQuickApplicationWindowPrivate21itemVisibilityChangedEP'
        '10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuickApplicationWindowPrivate21itemVisibilityCha'
          'ngedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::itemImplicitWidthChanged(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickApplicationWindowPrivate::itemImplicitWidthChanged(
    #      QQuickItem *item)
    ritual = (
        'ritual_ZN30QQuickApplicationWindowPrivate24itemImplicitWidthChange'
        'dEP10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuickApplicationWindowPrivate24itemImplicitWidth'
          'ChangedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::itemImplicitHeightChanged(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickApplicationWindowPrivate::itemImplicitHeightChanged(
    #      QQuickItem *item)
    ritual = (
        'ritual_ZN30QQuickApplicationWindowPrivate25itemImplicitHeightChang'
        'edEP10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuickApplicationWindowPrivate25itemImplicitHeigh'
          'tChangedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QFont)
  def updateFont(self, f: QFont) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::updateFont(const QFont
    &f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#updateFont

    Parameters
    ----------

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QQuickApplicationWindowPrivate::updateFont(const QFont &f)
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate10updateFontERK5QFont',
        self._valueOf(f),
    )

  def resolveFont(self) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::resolveFont()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html#resolveFont
    """
    #  void QQuickApplicationWindowPrivate::resolveFont()
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate11resolveFontEv',
    )

  def _q_updateActiveFocus(self) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::_q_updateActiveFocus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html
    """
    #  void QQuickApplicationWindowPrivate::_q_updateActiveFocus()
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate20_q_updateActiveFocusEv',
    )

  def cancelBackground(self) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::cancelBackground()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html
    """
    #  void QQuickApplicationWindowPrivate::cancelBackground()
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate16cancelBackgroundEv',
    )

  @overload()
  @overload(bool)
  def executeBackground(self, complete: bool = False) -> None:
    """
    Calls Qt's 'void QQuickApplicationWindowPrivate::executeBackground(bool
    complete)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    complete : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickApplicationWindowPrivate::executeBackground(bool complete)
    self.uglySide.call(
        'ritual_ZN30QQuickApplicationWindowPrivate17executeBackgroundEb',
        complete,
    )

  @overload(QPalette)
  def updateChildrenPalettes(self, parentPalette: QPalette) -> None:
    """
    Calls Qt's 'void
    QQuickApplicationWindowPrivate::updateChildrenPalettes(const QPalette
    &parentPalette)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickapplicationwindowprivate.html

    Parameters
    ----------

    parentPalette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  void QQuickApplicationWindowPrivate::updateChildrenPalettes(const
    #      QPalette &parentPalette)
    ritual = (
        'ritual_ZN30QQuickApplicationWindowPrivate22updateChildrenPalettesE'
        'RK8QPalette')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QQuickApplicationWindowPrivate22updateChildrenPal'
          'ettesERK8QPalette')
    self.uglySide.call(ritual, self._valueOf(parentPalette))

  @staticmethod
  def contentData(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject>
    QQuickApplicationWindowPrivate::contentData()': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickApplicationWindowPrivate.contentData' has no cute function "
        "yet. Qt's 'QQmlListProperty<QObject> "
        "QQuickApplicationWindowPrivate::contentData()': gives a type "
        "Python has no way to take yet.")
