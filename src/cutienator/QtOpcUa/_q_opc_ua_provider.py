"""
QOpcUaProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuaprovider.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QMultiHash, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QVariant
  from . import QOpcUaClient
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpcUaProvider(QObject):
  """
  The cute side of Qt's QOpcUaProvider: a plain Python object standing in
  front of one C++ QOpcUaProvider.

  It is built on the cute 'QObject', as Qt's QOpcUaProvider is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpcUaProvider that has a ritual and that Python can
  call so far, 4 names in all: 'metaObject', 'tr', 'availableBackends',
  'createClient'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QOpcUaProvider that Python can read are attributes, 1
  in all: 'm_plugins'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QOpcUaProvider::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QOpcUaProvider::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QOpcUaProvider::~QOpcUaProvider()': the destructor: Python never
    removes a C++ QOpcUaProvider.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QOpcUaProvider is created at the first use, not by
    'QOpcUaProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpcUaProvider.
  - Qt tells when it has removed the C++ QOpcUaProvider. Every call on the
    cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QOpcUaProvider::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaprovider.html#tr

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
    #  QString QOpcUaProvider::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN14QOpcUaProvider2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def availableBackends() -> QStringList:
    """
    Calls Qt's 'QStringList QOpcUaProvider::availableBackends()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaprovider.html#availableBackends

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QOpcUaProvider::availableBackends()
    address = Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN14QOpcUaProvider17availableBackendsEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaProvider'

  #  A C++ QOpcUaProvider Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpcUaProvider'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaProvider, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_plugins = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_plugins.GET
  def _getM_plugins(self) -> QMultiHash[str, QOpcUaPlugin]:
    """
    Reads Qt's data member 'QMultiHash<QString, QOpcUaPlugin *>
    QOpcUaProvider::m_plugins' in place: what it gives stands for the member
    itself, and a change made through it changes this QOpcUaProvider. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<QString, QOpcUaPlugin *>
    #      QOpcUaProvider::m_plugins
    address = self.uglySide.call('ritual_get_14QOpcUaProvider9m_plugins')
    from . import QOpcUaPlugin
    return QMultiHash[str, QOpcUaPlugin]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QOpcUaProvider::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaprovider.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QOpcUaProvider::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QOpcUaProvider10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_plugins.SET
  def _setM_plugins(self, value: QMultiHash[str, QOpcUaPlugin]) -> None:
    """
    Writes Qt's data member 'QMultiHash<QString, QOpcUaPlugin *>
    QOpcUaProvider::m_plugins'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QOpcUaPlugin
    if isinstance(value, (list, tuple)):
      value = QMultiHash[str, QOpcUaPlugin](value)
    if not isinstance(value, QMultiHash[str, QOpcUaPlugin]):
      raise TypeException('m_plugins', value, QMultiHash[str, QOpcUaPlugin])
    #  writes the data member QMultiHash<QString, QOpcUaPlugin *>
    #      QOpcUaProvider::m_plugins
    self.uglySide.call(
        'ritual_set_14QOpcUaProvider9m_plugins', self._valueOf(value),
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QOpcUaProvider::QOpcUaProvider(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaprovider.html#QOpcUaProvider

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOpcUaProvider::QOpcUaProvider(QObject *parent)
    self._noteCreation(QOpcUaProvider, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN14QOpcUaProviderC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(str)
  @overload(str, QMap[str, QVariant])
  def createClient(
      self,
      backend: str,
      backendProperties: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QOpcUaClient]:
    """
    Calls Qt's 'QOpcUaClient *QOpcUaProvider::createClient(const QString
    &backend, const QVariantMap &backendProperties)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaprovider.html#createClient

    Parameters
    ----------

    backend : str
      Passed on as it is: a QString is made of it for the call.

    backendProperties : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QOpcUaClient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpcUaClient *QOpcUaProvider::createClient(const QString &backend,
    #      const QVariantMap &backendProperties)
    if backendProperties is None:
      from ..QtCore import QVariant
      backendProperties = QMap[str, QVariant]()
    address = self.uglySide.call(
        'ritual_ZN14QOpcUaProvider12createClientERK7QStringRK4QMapIS0_8QVar'
        'iantE',
        backend, self._valueOf(backendProperties),
    )
    from . import QOpcUaClient
    return QOpcUaClient._cuteAt(address)
