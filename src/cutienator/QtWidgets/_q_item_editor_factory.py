"""
QItemEditorFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qitemeditorfactory.h, Qt 6.12.0. Changes made here are lost,
#  save '__with_editors__', '__init__', 'registerEditor', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Set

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
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QItemEditorFactory::~QItemEditorFactory()': the destructor: Python
    removes its C++ QItemEditorFactory by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QItemEditorFactory is created by 'QItemEditorFactory(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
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
  #  Where the C++ objects are that an editor was registered with.
  __with_editors__ = set()  # type: Set[int]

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

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    #  One that was there before has gone.
    QItemEditorFactory.__with_editors__.discard(self.uglySide.getAddress())

  @overload(THIS)
  def __init__(self, other: QItemEditorFactory) -> None:
    """
    Calls Qt's 'QItemEditorFactory::QItemEditorFactory(const
    QItemEditorFactory &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemeditorfactory.html#QItemEditorFactory

    Parameters
    ----------

    other : QItemEditorFactory
      Passed on as a value: Qt reads the C++ QItemEditorFactory, which stays
      Python's own.

    Raises
    ------

    ValueError
      An editor was registered with the other one: the copy would have the
      same QItemEditorCreatorBase, and both remove it. Written by hand on
      2026-12-24 (the ledger's P272).
    """
    if other.uglySide.getAddress() in QItemEditorFactory.__with_editors__:
      infoSpec = """This %s has editors registered, which it removes, and a
      copy of it would remove them too: register them with each."""
      info = infoSpec % type(other).__name__
      raise ValueError(' '.join(info.split()))
    #  QItemEditorFactory::QItemEditorFactory(const QItemEditorFactory
    #      &other)
    self._noteCreation(QItemEditorFactory, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemEditorFactoryC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
      object. The factory removes it, once no type has it.

    Raises
    ------

    ValueError
      Another factory has it: both would remove it. Written by hand on
      2026-12-24 (the ledger's P272).
    """
    if creator is not None:
      other = creator.__held_by_factory__
      other = None if other is None else other()
      if other is not None and other is not self.uglySide:
        infoSpec = """Another QItemEditorFactory has this %s, and removes it:
        make one for each."""
        info = infoSpec % type(creator).__name__
        raise ValueError(' '.join(info.split()))
      creator.__held_by_factory__ = weakref.ref(self.uglySide)
      QItemEditorFactory.__with_editors__.add(self.uglySide.getAddress())
    #  void QItemEditorFactory::registerEditor(int userType,
    #      QItemEditorCreatorBase *creator)
    self.uglySide.call(
        'ritual_ZN18QItemEditorFactory14registerEditorEiP22QItemEditorCreat'
        'orBase',
        userType, self._addressOf(creator),
    )
