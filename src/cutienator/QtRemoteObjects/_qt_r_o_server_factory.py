"""
QtROServerFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
#  lost, save the docstring of the stub 'registerType', written by hand on
#  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QUrl
  from . import QConnectionAbstractServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtROServerFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtROServerFactory: a plain Python object standing in
  front of one C++ QtROServerFactory.

  C++ hands a QtROServerFactory around as a copy, so every C++
  QtROServerFactory behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtROServerFactory that has a ritual and that Python
  can call so far, 3 names in all: 'instance', 'create', 'isValid'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtROServerFactory::~QtROServerFactory()': the destructor: Python
    removes its C++ QtROServerFactory by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 1 a template; 1 not a gap.

  What to expect
  --------------

  - The C++ QtROServerFactory is created at the first use, not by
    'QtROServerFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtROServerFactory back gives a copy the ritual made
    for Python, in a new cute QtROServerFactory.
  - Each name of Qt's QtROServerFactory that has no cute function yet,
    'registerType', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QtROServerFactory]:
    """
    Calls Qt's 'QtROServerFactory *QtROServerFactory::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qtroserverfactory.html#instance

    Returns
    -------

    Optional[QtROServerFactory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROServerFactory *QtROServerFactory::instance()
    address = Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QtROServerFactory8instanceEv',
    )
    return QtROServerFactory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROServerFactory'

  #  Qt's '~QtROServerFactory()'. Naming it makes this a value class: Python
  #  owns every C++ QtROServerFactory behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QtROServerFactoryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtROServerFactory:
    """
    Gives a new QtROServerFactory made by Qt's copy constructor: a C++
    QtROServerFactory of its own, which Python owns, holding what this one
    holds.
    """
    return QtROServerFactory(self)

  def __deepcopy__(self, memo: dict) -> QtROServerFactory:
    """As '__copy__': C++ copies a QtROServerFactory whole."""
    return QtROServerFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QtROServerFactory) -> None:
    """
    Calls Qt's 'QtROServerFactory::QtROServerFactory(const QtROServerFactory
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroserverfactory.html#QtROServerFactory

    Parameters
    ----------

    other : QtROServerFactory
      Passed on as a value: Qt reads the C++ QtROServerFactory, which stays
      Python's own.
    """
    #  QtROServerFactory::QtROServerFactory(const QtROServerFactory &other)
    self._noteCreation(QtROServerFactory, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QtROServerFactoryC1ERKS_',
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

  @overload(QUrl)
  @overload(QUrl, QObject)
  @overload(QUrl, NoneType)
  def create(
      self,
      url: QUrl,
      parent: Optional[QObject] = None,
  ) -> Optional[QConnectionAbstractServer]:
    """
    Calls Qt's 'QConnectionAbstractServer *QtROServerFactory::create(const
    QUrl &url, QObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroserverfactory.html#create

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QConnectionAbstractServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QConnectionAbstractServer *QtROServerFactory::create(const QUrl &url,
    #      QObject *parent)
    address = self.uglySide.call(
        'ritual_ZN17QtROServerFactory6createERK4QUrlP7QObject',
        self._valueOf(url), self._addressOf(parent),
    )
    from . import QConnectionAbstractServer
    return QConnectionAbstractServer._cuteAt(address)

  @overload(QUrl)
  def isValid(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QtROServerFactory::isValid(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroserverfactory.html#isValid

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QtROServerFactory::isValid(const QUrl &url)
    return self.uglySide.call(
        'ritual_ZN17QtROServerFactory7isValidERK4QUrl', self._valueOf(url),
    )

  @staticmethod
  def registerType(*__, **_) -> Never:
    """
    Qt's 'template <typename T> void QtROServerFactory::registerType(const
    QString &id)': a function template that keeps, under the scheme 'id', a
    function of C++ making a 'new T(parent)', T a class of C++ built on
    QConnectionAbstractServer. Every such class of Qt is private (the ones of
    the schemes 'local', 'localabstract', 'tcp' and 'qnx', which Qt registers
    itself), and a class of Python is no class of C++ a template can name.
    Written by hand on 2026-12-06 on QtROServerFactory's table
    'm_creatorFuncs', which Qt declares private, it was taken out on
    2026-12-08: cutienator covers Qt's public API alone. From Python, a
    connection of one's own is handed to a host with
    QRemoteObjectHostBase.addHostSideConnection. The road: a few Cute++
    classes built on QConnectionAbstractServer in the ritual file of
    QtROServerFactory, each its own T, so that 'registerType' of each is one
    function of the template, and a way for CuteMixin to stand an object of
    the class of Python registered for the scheme in front of the C++ object
    Qt made of one, which it has not yet; or an exception to the rule of Qt's
    public API for 'm_creatorFuncs', as Signal and Slot have one.
    """
    raise NotImplementedError(
        "'QtROServerFactory.registerType' has no cute function yet. Qt's "
        "'template <typename T> void QtROServerFactory::registerType(const "
        "QString &id)': a function template that keeps, under the scheme "
        "'id', a function of C++ making a 'new T(parent)', T a class of C++ "
        "built on QConnectionAbstractServer. Every such class of Qt is "
        "private (the ones of the schemes 'local', 'localabstract', 'tcp' "
        "and 'qnx', which Qt registers itself), and a class of Python is no "
        "class of C++ a template can name. Written by hand on 2026-12-06 on "
        "QtROServerFactory's table 'm_creatorFuncs', which Qt declares "
        "private, it was taken out on 2026-12-08: cutienator covers Qt's "
        "public API alone. From Python, a connection of one's own is handed "
        "to a host with QRemoteObjectHostBase.addHostSideConnection. The "
        "road: a few Cute++ classes built on QConnectionAbstractServer in "
        "the ritual file of QtROServerFactory, each its own T, so that "
        "'registerType' of each is one function of the template, and a way "
        "for CuteMixin to stand an object of the class of Python registered "
        "for the scheme in front of the C++ object Qt made of one, which it "
        "has not yet; or an exception to the rule of Qt's public API for "
        "'m_creatorFuncs', as Signal and Slot have one.")
