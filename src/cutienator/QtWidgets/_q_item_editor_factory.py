"""
QItemEditorFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qitemeditorfactory.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QItemEditorCreatorBase, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QItemEditorCreatorBase = WAIT['QItemEditorCreatorBase']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QItemEditorFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QItemEditorFactory: a plain Python object standing in
  front of one C++ QItemEditorFactory.

  C++ hands a QItemEditorFactory around as a copy, so every C++
  QItemEditorFactory behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QItemEditorFactory that has a ritual and that Python
  can call so far, 5 names in all: 'createEditor', 'valuePropertyName',
  'registerEditor', 'defaultFactory', 'setDefaultFactory'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QItemEditorFactory that Python can read are attributes, 1 in all:
  'creatorMap'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QItemEditorFactory::~QItemEditorFactory()': the destructor: Python
    removes its C++ QItemEditorFactory by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QItemEditorFactory is created at the first use, not by
    'QItemEditorFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QItemEditorFactory back gives a copy the ritual made
    for Python, in a new cute QItemEditorFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultFactory() -> Optional[QItemEditorFactory]:
    """
    Calls Qt's 'const QItemEditorFactory
    *QItemEditorFactory::defaultFactory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#defaultFactory

    Returns
    -------

    Optional[QItemEditorFactory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QItemEditorFactory *QItemEditorFactory::defaultFactory()
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemEditorFactory14defaultFactoryEv',
    )
    return QItemEditorFactory._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def setDefaultFactory(factory: Optional[QItemEditorFactory]) -> None:
    """
    Calls Qt's 'void QItemEditorFactory::setDefaultFactory(QItemEditorFactory
    *factory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#setDefaultFactory

    Parameters
    ----------

    factory : Optional[QItemEditorFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QItemEditorFactory::setDefaultFactory(QItemEditorFactory
    #      *factory)
    Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemEditorFactory17setDefaultFactoryEPS_',
        CuteMixin._addressOf(factory),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemEditorFactory'

  #  A C++ QItemEditorFactory Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QItemEditorFactory'

  #  The functions Qt calls itself that QItemEditorFactory is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createEditor': (
          ('_ZNK18QItemEditorFactory12createEditorEiP7QWidget',
           ('address', 'address', 'QtWidgets:QWidget'),
           (
               ('int', 'number', ''),
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'valuePropertyName': (
          ('_ZNK18QItemEditorFactory17valuePropertyNameEi',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QItemEditorFactory()'. Naming it makes this a value class: Python
  #  owns every C++ QItemEditorFactory behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QItemEditorFactoryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QItemEditorFactory, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  creatorMap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @creatorMap.GET
  def _getCreatorMap(self) -> QHash[int, QItemEditorCreatorBase]:
    """
    Reads Qt's data member 'QHash<int, QItemEditorCreatorBase *>
    QItemEditorFactory::creatorMap' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QItemEditorFactory. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QItemEditorCreatorBase *>
    #      QItemEditorFactory::creatorMap
    address = self.uglySide.call(
        'ritual_get_18QItemEditorFactory10creatorMap',
    )
    from . import QItemEditorCreatorBase
    return QHash[int, QItemEditorCreatorBase]._cuteInside(address, self)

  @overload(int, QWidget)
  @overload(int, NoneType)
  def createEditor(
      self,
      userType: int,
      parent: Optional[QWidget],
  ) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QItemEditorFactory::createEditor(int userType,
    QWidget *parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#createEditor

    Parameters
    ----------

    userType : int
      Passed on as it is.

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QItemEditorFactory::createEditor(int userType, QWidget
    #      *parent) const
    ritual = 'ritual_ZNK18QItemEditorFactory12createEditorEiP7QWidget'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QItemEditorFactory12createEditorEiP7QWidget'
    address = self.uglySide.call(ritual, userType, self._addressOf(parent))
    from . import QWidget
    return QWidget._cuteAt(address)

  @overload(int)
  def valuePropertyName(self, userType: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QItemEditorFactory::valuePropertyName(int
    userType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#valuePropertyName

    Parameters
    ----------

    userType : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QItemEditorFactory::valuePropertyName(int userType) const
    ritual = 'ritual_ZNK18QItemEditorFactory17valuePropertyNameEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QItemEditorFactory17valuePropertyNameEi'
    address = self.uglySide.call(ritual, userType)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @creatorMap.SET
  def _setCreatorMap(
      self,
      value: QHash[int, QItemEditorCreatorBase],
  ) -> None:
    """
    Writes Qt's data member 'QHash<int, QItemEditorCreatorBase *>
    QItemEditorFactory::creatorMap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QItemEditorCreatorBase
    if isinstance(value, (list, tuple)):
      value = QHash[int, QItemEditorCreatorBase](value)
    if not isinstance(value, QHash[int, QItemEditorCreatorBase]):
      raise TypeException(
          'creatorMap', value, QHash[int, QItemEditorCreatorBase])
    #  writes the data member QHash<int, QItemEditorCreatorBase *>
    #      QItemEditorFactory::creatorMap
    self.uglySide.call(
        'ritual_set_18QItemEditorFactory10creatorMap', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QItemEditorFactory:
    """
    Gives a new QItemEditorFactory made by Qt's copy constructor: a C++
    QItemEditorFactory of its own, which Python owns, holding what this one
    holds.
    """
    return QItemEditorFactory(self)

  def __deepcopy__(self, memo: dict) -> QItemEditorFactory:
    """As '__copy__': C++ copies a QItemEditorFactory whole."""
    return QItemEditorFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QItemEditorFactory::QItemEditorFactory()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#QItemEditorFactory
    """
    #  QItemEditorFactory::QItemEditorFactory()
    self._noteCreation(QItemEditorFactory, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemEditorFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QItemEditorFactory) -> None:
    """
    Notes what was given, for Qt's
    'QItemEditorFactory::QItemEditorFactory(const QItemEditorFactory
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#QItemEditorFactory

    Parameters
    ----------

    other : QItemEditorFactory
      Passed on as a value: Qt reads the C++ QItemEditorFactory, which stays
      Python's own.
    """
    #  QItemEditorFactory::QItemEditorFactory(const QItemEditorFactory
    #      &other)
    self._noteCreation(QItemEditorFactory, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemEditorFactoryC1ERKS_',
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

  @overload(int, QItemEditorCreatorBase)
  @overload(int, NoneType)
  def registerEditor(
      self,
      userType: int,
      creator: Optional[QItemEditorCreatorBase],
  ) -> None:
    """
    Calls Qt's 'void QItemEditorFactory::registerEditor(int userType,
    QItemEditorCreatorBase *creator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#registerEditor

    Parameters
    ----------

    userType : int
      Passed on as it is.

    creator : Optional[QItemEditorCreatorBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QItemEditorFactory::registerEditor(int userType,
    #      QItemEditorCreatorBase *creator)
    self.uglySide.call(
        'ritual_ZN18QItemEditorFactory14registerEditorEiP22QItemEditorCreat'
        'orBase',
        userType, self._addressOf(creator),
    )
