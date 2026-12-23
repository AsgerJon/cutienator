"""
QGeoServiceProviderFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/qgeoserviceproviderfactory.h, Qt 6.12.0. Changes made here are
#  lost, save '__virtual_functions__', '__virtual_left_out__', written by
#  hand on 2026-12-12 (the creating functions of the geocoding, routing and
#  place engines among the virtual functions, and the one of the mapping
#  engine alone left out) and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QString, QVariant
  from ..QtQml import QQmlEngine
  from . import QGeoCodingManagerEngine, QGeoRoutingManagerEngine
  from . import QPlaceManagerEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlEngine = WAIT['QQmlEngine']
  QString = WAIT['QString']
  QVariant = WAIT['QVariant']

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
  that Python can call so far, 4 names in all:
  'createGeocodingManagerEngine', 'createRoutingManagerEngine',
  'createPlaceManagerEngine', 'setQmlEngine'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoServiceProviderFactory::~QGeoServiceProviderFactory()': the
    destructor: Python removes its C++ QGeoServiceProviderFactory by it, and
    has no other use for it.
  - Qt's 'QGeoMappingManagerEngine
    *QGeoServiceProviderFactory::createMappingManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const': not a gap: gives 'QGeoMappingManagerEngine', which Qt keeps out
    of its public API, and cutienator covers that alone.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 not a gap.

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
  - A class of a program built on QGeoServiceProviderFactory may write
    'createGeocodingManagerEngine', 'createRoutingManagerEngine' and
    'createPlaceManagerEngine' anew, in the shape of the cute function of
    each name: 'parameters', a QMap[str, QVariant] standing at Qt's own map,
    read for the call alone; 'error', the address of Qt's
    'QGeoServiceProvider::Error' as an int, None for none; 'errorString',
    the QString standing at Qt's own, None for none. Qt calls what it
    wrote, and takes the engine it gives back, a new one or None: Python
    lets go of it for good, as of any QObject handed to Qt by its address,
    and its cute object lives as long as Qt has not removed it, so the
    program need not hold it. Qt's QGeoServiceProvider hands it to the
    manager it makes, QGeoCodingManager, QGeoRoutingManager or
    QPlaceManager, which makes itself the parent of the engine and removes
    it with itself. Written by hand on 2026-12-12.
  - Such a class cannot write 'createMappingManagerEngine' anew, and is
    refused when it does, as '__virtual_left_out__' says: it gives a
    QGeoMappingManagerEngine, a class Qt keeps out of its public API, which
    no cute class stands for. No road in Qt's public API covers it.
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

  #  A C++ QGeoServiceProviderFactory Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoServiceProviderFactory'

  #  The functions Qt calls itself that QGeoServiceProviderFactory is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'. Written by hand on 2026-12-12: what is left
  #  gives a QGeoMappingManagerEngine, which Qt keeps out of its public API.
  __virtual_left_out__ = {
      'createMappingManagerEngine': (
          'QGeoMappingManagerEngine '
          '*QGeoServiceProviderFactory::createMappingManagerEngine(const '
          'QVariantMap &, QGeoServiceProvider::Error *, QString *) const',
      ),
  }

  #  The functions Qt calls itself that QGeoServiceProviderFactory is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes. The three creating functions
  #  written by hand on 2026-12-12, each in the shape of its cute function:
  #  the error by its address, as an int.
  __virtual_functions__ = {
      'createGeocodingManagerEngine': (
          ('_ZNK26QGeoServiceProviderFactory28createGeocodingManagerEngine'
           'ERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_',
           ('address', 'address', 'QtLocation:QGeoCodingManagerEngine'),
           (
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
               ('address', 'memory', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'createRoutingManagerEngine': (
          ('_ZNK26QGeoServiceProviderFactory26createRoutingManagerEngineER'
           'K4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_',
           ('address', 'address', 'QtLocation:QGeoRoutingManagerEngine'),
           (
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
               ('address', 'memory', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'createPlaceManagerEngine': (
          ('_ZNK26QGeoServiceProviderFactory24createPlaceManagerEngineERK4'
           'QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_',
           ('address', 'address', 'QtLocation:QPlaceManagerEngine'),
           (
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
               ('address', 'memory', ''),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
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

  @overload(QMap[str, QVariant], int, QString)
  @overload(QMap[str, QVariant], int, NoneType)
  @overload(QMap[str, QVariant], NoneType, QString)
  @overload(QMap[str, QVariant], NoneType, NoneType)
  def createGeocodingManagerEngine(
      self,
      parameters: QMap[str, QVariant],
      error: Optional[int],
      errorString: Optional[QString],
  ) -> Optional[QGeoCodingManagerEngine]:
    """
    Calls Qt's 'QGeoCodingManagerEngine
    *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
    QVariantMap &parameters, QGeoServiceProvider::Error *error, QString
    *errorString) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderfactory.html

    Parameters
    ----------

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    error : Optional[int]
      The address of a 'QGeoServiceProvider::Error', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    errorString : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoCodingManagerEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoCodingManagerEngine
    #      *QGeoServiceProviderFactory::createGeocodingManagerEngine(const
    #      QVariantMap &parameters, QGeoServiceProvider::Error *error,
    #      QString *errorString) const
    ritual = (
        'ritual_ZNK26QGeoServiceProviderFactory28createGeocodingManagerEngi'
        'neERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QGeoServiceProviderFactory28createGeocodingManag'
          'erEngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5Error'
          'EPS1_')
    address = self.uglySide.call(
        ritual,
        self._valueOf(parameters), self._anAddress(error),
        self._addressOf(errorString),
    )
    from . import QGeoCodingManagerEngine
    return QGeoCodingManagerEngine._cuteAt(address)

  @overload(QMap[str, QVariant], int, QString)
  @overload(QMap[str, QVariant], int, NoneType)
  @overload(QMap[str, QVariant], NoneType, QString)
  @overload(QMap[str, QVariant], NoneType, NoneType)
  def createRoutingManagerEngine(
      self,
      parameters: QMap[str, QVariant],
      error: Optional[int],
      errorString: Optional[QString],
  ) -> Optional[QGeoRoutingManagerEngine]:
    """
    Calls Qt's 'QGeoRoutingManagerEngine
    *QGeoServiceProviderFactory::createRoutingManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderfactory.html

    Parameters
    ----------

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    error : Optional[int]
      The address of a 'QGeoServiceProvider::Error', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    errorString : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoRoutingManagerEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoRoutingManagerEngine
    #      *QGeoServiceProviderFactory::createRoutingManagerEngine(const
    #      QVariantMap &parameters, QGeoServiceProvider::Error *error,
    #      QString *errorString) const
    ritual = (
        'ritual_ZNK26QGeoServiceProviderFactory26createRoutingManagerEngine'
        'ERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QGeoServiceProviderFactory26createRoutingManager'
          'EngineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEP'
          'S1_')
    address = self.uglySide.call(
        ritual,
        self._valueOf(parameters), self._anAddress(error),
        self._addressOf(errorString),
    )
    from . import QGeoRoutingManagerEngine
    return QGeoRoutingManagerEngine._cuteAt(address)

  @overload(QMap[str, QVariant], int, QString)
  @overload(QMap[str, QVariant], int, NoneType)
  @overload(QMap[str, QVariant], NoneType, QString)
  @overload(QMap[str, QVariant], NoneType, NoneType)
  def createPlaceManagerEngine(
      self,
      parameters: QMap[str, QVariant],
      error: Optional[int],
      errorString: Optional[QString],
  ) -> Optional[QPlaceManagerEngine]:
    """
    Calls Qt's 'QPlaceManagerEngine
    *QGeoServiceProviderFactory::createPlaceManagerEngine(const QVariantMap
    &parameters, QGeoServiceProvider::Error *error, QString *errorString)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderfactory.html

    Parameters
    ----------

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    error : Optional[int]
      The address of a 'QGeoServiceProvider::Error', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    errorString : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlaceManagerEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlaceManagerEngine
    #      *QGeoServiceProviderFactory::createPlaceManagerEngine(const
    #      QVariantMap &parameters, QGeoServiceProvider::Error *error,
    #      QString *errorString) const
    ritual = (
        'ritual_ZNK26QGeoServiceProviderFactory24createPlaceManagerEngineER'
        'K4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK26QGeoServiceProviderFactory24createPlaceManagerEn'
          'gineERK4QMapI7QString8QVariantEPN19QGeoServiceProvider5ErrorEPS1'
          '_')
    address = self.uglySide.call(
        ritual,
        self._valueOf(parameters), self._anAddress(error),
        self._addressOf(errorString),
    )
    from . import QPlaceManagerEngine
    return QPlaceManagerEngine._cuteAt(address)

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
    self._noteCreation(QGeoServiceProviderFactory, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QGeoServiceProviderFactoryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoServiceProviderFactory) -> None:
    """
    Calls Qt's 'QGeoServiceProviderFactory::QGeoServiceProviderFactory(const
    QGeoServiceProviderFactory &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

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
    self._noteCreation(QGeoServiceProviderFactory, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QGeoServiceProviderFactoryC1ERKS_',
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
