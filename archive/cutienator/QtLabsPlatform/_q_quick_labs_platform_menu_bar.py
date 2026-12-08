"""
QQuickLabsPlatformMenuBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformmenubar_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLabsPlatformMenuBar to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickLabsPlatformMenu
  from ..QtCore import QMetaObject, QObject
  from ..QtGui import QPlatformMenuBar, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickLabsPlatformMenu = WAIT['QQuickLabsPlatformMenu']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLabsPlatformMenuBar(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLabsPlatformMenuBar: a plain Python object
  standing in front of one C++ QQuickLabsPlatformMenuBar.

  What exists
  -----------

  Every function of Qt's QQuickLabsPlatformMenuBar that has a ritual and that
  Python can call so far, 16 names in all: 'metaObject', 'handle', 'window',
  'addMenu', 'removeMenu', 'clear', 'menusChanged', 'windowChanged',
  'classBegin', 'componentComplete', 'findWindow', 'data_count', 'data_at',
  'data_clear', 'menus_count', 'menus_at'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QQuickLabsPlatformMenuBar that Python can read are
  attributes, 5 in all: 'm_complete', 'm_window', 'm_data', 'm_menus',
  'm_handle'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickLabsPlatformMenuBar::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickLabsPlatformMenuBar::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickLabsPlatformMenuBar::~QQuickLabsPlatformMenuBar()': the
    destructor: Python never removes a C++ QQuickLabsPlatformMenuBar.

  What has no ritual
  ------------------

  11 of the 30 functions Qt declares: 5 leans on 'QQuickLabsPlatformMenu; 3
  leans on 'QQuickLabsPlatformMenuBar; 2 not a gap; 1 the compiler refuses
  its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QQuickLabsPlatformMenuBar is created at the first use, not by
    'QQuickLabsPlatformMenuBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLabsPlatformMenuBar.
  - Qt tells when it has removed the C++ QQuickLabsPlatformMenuBar. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickLabsPlatformMenuBar that has no cute function
    yet, '__init__', 'data', 'data_append', 'insertMenu', 'menus',
    'menus_append', 'menus_clear', 'setWindow', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickLabsPlatformMenuBar::data_count(QQmlListProperty<QObject>
    *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#data_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QQuickLabsPlatformMenuBar::data_count(QQmlListProperty<QObject>
    #      *property)
    return Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN25QQuickLabsPlatformMenuBar10data_countEP16QQmlListProper'
        'tyI7QObjectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def data_at(property: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickLabsPlatformMenuBar::data_at(QQmlListProperty<QObject> *property,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#data_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickLabsPlatformMenuBar::data_at(QQmlListProperty<QObject>
    #      *property, qsizetype index)
    address = Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN25QQuickLabsPlatformMenuBar7data_atEP16QQmlListPropertyI7'
        'QObjectEx',
        property, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenuBar::data_clear(QQmlListProperty<QObject>
    *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#data_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickLabsPlatformMenuBar::data_clear(QQmlListProperty<QObject>
    #      *property)
    Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN25QQuickLabsPlatformMenuBar10data_clearEP16QQmlListProper'
        'tyI7QObjectE',
        property,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def menus_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuickLabsPlatformMenuBar::menus_count(
    QQmlListProperty<QQuickLabsPlatformMenu> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#menus_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickLabsPlatformMenu>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickLabsPlatformMenuBar::menus_count(
    #      QQmlListProperty<QQuickLabsPlatformMenu> *property)
    return Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN25QQuickLabsPlatformMenuBar11menus_countEP16QQmlListPrope'
        'rtyI22QQuickLabsPlatformMenuE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def menus_at(
      property: Optional[int],
      index: int,
  ) -> Optional[QQuickLabsPlatformMenu]:
    """
    Calls Qt's 'QQuickLabsPlatformMenu *QQuickLabsPlatformMenuBar::menus_at(
    QQmlListProperty<QQuickLabsPlatformMenu> *property, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#menus_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickLabsPlatformMenu>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickLabsPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenu *QQuickLabsPlatformMenuBar::menus_at(
    #      QQmlListProperty<QQuickLabsPlatformMenu> *property, qsizetype
    #      index)
    address = Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN25QQuickLabsPlatformMenuBar8menus_atEP16QQmlListPropertyI'
        '22QQuickLabsPlatformMenuEx',
        property, index,
    )
    from . import QQuickLabsPlatformMenu
    return QQuickLabsPlatformMenu._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLabsPlatformMenuBar'
  #  The signals Qt declares in QQuickLabsPlatformMenuBar, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('menusChanged', 'windowChanged')

  #  A C++ QQuickLabsPlatformMenuBar Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLabsPlatformMenuBar'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLabsPlatformMenuBar, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_complete = Field()
  m_window = Field()
  m_data = Field()
  m_menus = Field()
  m_handle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuBar::m_complete'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuBar::m_complete
    return self.uglySide.call(
        'ritual_get_25QQuickLabsPlatformMenuBar10m_complete',
    )

  @m_window.GET
  def _getM_window(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QQuickLabsPlatformMenuBar::m_window'.
    """
    #  reads the data member QWindow * QQuickLabsPlatformMenuBar::m_window
    address = self.uglySide.call(
        'ritual_get_25QQuickLabsPlatformMenuBar8m_window',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  @m_data.GET
  def _getM_data(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickLabsPlatformMenuBar::m_data' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickLabsPlatformMenuBar. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickLabsPlatformMenuBar::m_data
    address = self.uglySide.call(
        'ritual_get_25QQuickLabsPlatformMenuBar6m_data',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @m_menus.GET
  def _getM_menus(self) -> QList[QQuickLabsPlatformMenu]:
    """
    Reads Qt's data member 'QList<QQuickLabsPlatformMenu *>
    QQuickLabsPlatformMenuBar::m_menus' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickLabsPlatformMenuBar. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickLabsPlatformMenu *>
    #      QQuickLabsPlatformMenuBar::m_menus
    address = self.uglySide.call(
        'ritual_get_25QQuickLabsPlatformMenuBar7m_menus',
    )
    from . import QQuickLabsPlatformMenu
    return QList[QQuickLabsPlatformMenu]._cuteInside(address, self)

  @m_handle.GET
  def _getM_handle(self) -> Optional[QPlatformMenuBar]:
    """
    Reads Qt's data member 'QPlatformMenuBar *
    QQuickLabsPlatformMenuBar::m_handle'.
    """
    #  reads the data member QPlatformMenuBar *
    #      QQuickLabsPlatformMenuBar::m_handle
    address = self.uglySide.call(
        'ritual_get_25QQuickLabsPlatformMenuBar8m_handle',
    )
    from ..QtGui import QPlatformMenuBar
    return QPlatformMenuBar._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickLabsPlatformMenuBar::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLabsPlatformMenuBar::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickLabsPlatformMenuBar10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def handle(self) -> Optional[QPlatformMenuBar]:
    """
    Calls Qt's 'QPlatformMenuBar *QQuickLabsPlatformMenuBar::handle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#handle

    Returns
    -------

    Optional[QPlatformMenuBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenuBar *QQuickLabsPlatformMenuBar::handle() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickLabsPlatformMenuBar6handleEv',
    )
    from ..QtGui import QPlatformMenuBar
    return QPlatformMenuBar._cuteAt(address)

  def window(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickLabsPlatformMenuBar::window() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#window

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickLabsPlatformMenuBar::window() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickLabsPlatformMenuBar6windowEv',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  def findWindow(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickLabsPlatformMenuBar::findWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#findWindow

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickLabsPlatformMenuBar::findWindow() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickLabsPlatformMenuBar10findWindowEv',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuBar::m_complete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuBar::m_complete
    self.uglySide.call(
        'ritual_set_25QQuickLabsPlatformMenuBar10m_complete', value,
    )

  @m_window.SET
  def _setM_window(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QQuickLabsPlatformMenuBar::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('m_window', value, QWindow, NoneType)
    #  writes the data member QWindow * QQuickLabsPlatformMenuBar::m_window
    self.uglySide.call(
        'ritual_set_25QQuickLabsPlatformMenuBar8m_window',
        self._addressOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickLabsPlatformMenuBar::m_data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_data', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickLabsPlatformMenuBar::m_data
    self.uglySide.call(
        'ritual_set_25QQuickLabsPlatformMenuBar6m_data',
        self._valueOf(value),
    )

  @m_menus.SET
  def _setM_menus(self, value: QList[QQuickLabsPlatformMenu]) -> None:
    """
    Writes Qt's data member 'QList<QQuickLabsPlatformMenu *>
    QQuickLabsPlatformMenuBar::m_menus'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenu
    if isinstance(value, (list, tuple)):
      value = QList[QQuickLabsPlatformMenu](value)
    if not isinstance(value, QList[QQuickLabsPlatformMenu]):
      raise TypeException('m_menus', value, QList[QQuickLabsPlatformMenu])
    #  writes the data member QList<QQuickLabsPlatformMenu *>
    #      QQuickLabsPlatformMenuBar::m_menus
    self.uglySide.call(
        'ritual_set_25QQuickLabsPlatformMenuBar7m_menus',
        self._valueOf(value),
    )

  @m_handle.SET
  def _setM_handle(self, value: QPlatformMenuBar) -> None:
    """
    Writes Qt's data member 'QPlatformMenuBar *
    QQuickLabsPlatformMenuBar::m_handle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPlatformMenuBar
    if not isinstance(value, (QPlatformMenuBar, NoneType)):
      raise TypeException('m_handle', value, QPlatformMenuBar, NoneType)
    #  writes the data member QPlatformMenuBar *
    #      QQuickLabsPlatformMenuBar::m_handle
    self.uglySide.call(
        'ritual_set_25QQuickLabsPlatformMenuBar8m_handle',
        self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickLabsPlatformMenuBar::QQuickLabsPlatformMenuBar(QObject
    *parent)': leans on
    'QQuickLabsPlatformMenuBar::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.__init__' has no cute function yet. "
        "Qt's 'QQuickLabsPlatformMenuBar::QQuickLabsPlatformMenuBar(QObject "
        "*parent)': leans on "
        "'QQuickLabsPlatformMenuBar::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QQuickLabsPlatformMenu)
  @overload(NoneType)
  def addMenu(self, menu: Optional[QQuickLabsPlatformMenu]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenuBar::addMenu(QQuickLabsPlatformMenu *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#addMenu

    Parameters
    ----------

    menu : Optional[QQuickLabsPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenuBar::addMenu(QQuickLabsPlatformMenu *menu)
    self.uglySide.call(
        'ritual_ZN25QQuickLabsPlatformMenuBar7addMenuEP22QQuickLabsPlatform'
        'Menu',
        self._addressOf(menu),
    )

  @overload(QQuickLabsPlatformMenu)
  @overload(NoneType)
  def removeMenu(self, menu: Optional[QQuickLabsPlatformMenu]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenuBar::removeMenu(QQuickLabsPlatformMenu *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#removeMenu

    Parameters
    ----------

    menu : Optional[QQuickLabsPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenuBar::removeMenu(QQuickLabsPlatformMenu
    #      *menu)
    self.uglySide.call(
        'ritual_ZN25QQuickLabsPlatformMenuBar10removeMenuEP22QQuickLabsPlat'
        'formMenu',
        self._addressOf(menu),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuBar::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#clear
    """
    #  void QQuickLabsPlatformMenuBar::clear()
    self.uglySide.call('ritual_ZN25QQuickLabsPlatformMenuBar5clearEv')

  def menusChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuBar::menusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#menusChanged
    """
    #  void QQuickLabsPlatformMenuBar::menusChanged()
    self.uglySide.call(
        'ritual_ZN25QQuickLabsPlatformMenuBar12menusChangedEv',
    )

  def windowChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuBar::windowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#windowChanged
    """
    #  void QQuickLabsPlatformMenuBar::windowChanged()
    self.uglySide.call(
        'ritual_ZN25QQuickLabsPlatformMenuBar13windowChangedEv',
    )

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuBar::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#classBegin
    """
    #  void QQuickLabsPlatformMenuBar::classBegin()
    ritual = 'ritual_ZN25QQuickLabsPlatformMenuBar10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QQuickLabsPlatformMenuBar10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuBar::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenubar.html#componentComplete
    """
    #  void QQuickLabsPlatformMenuBar::componentComplete()
    self.uglySide.call(
        'ritual_ZN25QQuickLabsPlatformMenuBar17componentCompleteEv',
    )

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickLabsPlatformMenuBar::data()': leans
    on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickLabsPlatformMenuBar::data()': "
        "leans on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def data_append(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickLabsPlatformMenuBar::data_append(QQmlListProperty<QObject>
    *property, QObject *object)': leans on
    'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.data_append' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuBar::data_append(QQmlListProperty<QObject> "
        "*property, QObject *object)': leans on "
        "'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def insertMenu(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuBar::insertMenu(int index,
    QQuickLabsPlatformMenu *menu)': the compiler refuses its ritual as it
    would be written here: redefinition of 'index' with a different type:
    'const int' vs 'int'.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.insertMenu' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuBar::insertMenu(int index, "
        "QQuickLabsPlatformMenu *menu)': the compiler refuses its ritual as "
        "it would be written here: redefinition of 'index' with a different "
        "type: 'const int' vs 'int'.")

  @staticmethod
  def menus(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickLabsPlatformMenu>
    QQuickLabsPlatformMenuBar::menus()': leans on
    'QQuickLabsPlatformMenu::menuBarChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.menus' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickLabsPlatformMenu> "
        "QQuickLabsPlatformMenuBar::menus()': leans on "
        "'QQuickLabsPlatformMenu::menuBarChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def menus_append(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuBar::menus_append(
    QQmlListProperty<QQuickLabsPlatformMenu> *property,
    QQuickLabsPlatformMenu *menu)': leans on
    'QQuickLabsPlatformMenu::menuBarChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.menus_append' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuBar::menus_append(QQmlListProperty<QQuickLabs"
        "PlatformMenu> *property, QQuickLabsPlatformMenu *menu)': leans on "
        "'QQuickLabsPlatformMenu::menuBarChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def menus_clear(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuBar::menus_clear(
    QQmlListProperty<QQuickLabsPlatformMenu> *property)': leans on
    'QQuickLabsPlatformMenu::menuBarChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.menus_clear' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuBar::menus_clear(QQmlListProperty<QQuickLabsP"
        "latformMenu> *property)': leans on "
        "'QQuickLabsPlatformMenu::menuBarChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setWindow(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuBar::setWindow(QWindow *window)': leans
    on 'QQuickLabsPlatformMenuBar::windowChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuBar.setWindow' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuBar::setWindow(QWindow *window)': "
        "leans on 'QQuickLabsPlatformMenuBar::windowChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
