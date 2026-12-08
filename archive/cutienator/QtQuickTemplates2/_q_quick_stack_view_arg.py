"""
QQuickStackViewArg binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickstackview_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickStackViewArg to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl, QVariant
  from ..QtQml import QQmlComponent
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlComponent = WAIT['QQmlComponent']
  QQuickItem = WAIT['QQuickItem']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStackViewArg(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStackViewArg: a plain Python object standing in
  front of one C++ QQuickStackViewArg.

  C++ hands a QQuickStackViewArg around as a copy, so every C++
  QQuickStackViewArg behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickStackViewArg yet. It can be made from Python, in
  6 ways; see '__init__'. The data members of Qt's QQuickStackViewArg that
  Python can read are attributes, 4 in all: 'mItem', 'mComponent', 'mUrl',
  'mProperties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickStackViewArg::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQuickStackViewArg::~QQuickStackViewArg()': the destructor: Python
    removes its C++ QQuickStackViewArg by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 3 not a gap; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickStackViewArg is created at the first use, not by
    'QQuickStackViewArg(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStackViewArg back gives a copy the ritual made
    for Python, in a new cute QQuickStackViewArg.
  """

  #  The enums Qt writes inside QQuickStackViewArg, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickStackViewArg::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStackViewArg'

  #  What C++ makes a QQuickStackViewArg of, unasked, where a
  #  QQuickStackViewArg is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickStackViewArg is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem', 'QUrl', 'QQmlComponent',)

  #  Qt's '~QQuickStackViewArg()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickStackViewArg behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickStackViewArgD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStackViewArg, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mItem = Field()
  mComponent = Field()
  mUrl = Field()
  mProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mItem.GET
  def _getMItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickStackViewArg::mItem'.
    """
    #  reads the data member QQuickItem * QQuickStackViewArg::mItem
    address = self.uglySide.call('ritual_get_18QQuickStackViewArg5mItem')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @mComponent.GET
  def _getMComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * QQuickStackViewArg::mComponent'.
    """
    #  reads the data member QQmlComponent * QQuickStackViewArg::mComponent
    address = self.uglySide.call(
        'ritual_get_18QQuickStackViewArg10mComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @mUrl.GET
  def _getMUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickStackViewArg::mUrl' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickStackViewArg. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQuickStackViewArg::mUrl
    address = self.uglySide.call('ritual_get_18QQuickStackViewArg4mUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @mProperties.GET
  def _getMProperties(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap QQuickStackViewArg::mProperties' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStackViewArg. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantMap QQuickStackViewArg::mProperties
    address = self.uglySide.call(
        'ritual_get_18QQuickStackViewArg11mProperties',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mItem.SET
  def _setMItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickStackViewArg::mItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('mItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickStackViewArg::mItem
    self.uglySide.call(
        'ritual_set_18QQuickStackViewArg5mItem', self._addressOf(value),
    )

  @mComponent.SET
  def _setMComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * QQuickStackViewArg::mComponent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('mComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * QQuickStackViewArg::mComponent
    self.uglySide.call(
        'ritual_set_18QQuickStackViewArg10mComponent',
        self._addressOf(value),
    )

  @mUrl.SET
  def _setMUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickStackViewArg::mUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('mUrl', value, QUrl)
    #  writes the data member QUrl QQuickStackViewArg::mUrl
    self.uglySide.call(
        'ritual_set_18QQuickStackViewArg4mUrl', self._valueOf(value),
    )

  @mProperties.SET
  def _setMProperties(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap QQuickStackViewArg::mProperties'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('mProperties', value, QMap[str, QVariant])
    #  writes the data member QVariantMap QQuickStackViewArg::mProperties
    self.uglySide.call(
        'ritual_set_18QQuickStackViewArg11mProperties', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickStackViewArg:
    """
    Gives a new QQuickStackViewArg made by Qt's copy constructor: a C++
    QQuickStackViewArg of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickStackViewArg(self)

  def __deepcopy__(self, memo: dict) -> QQuickStackViewArg:
    """As '__copy__': C++ copies a QQuickStackViewArg whole."""
    return QQuickStackViewArg(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackViewArg::QQuickStackViewArg()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewarg.html#QQuickStackViewArg
    """
    #  QQuickStackViewArg::QQuickStackViewArg()
    self._noteCreation(QQuickStackViewArg, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickStackViewArgC1Ev',
    ))

  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QQuickItem]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackViewArg::QQuickStackViewArg(QQuickItem *item)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewarg.html#QQuickStackViewArg

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickStackViewArg::QQuickStackViewArg(QQuickItem *item)
    self._noteCreation(QQuickStackViewArg, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickStackViewArgC1EP10QQuickItem',
        self._addressOf(item),
    ))

  @overload(QUrl)
  def __init__(self, url: QUrl) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackViewArg::QQuickStackViewArg(const QUrl &url)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewarg.html#QQuickStackViewArg

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QQuickStackViewArg::QQuickStackViewArg(const QUrl &url)
    self._noteCreation(QQuickStackViewArg, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickStackViewArgC1ERK4QUrl',
        self._valueOf(url),
    ))

  @overload(QQmlComponent)
  def __init__(self, component: Optional[QQmlComponent]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackViewArg::QQuickStackViewArg(QQmlComponent *component)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewarg.html#QQuickStackViewArg

    Parameters
    ----------

    component : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickStackViewArg::QQuickStackViewArg(QQmlComponent *component)
    self._noteCreation(QQuickStackViewArg, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN18QQuickStackViewArgC1EP13QQmlComponent',
        self._addressOf(component),
    ))

  @overload(QMap[str, QVariant])
  def __init__(self, properties: QMap[str, QVariant]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackViewArg::QQuickStackViewArg(const QVariantMap &properties)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewarg.html#QQuickStackViewArg

    Parameters
    ----------

    properties : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  QQuickStackViewArg::QQuickStackViewArg(const QVariantMap &properties)
    self._noteCreation(QQuickStackViewArg, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN18QQuickStackViewArgC1ERK4QMapI7QString8QVariantE',
        self._valueOf(properties),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickStackViewArg) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackViewArg::QQuickStackViewArg(const QQuickStackViewArg
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstackviewarg.html#QQuickStackViewArg

    Parameters
    ----------

    other : QQuickStackViewArg
      Passed on as a value: Qt reads the C++ QQuickStackViewArg, which stays
      Python's own.
    """
    #  QQuickStackViewArg::QQuickStackViewArg(const QQuickStackViewArg
    #      &other)
    self._noteCreation(QQuickStackViewArg, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN18QQuickStackViewArgC1ERKS_',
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


#  Qt's 'QList<QQuickStackViewArg>': the list of QQuickStackViewArg, which
#  'QList[QQuickStackViewArg]' gives. It is made here, so that there is one
#  as soon as there can be a QQuickStackViewArg.
QList.createSpecialization(
    QQuickStackViewArg, 'value',
    make='ritual_list_make_QQuickStackViewArg',
    add='ritual_list_add_QQuickStackViewArg',
    size='ritual_list_size_QQuickStackViewArg',
    at='ritual_list_at_QQuickStackViewArg',
    drop='ritual_list_drop_QQuickStackViewArg',
)
