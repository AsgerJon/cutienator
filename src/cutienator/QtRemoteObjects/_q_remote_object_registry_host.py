"""
QRemoteObjectRegistryHost binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qremoteobjectnode.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QRemoteObjectHostBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QUrl
  from . import QRemoteObjectRegistryHostPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRemoteObjectRegistryHostPrivate = WAIT['QRemoteObjectRegistryHostPrivate']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectRegistryHost(QRemoteObjectHostBase):
  """
  The cute side of Qt's QRemoteObjectRegistryHost: a plain Python object
  standing in front of one C++ QRemoteObjectRegistryHost.

  It is built on the cute 'QRemoteObjectHostBase', as Qt's
  QRemoteObjectRegistryHost is built on Qt's QRemoteObjectHostBase, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectRegistryHost that has a ritual and that
  Python can call so far, 4 names in all: 'metaObject', 'tr',
  'setRegistryUrl', 'd_func'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRemoteObjectRegistryHost::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QRemoteObjectRegistryHost::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QRemoteObjectRegistryHost::~QRemoteObjectRegistryHost()': the
    destructor: Python never removes a C++ QRemoteObjectRegistryHost.
  - Qt's 'const QRemoteObjectRegistryHostPrivate
    *QRemoteObjectRegistryHost::d_func() const': takes in Python what
    'QRemoteObjectRegistryHostPrivate *QRemoteObjectRegistryHost::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QRemoteObjectRegistryHost is created at the first use, not by
    'QRemoteObjectRegistryHost(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectRegistryHost.
  - Qt tells when it has removed the C++ QRemoteObjectRegistryHost. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QRemoteObjectRegistryHost::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qremoteobjectregistryhost.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRemoteObjectRegistryHost::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN25QRemoteObjectRegistryHost2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectRegistryHost'

  #  What C++ makes a QRemoteObjectRegistryHost of, unasked, where a
  #  QRemoteObjectRegistryHost is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QRemoteObjectRegistryHost is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QUrl',)

  #  A C++ QRemoteObjectRegistryHost Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectRegistryHost'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QRemoteObjectRegistryHost::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectregistryhost.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRemoteObjectRegistryHost::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QRemoteObjectRegistryHost10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl)
  def setRegistryUrl(self, registryUrl: QUrl) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectRegistryHost::setRegistryUrl(const QUrl
    &registryUrl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectregistryhost.html#setRegistryUrl

    Parameters
    ----------

    registryUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QRemoteObjectRegistryHost::setRegistryUrl(const QUrl
    #      &registryUrl)
    ritual = 'ritual_ZN25QRemoteObjectRegistryHost14setRegistryUrlERK4QUrl'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QRemoteObjectRegistryHost14setRegistryUrlERK4QUrl')
    return self.uglySide.call(ritual, self._valueOf(registryUrl))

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
  @overload(QUrl)
  @overload(QUrl, QObject)
  @overload(QUrl, NoneType)
  def __init__(
      self,
      registryAddress: Optional[QUrl] = None,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(const QUrl
    &registryAddress, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectregistryhost.html

    Parameters
    ----------

    registryAddress : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(const QUrl
    #      &registryAddress, QObject *parent)
    if registryAddress is None:
      from ..QtCore import QUrl
      registryAddress = QUrl()
    self._noteCreation(QRemoteObjectRegistryHost, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN25QRemoteObjectRegistryHostC1ERK4QUrlP7QObject',
        self._valueOf(registryAddress), self._addressOf(parent, 'QObject'),
    ))

  @overload(QRemoteObjectRegistryHostPrivate, QObject)
  @overload(QRemoteObjectRegistryHostPrivate, NoneType)
  def __init__(
      self,
      a0: QRemoteObjectRegistryHostPrivate,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(
    QRemoteObjectRegistryHostPrivate &a0, QObject *a1)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectregistryhost.html

    Parameters
    ----------

    a0 : QRemoteObjectRegistryHostPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRemoteObjectRegistryHost::QRemoteObjectRegistryHost(
    #      QRemoteObjectRegistryHostPrivate &a0, QObject *a1)
    self._noteCreation(QRemoteObjectRegistryHost, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN25QRemoteObjectRegistryHostC1ER32QRemoteObjectRegistryHos'
        'tPrivateP7QObject',
        self._addressOf(a0), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QRemoteObjectRegistryHostPrivate]:
    """
    Calls Qt's 'QRemoteObjectRegistryHostPrivate
    *QRemoteObjectRegistryHost::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectregistryhost.html#d_func

    Returns
    -------

    Optional[QRemoteObjectRegistryHostPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRemoteObjectRegistryHostPrivate *QRemoteObjectRegistryHost::d_func()
    address = self.uglySide.call(
        'ritual_ZN25QRemoteObjectRegistryHost6d_funcEv',
    )
    from . import QRemoteObjectRegistryHostPrivate
    return QRemoteObjectRegistryHostPrivate._cuteAt(address)
