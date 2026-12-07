"""
QOptionsWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/6.12.0/QtHelp/private/qoptionswidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOptionsWidget to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QHash, QStringList
from ..QtWidgets import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtWidgets import QListWidgetItem

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOptionsWidget(QWidget):
  """
  The cute side of Qt's QOptionsWidget: a plain Python object standing in
  front of one C++ QOptionsWidget.

  It is built on the cute 'QWidget', as Qt's QOptionsWidget is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOptionsWidget that has a ritual and that Python can
  call so far, 11 names in all: 'metaObject', 'clear', 'setOptions',
  'validOptions', 'selectedOptions', 'setNoOptionText',
  'setInvalidOptionText', 'optionSelectionChanged', 'optionText',
  'appendItem', 'appendSeparator'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QOptionsWidget that Python can read are attributes, 8 in all:
  'm_listWidget', 'm_noOptionText', 'm_invalidOptionText', 'm_validOptions',
  'm_invalidOptions', 'm_selectedOptions', 'm_optionToItem',
  'm_itemToOption'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QOptionsWidget::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QOptionsWidget::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  5 of the 18 functions Qt declares: 3 leans on 'QOptionsWidget; 2 not a gap.

  What to expect
  --------------

  - The C++ QOptionsWidget is created at the first use, not by
    'QOptionsWidget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOptionsWidget.
  - Qt tells when it has removed the C++ QOptionsWidget. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QOptionsWidget that has no cute function yet,
    '__init__', 'itemChanged', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOptionsWidget'
  #  The signals Qt declares in QOptionsWidget, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('optionSelectionChanged',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOptionsWidget, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_listWidget = Field()
  m_noOptionText = Field()
  m_invalidOptionText = Field()
  m_validOptions = Field()
  m_invalidOptions = Field()
  m_selectedOptions = Field()
  m_optionToItem = Field()
  m_itemToOption = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_listWidget.GET
  def _getM_listWidget(self) -> Optional[QListWidget]:
    """
    Reads Qt's data member 'QListWidget * QOptionsWidget::m_listWidget'.
    """
    #  reads the data member QListWidget * QOptionsWidget::m_listWidget
    address = self.uglySide.call('ritual_get_14QOptionsWidget12m_listWidget')
    from ..QtWidgets import QListWidget
    return QListWidget._cuteAt(address)

  @m_noOptionText.GET
  def _getM_noOptionText(self) -> str:
    """
    Reads Qt's data member 'QString QOptionsWidget::m_noOptionText'.
    """
    #  reads the data member QString QOptionsWidget::m_noOptionText
    return self.uglySide.call('ritual_get_14QOptionsWidget14m_noOptionText')

  @m_invalidOptionText.GET
  def _getM_invalidOptionText(self) -> str:
    """
    Reads Qt's data member 'QString QOptionsWidget::m_invalidOptionText'.
    """
    #  reads the data member QString QOptionsWidget::m_invalidOptionText
    return self.uglySide.call(
        'ritual_get_14QOptionsWidget19m_invalidOptionText',
    )

  @m_validOptions.GET
  def _getM_validOptions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QOptionsWidget::m_validOptions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOptionsWidget. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList QOptionsWidget::m_validOptions
    address = self.uglySide.call(
        'ritual_get_14QOptionsWidget14m_validOptions',
    )
    return QStringList._cuteInside(address, self)

  @m_invalidOptions.GET
  def _getM_invalidOptions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QOptionsWidget::m_invalidOptions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOptionsWidget. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList QOptionsWidget::m_invalidOptions
    address = self.uglySide.call(
        'ritual_get_14QOptionsWidget16m_invalidOptions',
    )
    return QStringList._cuteInside(address, self)

  @m_selectedOptions.GET
  def _getM_selectedOptions(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QOptionsWidget::m_selectedOptions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOptionsWidget. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList QOptionsWidget::m_selectedOptions
    address = self.uglySide.call(
        'ritual_get_14QOptionsWidget17m_selectedOptions',
    )
    return QStringList._cuteInside(address, self)

  @m_optionToItem.GET
  def _getM_optionToItem(self) -> QHash[str, QListWidgetItem]:
    """
    Reads Qt's data member 'QHash<QString, QListWidgetItem *>
    QOptionsWidget::m_optionToItem' in place: what it gives stands for the
    member itself, and a change made through it changes this QOptionsWidget.
    It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QString, QListWidgetItem *>
    #      QOptionsWidget::m_optionToItem
    address = self.uglySide.call(
        'ritual_get_14QOptionsWidget14m_optionToItem',
    )
    from ..QtWidgets import QListWidgetItem
    return QHash[str, QListWidgetItem]._cuteInside(address, self)

  @m_itemToOption.GET
  def _getM_itemToOption(self) -> QHash[QListWidgetItem, str]:
    """
    Reads Qt's data member 'QHash<QListWidgetItem *, QString>
    QOptionsWidget::m_itemToOption' in place: what it gives stands for the
    member itself, and a change made through it changes this QOptionsWidget.
    It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QListWidgetItem *, QString>
    #      QOptionsWidget::m_itemToOption
    address = self.uglySide.call(
        'ritual_get_14QOptionsWidget14m_itemToOption',
    )
    from ..QtWidgets import QListWidgetItem
    return QHash[QListWidgetItem, str]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QOptionsWidget::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qoptionswidget.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QOptionsWidget::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QOptionsWidget10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def validOptions(self) -> QStringList:
    """
    Calls Qt's 'QStringList QOptionsWidget::validOptions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qoptionswidget.html#validOptions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QOptionsWidget::validOptions() const
    address = self.uglySide.call(
        'ritual_ZNK14QOptionsWidget12validOptionsEv',
    )
    return QStringList._cuteOwning(address)

  def selectedOptions(self) -> QStringList:
    """
    Calls Qt's 'QStringList QOptionsWidget::selectedOptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoptionswidget.html#selectedOptions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QOptionsWidget::selectedOptions() const
    address = self.uglySide.call(
        'ritual_ZNK14QOptionsWidget15selectedOptionsEv',
    )
    return QStringList._cuteOwning(address)

  @overload(str, bool)
  def optionText(self, optionName: str, valid: bool) -> str:
    """
    Calls Qt's 'QString QOptionsWidget::optionText(const QString &optionName,
    bool valid) const'.

    Qt's own words: https://doc.qt.io/qt-6/qoptionswidget.html#optionText

    Parameters
    ----------

    optionName : str
      Passed on as it is: a QString is made of it for the call.

    valid : bool
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOptionsWidget::optionText(const QString &optionName, bool
    #      valid) const
    return self.uglySide.call(
        'ritual_ZNK14QOptionsWidget10optionTextERK7QStringb',
        optionName, valid,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_listWidget.SET
  def _setM_listWidget(self, value: QListWidget) -> None:
    """
    Writes Qt's data member 'QListWidget * QOptionsWidget::m_listWidget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QListWidget
    if not isinstance(value, (QListWidget, NoneType)):
      raise TypeException('m_listWidget', value, QListWidget, NoneType)
    #  writes the data member QListWidget * QOptionsWidget::m_listWidget
    self.uglySide.call(
        'ritual_set_14QOptionsWidget12m_listWidget', self._addressOf(value),
    )

  @m_noOptionText.SET
  def _setM_noOptionText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOptionsWidget::m_noOptionText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_noOptionText', value, str)
    #  writes the data member QString QOptionsWidget::m_noOptionText
    self.uglySide.call('ritual_set_14QOptionsWidget14m_noOptionText', value)

  @m_invalidOptionText.SET
  def _setM_invalidOptionText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOptionsWidget::m_invalidOptionText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_invalidOptionText', value, str)
    #  writes the data member QString QOptionsWidget::m_invalidOptionText
    self.uglySide.call(
        'ritual_set_14QOptionsWidget19m_invalidOptionText', value,
    )

  @m_validOptions.SET
  def _setM_validOptions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QOptionsWidget::m_validOptions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_validOptions', value, QStringList)
    #  writes the data member QStringList QOptionsWidget::m_validOptions
    self.uglySide.call(
        'ritual_set_14QOptionsWidget14m_validOptions', self._valueOf(value),
    )

  @m_invalidOptions.SET
  def _setM_invalidOptions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QOptionsWidget::m_invalidOptions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_invalidOptions', value, QStringList)
    #  writes the data member QStringList QOptionsWidget::m_invalidOptions
    self.uglySide.call(
        'ritual_set_14QOptionsWidget16m_invalidOptions',
        self._valueOf(value),
    )

  @m_selectedOptions.SET
  def _setM_selectedOptions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QOptionsWidget::m_selectedOptions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_selectedOptions', value, QStringList)
    #  writes the data member QStringList QOptionsWidget::m_selectedOptions
    self.uglySide.call(
        'ritual_set_14QOptionsWidget17m_selectedOptions',
        self._valueOf(value),
    )

  @m_optionToItem.SET
  def _setM_optionToItem(self, value: QHash[str, QListWidgetItem]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QListWidgetItem *>
    QOptionsWidget::m_optionToItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtWidgets import QListWidgetItem
    if isinstance(value, (list, tuple)):
      value = QHash[str, QListWidgetItem](value)
    if not isinstance(value, QHash[str, QListWidgetItem]):
      raise TypeException(
          'm_optionToItem', value, QHash[str, QListWidgetItem])
    #  writes the data member QHash<QString, QListWidgetItem *>
    #      QOptionsWidget::m_optionToItem
    self.uglySide.call(
        'ritual_set_14QOptionsWidget14m_optionToItem', self._valueOf(value),
    )

  @m_itemToOption.SET
  def _setM_itemToOption(self, value: QHash[QListWidgetItem, str]) -> None:
    """
    Writes Qt's data member 'QHash<QListWidgetItem *, QString>
    QOptionsWidget::m_itemToOption'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtWidgets import QListWidgetItem
    if isinstance(value, (list, tuple)):
      value = QHash[QListWidgetItem, str](value)
    if not isinstance(value, QHash[QListWidgetItem, str]):
      raise TypeException(
          'm_itemToOption', value, QHash[QListWidgetItem, str])
    #  writes the data member QHash<QListWidgetItem *, QString>
    #      QOptionsWidget::m_itemToOption
    self.uglySide.call(
        'ritual_set_14QOptionsWidget14m_itemToOption', self._valueOf(value),
    )

  @overload(QStringList, QStringList)
  def setOptions(
      self,
      validOptions: QStringList,
      selectedOptions: QStringList,
  ) -> None:
    """
    Calls Qt's 'void QOptionsWidget::setOptions(const QStringList
    &validOptions, const QStringList &selectedOptions)'.

    Qt's own words: https://doc.qt.io/qt-6/qoptionswidget.html#setOptions

    Parameters
    ----------

    validOptions : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    selectedOptions : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOptionsWidget::setOptions(const QStringList &validOptions, const
    #      QStringList &selectedOptions)
    self.uglySide.call(
        'ritual_ZN14QOptionsWidget10setOptionsERK5QListI7QStringES4_',
        self._valueOf(validOptions), self._valueOf(selectedOptions),
    )

  @overload(str)
  def setNoOptionText(self, text: str) -> None:
    """
    Calls Qt's 'void QOptionsWidget::setNoOptionText(const QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoptionswidget.html#setNoOptionText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOptionsWidget::setNoOptionText(const QString &text)
    self.uglySide.call(
        'ritual_ZN14QOptionsWidget15setNoOptionTextERK7QString', text,
    )

  @overload(str)
  def setInvalidOptionText(self, text: str) -> None:
    """
    Calls Qt's 'void QOptionsWidget::setInvalidOptionText(const QString
    &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoptionswidget.html#setInvalidOptionText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOptionsWidget::setInvalidOptionText(const QString &text)
    self.uglySide.call(
        'ritual_ZN14QOptionsWidget20setInvalidOptionTextERK7QString', text,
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
    Qt's 'QOptionsWidget::QOptionsWidget(QWidget *parent)': leans on
    'QOptionsWidget::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOptionsWidget.__init__' has no cute function yet. Qt's "
        "'QOptionsWidget::QOptionsWidget(QWidget *parent)': leans on "
        "'QOptionsWidget::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def clear(self) -> None:
    """
    Calls Qt's 'void QOptionsWidget::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qoptionswidget.html#clear
    """
    #  void QOptionsWidget::clear()
    self.uglySide.call('ritual_ZN14QOptionsWidget5clearEv')

  @overload(QStringList)
  def optionSelectionChanged(self, options: QStringList) -> None:
    """
    Calls Qt's 'void QOptionsWidget::optionSelectionChanged(const QStringList
    &options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoptionswidget.html#optionSelectionChanged

    Parameters
    ----------

    options : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOptionsWidget::optionSelectionChanged(const QStringList
    #      &options)
    self.uglySide.call(
        'ritual_ZN14QOptionsWidget22optionSelectionChangedERK5QListI7QStrin'
        'gE',
        self._valueOf(options),
    )

  @overload(str, bool, bool)
  def appendItem(
      self,
      optionName: str,
      valid: bool,
      selected: bool,
  ) -> Optional[QListWidgetItem]:
    """
    Calls Qt's 'QListWidgetItem *QOptionsWidget::appendItem(const QString
    &optionName, bool valid, bool selected)'.

    Qt's own words: https://doc.qt.io/qt-6/qoptionswidget.html#appendItem

    Parameters
    ----------

    optionName : str
      Passed on as it is: a QString is made of it for the call.

    valid : bool
      Passed on as it is.

    selected : bool
      Passed on as it is.

    Returns
    -------

    Optional[QListWidgetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QListWidgetItem *QOptionsWidget::appendItem(const QString &optionName,
    #      bool valid, bool selected)
    address = self.uglySide.call(
        'ritual_ZN14QOptionsWidget10appendItemERK7QStringbb',
        optionName, valid, selected,
    )
    from ..QtWidgets import QListWidgetItem
    return QListWidgetItem._cuteAt(address)

  def appendSeparator(self) -> None:
    """
    Calls Qt's 'void QOptionsWidget::appendSeparator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoptionswidget.html#appendSeparator
    """
    #  void QOptionsWidget::appendSeparator()
    self.uglySide.call('ritual_ZN14QOptionsWidget15appendSeparatorEv')

  @staticmethod
  def itemChanged(*__, **_) -> Never:
    """
    Qt's 'void QOptionsWidget::itemChanged(QListWidgetItem *item)': leans on
    'QOptionsWidget::optionSelectionChanged(QList<QString> const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QOptionsWidget.itemChanged' has no cute function yet. Qt's 'void "
        "QOptionsWidget::itemChanged(QListWidgetItem *item)': leans on "
        "'QOptionsWidget::optionSelectionChanged(QList<QString> const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
