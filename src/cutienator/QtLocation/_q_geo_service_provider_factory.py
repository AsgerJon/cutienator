"""
QGeoServiceProviderFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/qgeoserviceproviderfactory.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtQml import QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoServiceProviderFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoServiceProviderFactory: a plain Python object
  standing in front of one C++ QGeoServiceProviderFactory.

  C++ hands a QGeoServiceProviderFactory around as a copy, so every C++
  QGeoServiceProviderFactory behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QGeoServiceProviderFactory that has a ritual and
  that Python can call so far, 1 name in all: 'setQmlEngine'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoServiceProviderFactory::~QGeoServiceProviderFactory()': the
    destructor: Python removes its C++ QGeoServiceProviderFactory by it, and
    has no other use for it.
  - Qt's 'QGeoCodingManagerEngine
    *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
    QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
    *errorString) const': names 'QGeoServiceProvider::Error', which has no
    cute class yet.
  - Qt's 'QGeoMappingManagerEngine
    *QGeoServiceProviderFactory::createMappingManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': names 'QGeoServiceProvider::Error', which has no cute class yet.
  - Qt's 'QGeoRoutingManagerEngine
    *QGeoServiceProviderFactory::createRoutingManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': names 'QGeoServiceProvider::Error', which has no cute class yet.
  - Qt's 'QPlaceManagerEngine
    *QGeoServiceProviderFactory::createPlaceManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': names 'QGeoServiceProvider::Error', which has no cute class yet.

  What to expect
  --------------

  - The C++ QGeoServiceProviderFactory is created at the first use, not by
    'QGeoServiceProviderFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoServiceProviderFactory back gives a copy the
    ritual made for Python, in a new cute QGeoServiceProviderFactory.
  - Each name of Qt's QGeoServiceProviderFactory that has no cute function
    yet, 'createGeocodingManagerEngine', 'createMappingManagerEngine',
    'createPlaceManagerEngine', 'createRoutingManagerEngine', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoServiceProviderFactory'

  #  A C++ QGeoServiceProviderFactory Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoServiceProviderFactory'

  #  The functions Qt calls itself that QGeoServiceProviderFactory is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'createGeocodingManagerEngine': (
          'QGeoCodingManagerEngine '
          '*QGeoServiceProviderFactory::createGeocodingManagerEngine(const '
          'QVariantMap &, QGeoServiceProvider::Error *, QString *) const',
      ),
      'createMappingManagerEngine': (
          'QGeoMappingManagerEngine '
          '*QGeoServiceProviderFactory::createMappingManagerEngine(const '
          'QVariantMap &, QGeoServiceProvider::Error *, QString *) const',
      ),
      'createRoutingManagerEngine': (
          'QGeoRoutingManagerEngine '
          '*QGeoServiceProviderFactory::createRoutingManagerEngine(const '
          'QVariantMap &, QGeoServiceProvider::Error *, QString *) const',
      ),
      'createPlaceManagerEngine': (
          'QPlaceManagerEngine '
          '*QGeoServiceProviderFactory::createPlaceManagerEngine(const '
          'QVariantMap &, QGeoServiceProvider::Error *, QString *) const',
      ),
  }

  #  The functions Qt calls itself that QGeoServiceProviderFactory is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setQmlEngine': (
          ('_ZN26QGeoServiceProviderFactory12setQmlEngineEP10QQmlEngine',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlEngine'),
           )),
      ),
  }

  #  Qt's '~QGeoServiceProviderFactory()'. Naming it makes this a value
  #  class: Python owns every C++ QGeoServiceProviderFactory behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QGeoServiceProviderFactoryD1Ev'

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

  @overload(QQmlEngine)
  @overload(NoneType)
  def setQmlEngine(self, engine: Optional[QQmlEngine]) -> None:
    """
    Calls Qt's 'void QGeoServiceProviderFactory::setQmlEngine(QQmlEngine
    *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderfactory.html#setQmlEngine

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGeoServiceProviderFactory::setQmlEngine(QQmlEngine *engine)
    ritual = (
        'ritual_ZN26QGeoServiceProviderFactory12setQmlEngineEP10QQmlEngine')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QGeoServiceProviderFactory12setQmlEngineEP10QQmlE'
          'ngine')
    self.uglySide.call(ritual, self._addressOf(engine))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoServiceProviderFactory:
    """
    Gives a new QGeoServiceProviderFactory made by Qt's copy constructor: a
    C++ QGeoServiceProviderFactory of its own, which Python owns, holding
    what this one holds.
    """
    return QGeoServiceProviderFactory(self)

  def __deepcopy__(self, memo: dict) -> QGeoServiceProviderFactory:
    """As '__copy__': C++ copies a QGeoServiceProviderFactory whole."""
    return QGeoServiceProviderFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoServiceProviderFactory::QGeoServiceProviderFactory()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderfactory.html
    """
    #  QGeoServiceProviderFactory::QGeoServiceProviderFactory()
    self._noteCreation(QGeoServiceProviderFactory, lambda: Rituals.call(
        'ritual_ZN26QGeoServiceProviderFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoServiceProviderFactory) -> None:
    """
    Notes what was given, for Qt's
    'QGeoServiceProviderFactory::QGeoServiceProviderFactory(const
    QGeoServiceProviderFactory &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderfactory.html

    Parameters
    ----------

    other : QGeoServiceProviderFactory
      Passed on as a value: Qt reads the C++ QGeoServiceProviderFactory,
      which stays Python's own.
    """
    #  QGeoServiceProviderFactory::QGeoServiceProviderFactory(const
    #      QGeoServiceProviderFactory &other)
    self._noteCreation(QGeoServiceProviderFactory, lambda: Rituals.call(
        'ritual_ZN26QGeoServiceProviderFactoryC1ERKS_', self._valueOf(other),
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
  def createGeocodingManagerEngine(*__, **_) -> Never:
    """
    Qt's 'QGeoCodingManagerEngine
    *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
    QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
    *errorString) const': names 'QGeoServiceProvider::Error', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderFactory.createGeocodingManagerEngine' has no "
        "cute function yet. Qt's 'QGeoCodingManagerEngine "
        "*QGeoServiceProviderFactory::createGeocodingManagerEngine(const "
        "QVariantMap &parameters, QGeoServiceProvider::Error *error, "
        "QString *errorString) const': names 'QGeoServiceProvider::Error', "
        "which has no cute class yet.")

  @staticmethod
  def createMappingManagerEngine(*__, **_) -> Never:
    """
    Qt's 'QGeoMappingManagerEngine
    *QGeoServiceProviderFactory::createMappingManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': names 'QGeoServiceProvider::Error', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderFactory.createMappingManagerEngine' has no "
        "cute function yet. Qt's 'QGeoMappingManagerEngine "
        "*QGeoServiceProviderFactory::createMappingManagerEngine(const "
        "QVariantMap &parameters, QGeoServiceProvider::Error *error, "
        "QString *errorString) const': names 'QGeoServiceProvider::Error', "
        "which has no cute class yet.")

  @staticmethod
  def createPlaceManagerEngine(*__, **_) -> Never:
    """
    Qt's 'QPlaceManagerEngine
    *QGeoServiceProviderFactory::createPlaceManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': names 'QGeoServiceProvider::Error', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderFactory.createPlaceManagerEngine' has no cute "
        "function yet. Qt's 'QPlaceManagerEngine "
        "*QGeoServiceProviderFactory::createPlaceManagerEngine(const "
        "QVariantMap &parameters, QGeoServiceProvider::Error *error, "
        "QString *errorString) const': names 'QGeoServiceProvider::Error', "
        "which has no cute class yet.")

  @staticmethod
  def createRoutingManagerEngine(*__, **_) -> Never:
    """
    Qt's 'QGeoRoutingManagerEngine
    *QGeoServiceProviderFactory::createRoutingManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': names 'QGeoServiceProvider::Error', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderFactory.createRoutingManagerEngine' has no "
        "cute function yet. Qt's 'QGeoRoutingManagerEngine "
        "*QGeoServiceProviderFactory::createRoutingManagerEngine(const "
        "QVariantMap &parameters, QGeoServiceProvider::Error *error, "
        "QString *errorString) const': names 'QGeoServiceProvider::Error', "
        "which has no cute class yet.")
