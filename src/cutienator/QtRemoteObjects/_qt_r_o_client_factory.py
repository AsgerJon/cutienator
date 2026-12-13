"""
QtROClientFactory binding of the Qt C++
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
  from . import QtROClientIoDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtROClientFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtROClientFactory: a plain Python object standing in
  front of one C++ QtROClientFactory.

  C++ hands a QtROClientFactory around as a copy, so every C++
  QtROClientFactory behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtROClientFactory that has a ritual and that Python
  can call so far, 3 names in all: 'instance', 'create', 'isValid'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtROClientFactory::~QtROClientFactory()': the destructor: Python
    removes its C++ QtROClientFactory by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 1 a template; 1 not a gap.

  What to expect
  --------------

  - The C++ QtROClientFactory is created at the first use, not by
    'QtROClientFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtROClientFactory back gives a copy the ritual made
    for Python, in a new cute QtROClientFactory.
  - Each name of Qt's QtROClientFactory that has no cute function yet,
    'registerType', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QtROClientFactory]:
    """
    Calls Qt's 'QtROClientFactory *QtROClientFactory::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qtroclientfactory.html#instance

    Returns
    -------

    Optional[QtROClientFactory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROClientFactory *QtROClientFactory::instance()
    address = Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QtROClientFactory8instanceEv',
    )
    return QtROClientFactory._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROClientFactory'

  #  Qt's '~QtROClientFactory()'. Naming it makes this a value class: Python
  #  owns every C++ QtROClientFactory behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QtROClientFactoryD1Ev'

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

  def __copy__(self) -> QtROClientFactory:
    """
    Gives a new QtROClientFactory made by Qt's copy constructor: a C++
    QtROClientFactory of its own, which Python owns, holding what this one
    holds.
    """
    return QtROClientFactory(self)

  def __deepcopy__(self, memo: dict) -> QtROClientFactory:
    """As '__copy__': C++ copies a QtROClientFactory whole."""
    return QtROClientFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QtROClientFactory) -> None:
    """
    Calls Qt's 'QtROClientFactory::QtROClientFactory(const QtROClientFactory
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroclientfactory.html#QtROClientFactory

    Parameters
    ----------

    other : QtROClientFactory
      Passed on as a value: Qt reads the C++ QtROClientFactory, which stays
      Python's own.
    """
    #  QtROClientFactory::QtROClientFactory(const QtROClientFactory &other)
    self._noteCreation(QtROClientFactory, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN17QtROClientFactoryC1ERKS_',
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
  ) -> Optional[QtROClientIoDevice]:
    """
    Calls Qt's 'QtROClientIoDevice *QtROClientFactory::create(const QUrl
    &url, QObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroclientfactory.html#create

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QtROClientIoDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROClientIoDevice *QtROClientFactory::create(const QUrl &url, QObject
    #      *parent)
    address = self.uglySide.call(
        'ritual_ZN17QtROClientFactory6createERK4QUrlP7QObject',
        self._valueOf(url), self._addressOf(parent),
    )
    from . import QtROClientIoDevice
    return QtROClientIoDevice._cuteAt(address)

  @overload(QUrl)
  def isValid(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QtROClientFactory::isValid(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroclientfactory.html#isValid

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QtROClientFactory::isValid(const QUrl &url)
    return self.uglySide.call(
        'ritual_ZN17QtROClientFactory7isValidERK4QUrl', self._valueOf(url),
    )

  @staticmethod
  def registerType(*__, **_) -> Never:
    """
    Qt's 'template <typename T> void QtROClientFactory::registerType(const
    QString &id)': a function template that keeps, under the scheme 'id', a
    function of C++ making a 'new T(parent)', T a class of C++ built on
    QtROClientIoDevice. Every such class of Qt is private (the ones of the
    schemes 'local', 'localabstract', 'tcp' and 'qnx', which Qt registers
    itself), and a class of Python is no class of C++ a template can name.
    Written by hand on 2026-12-06 on QtROClientFactory's table
    'm_creatorFuncs', which Qt declares private, it was taken out on
    2026-12-08: cutienator covers Qt's public API alone. From Python, a
    connection of a scheme of one's own is made with
    QRemoteObjectNode.registerExternalSchema and 'addClientSideConnection'.
    The road: a few Cute++ classes built on QtROClientIoDevice in the ritual
    file of QtROClientFactory, each its own T, so that 'registerType' of each
    is one function of the template, and a way for CuteMixin to stand an
    object of the class of Python registered for the scheme in front of the
    C++ object Qt made of one, which it has not yet; or an exception to the
    rule of Qt's public API for 'm_creatorFuncs', as Signal and Slot have
    one.
    """
    raise NotImplementedError(
        "'QtROClientFactory.registerType' has no cute function yet. Qt's "
        "'template <typename T> void QtROClientFactory::registerType(const "
        "QString &id)': a function template that keeps, under the scheme "
        "'id', a function of C++ making a 'new T(parent)', T a class of C++ "
        "built on QtROClientIoDevice. Every such class of Qt is private "
        "(the ones of the schemes 'local', 'localabstract', 'tcp' and "
        "'qnx', which Qt registers itself), and a class of Python is no "
        "class of C++ a template can name. Written by hand on 2026-12-06 on "
        "QtROClientFactory's table 'm_creatorFuncs', which Qt declares "
        "private, it was taken out on 2026-12-08: cutienator covers Qt's "
        "public API alone. From Python, a connection of a scheme of one's "
        "own is made with QRemoteObjectNode.registerExternalSchema and "
        "'addClientSideConnection'. The road: a few Cute++ classes built on "
        "QtROClientIoDevice in the ritual file of QtROClientFactory, each "
        "its own T, so that 'registerType' of each is one function of the "
        "template, and a way for CuteMixin to stand an object of the class "
        "of Python registered for the scheme in front of the C++ object Qt "
        "made of one, which it has not yet; or an exception to the rule of "
        "Qt's public API for 'm_creatorFuncs', as Signal and Slot have one.")
