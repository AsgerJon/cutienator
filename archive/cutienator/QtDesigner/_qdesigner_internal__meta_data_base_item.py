"""
qdesigner_internal::MetaDataBaseItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/metadatabase_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means qdesigner_internal::MetaDataBaseItem to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QDesignerMetaDataBaseItemInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MetaDataBaseItem(QDesignerMetaDataBaseItemInterface):
  """
  The cute side of Qt's qdesigner_internal::MetaDataBaseItem: a plain Python
  object standing in front of one C++ qdesigner_internal::MetaDataBaseItem.

  It is built on the cute 'QDesignerMetaDataBaseItemInterface', as Qt's
  qdesigner_internal::MetaDataBaseItem is built on Qt's
  QDesignerMetaDataBaseItemInterface, and has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::MetaDataBaseItem that has a
  ritual and that Python can call so far, 12 names in all: 'name', 'setName',
  'tabOrder', 'setTabOrder', 'enabled', 'setEnabled', 'customClassName',
  'setCustomClassName', 'fakeSlots', 'setFakeSlots', 'fakeSignals',
  'setFakeSignals'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's qdesigner_internal::MetaDataBaseItem that Python can
  read are attributes, 6 in all: 'm_object', 'm_tabOrder', 'm_enabled',
  'm_customClassName', 'm_fakeSlots', 'm_fakeSignals'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::MetaDataBaseItem::~MetaDataBaseItem()': the
    destructor: Python never removes a C++
    qdesigner_internal::MetaDataBaseItem.

  What to expect
  --------------

  - The C++ qdesigner_internal::MetaDataBaseItem is created at the first use,
    not by 'qdesigner_internal::MetaDataBaseItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::MetaDataBaseItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::MetaDataBaseItem'

  #  A C++ qdesigner_internal::MetaDataBaseItem Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_MetaDataBaseItem'

  #  The functions Qt calls itself that qdesigner_internal::MetaDataBaseItem
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setTabOrder': (
          ('_ZN18qdesigner_internal16MetaDataBaseItem11setTabOrderERK5QList'
           'IP7QWidgetE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list', 'QList|QtWidgets:QWidget'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::MetaDataBaseItem, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_object = Field()
  m_tabOrder = Field()
  m_enabled = Field()
  m_customClassName = Field()
  m_fakeSlots = Field()
  m_fakeSignals = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.GET
  def _getM_object(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    qdesigner_internal::MetaDataBaseItem::m_object'.
    """
    #  reads the data member QObject *
    #      qdesigner_internal::MetaDataBaseItem::m_object
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16MetaDataBaseItem8m_object',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_tabOrder.GET
  def _getM_tabOrder(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QWidgetList
    qdesigner_internal::MetaDataBaseItem::m_tabOrder' in place: what it gives
    stands for the member itself, and a change made through it changes this
    qdesigner_internal::MetaDataBaseItem. It keeps this object alive while it
    is held.
    """
    #  reads the data member QWidgetList
    #      qdesigner_internal::MetaDataBaseItem::m_tabOrder
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16MetaDataBaseItem10m_tabOrder',
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteInside(address, self)

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    qdesigner_internal::MetaDataBaseItem::m_enabled'.
    """
    #  reads the data member bool
    #      qdesigner_internal::MetaDataBaseItem::m_enabled
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16MetaDataBaseItem9m_enabled',
    )

  @m_customClassName.GET
  def _getM_customClassName(self) -> str:
    """
    Reads Qt's data member 'QString
    qdesigner_internal::MetaDataBaseItem::m_customClassName'.
    """
    #  reads the data member QString
    #      qdesigner_internal::MetaDataBaseItem::m_customClassName
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal16MetaDataBaseItem17m_customClassNa'
        'me',
    )

  @m_fakeSlots.GET
  def _getM_fakeSlots(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    qdesigner_internal::MetaDataBaseItem::m_fakeSlots' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::MetaDataBaseItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList
    #      qdesigner_internal::MetaDataBaseItem::m_fakeSlots
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16MetaDataBaseItem11m_fakeSlots',
    )
    return QStringList._cuteInside(address, self)

  @m_fakeSignals.GET
  def _getM_fakeSignals(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    qdesigner_internal::MetaDataBaseItem::m_fakeSignals' in place: what it
    gives stands for the member itself, and a change made through it changes
    this qdesigner_internal::MetaDataBaseItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList
    #      qdesigner_internal::MetaDataBaseItem::m_fakeSignals
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal16MetaDataBaseItem13m_fakeSignals',
    )
    return QStringList._cuteInside(address, self)

  def name(self) -> str:
    """
    Calls Qt's 'QString qdesigner_internal::MetaDataBaseItem::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::MetaDataBaseItem::name() const
    ritual = 'ritual_ZNK18qdesigner_internal16MetaDataBaseItem4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18qdesigner_internal16MetaDataBaseItem4nameEv'
    return self.uglySide.call(ritual)

  def tabOrder(self) -> QList[QWidget]:
    """
    Calls Qt's 'QWidgetList qdesigner_internal::MetaDataBaseItem::tabOrder()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html#tabOrder

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QWidgetList qdesigner_internal::MetaDataBaseItem::tabOrder() const
    ritual = 'ritual_ZNK18qdesigner_internal16MetaDataBaseItem8tabOrderEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18qdesigner_internal16MetaDataBaseItem8tabOrderEv')
    address = self.uglySide.call(ritual)
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteOwning(address)

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool qdesigner_internal::MetaDataBaseItem::enabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html#enabled
    """
    #  bool qdesigner_internal::MetaDataBaseItem::enabled() const
    ritual = 'ritual_ZNK18qdesigner_internal16MetaDataBaseItem7enabledEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK18qdesigner_internal16MetaDataBaseItem7enabledEv')
    return self.uglySide.call(ritual)

  def customClassName(self) -> str:
    """
    Calls Qt's 'QString
    qdesigner_internal::MetaDataBaseItem::customClassName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString qdesigner_internal::MetaDataBaseItem::customClassName() const
    return self.uglySide.call(
        'ritual_ZNK18qdesigner_internal16MetaDataBaseItem15customClassNameE'
        'v',
    )

  def fakeSlots(self) -> QStringList:
    """
    Calls Qt's 'QStringList qdesigner_internal::MetaDataBaseItem::fakeSlots()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html#fakeSlots

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList qdesigner_internal::MetaDataBaseItem::fakeSlots() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal16MetaDataBaseItem9fakeSlotsEv',
    )
    return QStringList._cuteOwning(address)

  def fakeSignals(self) -> QStringList:
    """
    Calls Qt's 'QStringList
    qdesigner_internal::MetaDataBaseItem::fakeSignals() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList qdesigner_internal::MetaDataBaseItem::fakeSignals() const
    address = self.uglySide.call(
        'ritual_ZNK18qdesigner_internal16MetaDataBaseItem11fakeSignalsEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_object.SET
  def _setM_object(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    qdesigner_internal::MetaDataBaseItem::m_object'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_object', value, QObject, NoneType)
    #  writes the data member QObject *
    #      qdesigner_internal::MetaDataBaseItem::m_object
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16MetaDataBaseItem8m_object',
        self._addressOf(value, 'QObject'),
    )

  @m_tabOrder.SET
  def _setM_tabOrder(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QWidgetList
    qdesigner_internal::MetaDataBaseItem::m_tabOrder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('m_tabOrder', value, QList[QWidget])
    #  writes the data member QWidgetList
    #      qdesigner_internal::MetaDataBaseItem::m_tabOrder
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16MetaDataBaseItem10m_tabOrder',
        self._valueOf(value),
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    qdesigner_internal::MetaDataBaseItem::m_enabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool
    #      qdesigner_internal::MetaDataBaseItem::m_enabled
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16MetaDataBaseItem9m_enabled', value,
    )

  @m_customClassName.SET
  def _setM_customClassName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    qdesigner_internal::MetaDataBaseItem::m_customClassName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_customClassName', value, str)
    #  writes the data member QString
    #      qdesigner_internal::MetaDataBaseItem::m_customClassName
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16MetaDataBaseItem17m_customClassNa'
        'me',
        value,
    )

  @m_fakeSlots.SET
  def _setM_fakeSlots(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    qdesigner_internal::MetaDataBaseItem::m_fakeSlots'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_fakeSlots', value, QStringList)
    #  writes the data member QStringList
    #      qdesigner_internal::MetaDataBaseItem::m_fakeSlots
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16MetaDataBaseItem11m_fakeSlots',
        self._valueOf(value),
    )

  @m_fakeSignals.SET
  def _setM_fakeSignals(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    qdesigner_internal::MetaDataBaseItem::m_fakeSignals'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_fakeSignals', value, QStringList)
    #  writes the data member QStringList
    #      qdesigner_internal::MetaDataBaseItem::m_fakeSignals
    self.uglySide.call(
        'ritual_set_18qdesigner_internal16MetaDataBaseItem13m_fakeSignals',
        self._valueOf(value),
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MetaDataBaseItem::setName(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::MetaDataBaseItem::setName(const QString
    #      &name)
    ritual = (
        'ritual_ZN18qdesigner_internal16MetaDataBaseItem7setNameERK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal16MetaDataBaseItem7setNameERK7Q'
          'String')
    self.uglySide.call(ritual, name)

  @overload(QList[QWidget])
  def setTabOrder(self, tabOrder: QList[QWidget]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MetaDataBaseItem::setTabOrder(const
    QWidgetList &tabOrder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Parameters
    ----------

    tabOrder : QList[QWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::MetaDataBaseItem::setTabOrder(const
    #      QWidgetList &tabOrder)
    ritual = (
        'ritual_ZN18qdesigner_internal16MetaDataBaseItem11setTabOrderERK5QL'
        'istIP7QWidgetE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal16MetaDataBaseItem11setTabOrder'
          'ERK5QListIP7QWidgetE')
    self.uglySide.call(ritual, self._valueOf(tabOrder))

  @overload(bool)
  def setEnabled(self, b: bool) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MetaDataBaseItem::setEnabled(bool
    b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void qdesigner_internal::MetaDataBaseItem::setEnabled(bool b)
    ritual = 'ritual_ZN18qdesigner_internal16MetaDataBaseItem10setEnabledEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal16MetaDataBaseItem10setEnabledE'
          'b')
    self.uglySide.call(ritual, b)

  @overload(str)
  def setCustomClassName(self, customClassName: str) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::MetaDataBaseItem::setCustomClassName(const QString
    &customClassName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Parameters
    ----------

    customClassName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void qdesigner_internal::MetaDataBaseItem::setCustomClassName(const
    #      QString &customClassName)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16MetaDataBaseItem18setCustomClassNam'
        'eERK7QString',
        customClassName,
    )

  @overload(QStringList)
  def setFakeSlots(self, fs: QStringList) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MetaDataBaseItem::setFakeSlots(const
    QStringList &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Parameters
    ----------

    fs : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::MetaDataBaseItem::setFakeSlots(const
    #      QStringList &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16MetaDataBaseItem12setFakeSlotsERK5Q'
        'ListI7QStringE',
        self._valueOf(fs),
    )

  @overload(QStringList)
  def setFakeSignals(self, fs: QStringList) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::MetaDataBaseItem::setFakeSignals(const QStringList
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Parameters
    ----------

    fs : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void qdesigner_internal::MetaDataBaseItem::setFakeSignals(const
    #      QStringList &a0)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal16MetaDataBaseItem14setFakeSignalsERK'
        '5QListI7QStringE',
        self._valueOf(fs),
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

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, object: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::MetaDataBaseItem::MetaDataBaseItem(QObject
    *object)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-metadatabaseitem.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::MetaDataBaseItem::MetaDataBaseItem(QObject
    #      *object)
    self._noteCreation(MetaDataBaseItem, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal16MetaDataBaseItemC1EP7QObject',
        self._addressOf(object, 'QObject'),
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
