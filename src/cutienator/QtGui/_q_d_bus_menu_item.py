"""
QDBusMenuItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMenuItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDBusPlatformMenuItem, QKeySequence
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDBusPlatformMenuItem = WAIT['QDBusPlatformMenuItem']
  QKeySequence = WAIT['QKeySequence']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusMenuItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusMenuItem: a plain Python object standing in
  front of one C++ QDBusMenuItem.

  C++ hands a QDBusMenuItem around as a copy, so every C++ QDBusMenuItem
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusMenuItem that has a ritual and that Python can
  call so far, 2 names in all: 'convertMnemonic', 'convertKeySequence'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QDBusMenuItem that Python can read are attributes, 2 in all: 'm_id',
  'm_properties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusMenuItem::~QDBusMenuItem()': the destructor: Python removes
    its C++ QDBusMenuItem by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 1 leans on 'operator<<(QDebug,
  QDBusMenuItem const&)', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 1 leans on
  'QDBusPlatformMenuItem.

  What to expect
  --------------

  - The C++ QDBusMenuItem is created at the first use, not by
    'QDBusMenuItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusMenuItem back gives a copy the ritual made for
    Python, in a new cute QDBusMenuItem.
  - Each name of Qt's QDBusMenuItem that has no cute function yet, 'items',
    'registerDBusTypes', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def convertMnemonic(label: str) -> str:
    """
    Calls Qt's 'QString QDBusMenuItem::convertMnemonic(const QString
    &label)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuitem.html#convertMnemonic

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusMenuItem::convertMnemonic(const QString &label)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN13QDBusMenuItem15convertMnemonicERK7QString',
        label,
    )

  @staticmethod
  @overload(QKeySequence)
  def convertKeySequence(sequence: QKeySequence) -> QList[QStringList]:
    """
    Calls Qt's 'QDBusMenuShortcut QDBusMenuItem::convertKeySequence(const
    QKeySequence &sequence)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmenuitem.html#convertKeySequence

    Parameters
    ----------

    sequence : QKeySequence
      Passed on as a value: Qt reads the C++ QKeySequence, which stays
      Python's own.

    Returns
    -------

    QList[QStringList]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QDBusMenuShortcut QDBusMenuItem::convertKeySequence(const QKeySequence
    #      &sequence)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QDBusMenuItem18convertKeySequenceERK12QKeySequence',
        CuteMixin._valueOf(sequence),
    )
    return QList[QStringList]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMenuItem'

  #  What C++ makes a QDBusMenuItem of, unasked, where a QDBusMenuItem is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QDBusMenuItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDBusPlatformMenuItem',)

  #  Qt's '~QDBusMenuItem()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusMenuItem behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QDBusMenuItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMenuItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_id = Field()
  m_properties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'int QDBusMenuItem::m_id'.
    """
    #  reads the data member int QDBusMenuItem::m_id
    return self.uglySide.call('ritual_get_13QDBusMenuItem4m_id')

  @m_properties.GET
  def _getM_properties(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap QDBusMenuItem::m_properties' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDBusMenuItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVariantMap QDBusMenuItem::m_properties
    address = self.uglySide.call('ritual_get_13QDBusMenuItem12m_properties')
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDBusMenuItem::m_id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member int QDBusMenuItem::m_id
    self.uglySide.call('ritual_set_13QDBusMenuItem4m_id', value)

  @m_properties.SET
  def _setM_properties(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap QDBusMenuItem::m_properties'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('m_properties', value, QMap[str, QVariant])
    #  writes the data member QVariantMap QDBusMenuItem::m_properties
    self.uglySide.call(
        'ritual_set_13QDBusMenuItem12m_properties', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusMenuItem:
    """
    Gives a new QDBusMenuItem made by Qt's copy constructor: a C++
    QDBusMenuItem of its own, which Python owns, holding what this one holds.
    """
    return QDBusMenuItem(self)

  def __deepcopy__(self, memo: dict) -> QDBusMenuItem:
    """As '__copy__': C++ copies a QDBusMenuItem whole."""
    return QDBusMenuItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusMenuItem::QDBusMenuItem()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuitem.html#QDBusMenuItem
    """
    #  QDBusMenuItem::QDBusMenuItem()
    self._noteCreation(QDBusMenuItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QDBusMenuItemC1Ev',
    ))

  @overload(QDBusPlatformMenuItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QDBusPlatformMenuItem]) -> None:
    """
    Notes what was given, for Qt's 'QDBusMenuItem::QDBusMenuItem(const
    QDBusPlatformMenuItem *item)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuitem.html#QDBusMenuItem

    Parameters
    ----------

    item : Optional[QDBusPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDBusMenuItem::QDBusMenuItem(const QDBusPlatformMenuItem *item)
    self._noteCreation(QDBusMenuItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QDBusMenuItemC1EPK21QDBusPlatformMenuItem',
        self._addressOf(item),
    ))

  @overload(THIS)
  def __init__(self, other: QDBusMenuItem) -> None:
    """
    Notes what was given, for Qt's 'QDBusMenuItem::QDBusMenuItem(const
    QDBusMenuItem &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmenuitem.html#QDBusMenuItem

    Parameters
    ----------

    other : QDBusMenuItem
      Passed on as a value: Qt reads the C++ QDBusMenuItem, which stays
      Python's own.
    """
    #  QDBusMenuItem::QDBusMenuItem(const QDBusMenuItem &other)
    self._noteCreation(QDBusMenuItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QDBusMenuItemC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def items(*__, **_) -> Never:
    """
    Qt's 'QDBusMenuItemList QDBusMenuItem::items(const QList<int> &ids, const
    QStringList &propertyNames)': leans on
    'QDBusPlatformMenuItem::byIds(QList<int> const&)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMenuItem.items' has no cute function yet. Qt's "
        "'QDBusMenuItemList QDBusMenuItem::items(const QList<int> &ids, "
        "const QStringList &propertyNames)': leans on "
        "'QDBusPlatformMenuItem::byIds(QList<int> const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def registerDBusTypes(*__, **_) -> Never:
    """
    Qt's 'void QDBusMenuItem::registerDBusTypes()': leans on
    'operator<<(QDebug, QDBusMenuItem const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMenuItem.registerDBusTypes' has no cute function yet. Qt's "
        "'void QDBusMenuItem::registerDBusTypes()': leans on "
        "'operator<<(QDebug, QDBusMenuItem const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")


#  Qt's 'QList<QDBusMenuItem>': the list of QDBusMenuItem, which
#  'QList[QDBusMenuItem]' gives. It is made here, so that there is one as
#  soon as there can be a QDBusMenuItem. Qt has a name of its own for it.
QDBusMenuItemList = QList.createSpecialization(
    QDBusMenuItem, 'value',
    name='QDBusMenuItemList',
    make='ritual_list_make_QDBusMenuItem',
    add='ritual_list_add_QDBusMenuItem',
    size='ritual_list_size_QDBusMenuItem',
    at='ritual_list_at_QDBusMenuItem',
    drop='ritual_list_drop_QDBusMenuItem',
)
