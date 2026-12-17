"""
QGeoPositionInfoSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/qgeopositioninfosource.h, Qt 6.12.0. Changes made here are
#  lost, save 'bindablePreferredPositioningMethods',
#  'bindableUpdateInterval', written by hand on 2026-12-04, and
#  'createDefaultSource', 'createSource', written by hand on 2026-12-16, and
#  'requestUpdate', 'lastKnownPosition', written by hand on 2026-12-17, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QBindable, QMetaObject, QVariant
  from . import QGeoPositionInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoPositionInfo = WAIT['QGeoPositionInfo']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoPositionInfoSource(QObject):
  """
  The cute side of Qt's QGeoPositionInfoSource: a plain Python object
  standing in front of one C++ QGeoPositionInfoSource.

  It is built on the cute 'QObject', as Qt's QGeoPositionInfoSource is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoPositionInfoSource that has a ritual and that
  Python can call so far, 24 names in all: 'metaObject', 'tr',
  'setUpdateInterval', 'updateInterval', 'setPreferredPositioningMethods',
  'preferredPositioningMethods', 'lastKnownPosition',
  'supportedPositioningMethods', 'minimumUpdateInterval', 'sourceName',
  'setBackendProperty', 'backendProperty', 'createDefaultSource',
  'createSource', 'availableSources', 'error', 'startUpdates', 'stopUpdates',
  'requestUpdate', 'positionUpdated', 'errorOccurred',
  'supportedPositioningMethodsChanged',
  'bindablePreferredPositioningMethods', 'bindableUpdateInterval'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGeoPositionInfoSource::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QGeoPositionInfoSource::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QGeoPositionInfoSource::~QGeoPositionInfoSource()': the destructor:
    Python never removes a C++ QGeoPositionInfoSource.

  What has no ritual
  ------------------

  4 of the 37 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoPositionInfoSource is created at the first use, not by
    'QGeoPositionInfoSource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoPositionInfoSource.
  - Qt tells when it has removed the C++ QGeoPositionInfoSource. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QGeoPositionInfoSource that has no cute function yet,
    'bindablePreferredPositioningMethods', 'bindableUpdateInterval', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QGeoPositionInfoSource, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Error(CuteNum):
    """
    The enum 'QGeoPositionInfoSource::Error' of Qt, with the 5 names Qt gives
    in it.
    """

    AccessError = Kee[int](0)
    ClosedError = Kee[int](1)
    UnknownSourceError = Kee[int](2)
    NoError = Kee[int](3)
    UpdateTimeoutError = Kee[int](4)

  class PositioningMethod(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QGeoPositionInfoSource::PositioningMethod' of Qt, with
    the 4 names Qt gives in it. Qt names the type of its combinations
    'QGeoPositionInfoSource::PositioningMethods'.
    """

    NoPositioningMethods = 0x0
    SatellitePositioningMethods = 0xff
    NonSatellitePositioningMethods = 0xffffff00
    AllPositioningMethods = 0xffffffff

  PositioningMethods = PositioningMethod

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
    Calls Qt's 'QString QGeoPositionInfoSource::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfosource.html#tr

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
    #  QString QGeoPositionInfoSource::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtPositioning', 'ritual_ZN22QGeoPositionInfoSource2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def createDefaultSource(
      parent: Optional[QObject],
  ) -> Optional[QGeoPositionInfoSource]:
    """
    Calls Qt's 'QGeoPositionInfoSource
    *QGeoPositionInfoSource::createDefaultSource(QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#createDefaultSource

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoPositionInfoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoPositionInfoSource
    #      *QGeoPositionInfoSource::createDefaultSource(QObject *parent)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN22QGeoPositionInfoSource19createDefaultSourceEP7QObject',
        CuteMixin._lentAddressOf(parent),
    )
    return QGeoPositionInfoSource._cuteAt(address)

  @staticmethod
  @overload(QMap[str, QVariant], QObject)
  @overload(QMap[str, QVariant], NoneType)
  def createDefaultSource(
      parameters: QMap[str, QVariant],
      parent: Optional[QObject],
  ) -> Optional[QGeoPositionInfoSource]:
    """
    Calls Qt's 'QGeoPositionInfoSource
    *QGeoPositionInfoSource::createDefaultSource(const QVariantMap
    &parameters, QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#createDefaultSource

    Parameters
    ----------

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoPositionInfoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoPositionInfoSource
    #      *QGeoPositionInfoSource::createDefaultSource(const QVariantMap
    #      &parameters, QObject *parent)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN22QGeoPositionInfoSource19createDefaultSourceERK4QMapI7QS'
        'tring8QVariantEP7QObject',
        CuteMixin._valueOf(parameters), CuteMixin._lentAddressOf(parent),
    )
    return QGeoPositionInfoSource._cuteAt(address)

  @staticmethod
  @overload(str, QObject)
  @overload(str, NoneType)
  def createSource(
      sourceName: str,
      parent: Optional[QObject],
  ) -> Optional[QGeoPositionInfoSource]:
    """
    Calls Qt's 'QGeoPositionInfoSource
    *QGeoPositionInfoSource::createSource(const QString &sourceName, QObject
    *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#createSource

    Parameters
    ----------

    sourceName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoPositionInfoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoPositionInfoSource *QGeoPositionInfoSource::createSource(const
    #      QString &sourceName, QObject *parent)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN22QGeoPositionInfoSource12createSourceERK7QStringP7QObjec'
        't',
        sourceName, CuteMixin._lentAddressOf(parent),
    )
    return QGeoPositionInfoSource._cuteAt(address)

  @staticmethod
  @overload(str, QMap[str, QVariant], QObject)
  @overload(str, QMap[str, QVariant], NoneType)
  def createSource(
      sourceName: str,
      parameters: QMap[str, QVariant],
      parent: Optional[QObject],
  ) -> Optional[QGeoPositionInfoSource]:
    """
    Calls Qt's 'QGeoPositionInfoSource
    *QGeoPositionInfoSource::createSource(const QString &sourceName, const
    QVariantMap &parameters, QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#createSource

    Parameters
    ----------

    sourceName : str
      Passed on as it is: a QString is made of it for the call.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoPositionInfoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoPositionInfoSource *QGeoPositionInfoSource::createSource(const
    #      QString &sourceName, const QVariantMap &parameters, QObject
    #      *parent)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN22QGeoPositionInfoSource12createSourceERK7QStringRK4QMapI'
        'S0_8QVariantEP7QObject',
        sourceName, CuteMixin._valueOf(parameters),
        CuteMixin._lentAddressOf(parent),
    )
    return QGeoPositionInfoSource._cuteAt(address)

  @staticmethod
  def availableSources() -> QStringList:
    """
    Calls Qt's 'QStringList QGeoPositionInfoSource::availableSources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#availableSources

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QGeoPositionInfoSource::availableSources()
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN22QGeoPositionInfoSource16availableSourcesEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPositionInfoSource'
  #  The signals Qt declares in QGeoPositionInfoSource, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'positionUpdated', 'errorOccurred',
      'supportedPositioningMethodsChanged',
  )

  #  A C++ QGeoPositionInfoSource Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoPositionInfoSource'

  #  The functions Qt calls itself that QGeoPositionInfoSource is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'setUpdateInterval': (
          ('_ZN22QGeoPositionInfoSource17setUpdateIntervalEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setPreferredPositioningMethods': (
          ('_ZN22QGeoPositionInfoSource30setPreferredPositioningMethodsE6QF'
           'lagsINS_17PositioningMethodEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtPositioning:QGeoPositionInfoSource.PositioningMethod'),
           )),
      ),
      'lastKnownPosition': (
          ('_ZNK22QGeoPositionInfoSource17lastKnownPositionEb',
           ('address', 'value', 'QtPositioning:QGeoPositionInfo'),
           (
               ('bool', 'number', ''),
           )),
      ),
      'supportedPositioningMethods': (
          ('_ZNK22QGeoPositionInfoSource27supportedPositioningMethodsEv',
           ('int', 'flags',
            'QtPositioning:QGeoPositionInfoSource.PositioningMethod'),
           ()),
      ),
      'minimumUpdateInterval': (
          ('_ZNK22QGeoPositionInfoSource21minimumUpdateIntervalEv',
           ('int', 'number', ''),
           ()),
      ),
      'setBackendProperty': (
          ('_ZN22QGeoPositionInfoSource18setBackendPropertyERK7QStringRK8QV'
           'ariant',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'backendProperty': (
          ('_ZNK22QGeoPositionInfoSource15backendPropertyERK7QString',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('address', 'text', ''),
           )),
      ),
      'error': (
          ('_ZNK22QGeoPositionInfoSource5errorEv',
           ('int', 'enum', 'QtPositioning:QGeoPositionInfoSource.Error'),
           ()),
      ),
      'startUpdates': (
          ('_ZN22QGeoPositionInfoSource12startUpdatesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'stopUpdates': (
          ('_ZN22QGeoPositionInfoSource11stopUpdatesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'requestUpdate': (
          ('_ZN22QGeoPositionInfoSource13requestUpdateEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGeoPositionInfoSource::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGeoPositionInfoSource::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def updateInterval(self) -> int:
    """
    Calls Qt's 'int QGeoPositionInfoSource::updateInterval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#updateInterval
    """
    #  int QGeoPositionInfoSource::updateInterval() const
    return self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource14updateIntervalEv',
    )

  def preferredPositioningMethods(self) -> PositioningMethods:
    """
    Calls Qt's 'PositioningMethods
    QGeoPositionInfoSource::preferredPositioningMethods() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html

    Returns
    -------

    PositioningMethods
      The value standing for the combination Qt gave back.
    """
    #  PositioningMethods
    #      QGeoPositionInfoSource::preferredPositioningMethods() const
    return QGeoPositionInfoSource.PositioningMethods(self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource27preferredPositioningMethodsEv',
    ))

  @overload(bool)
  @AbstractCute
  def lastKnownPosition(
      self,
      fromSatellitePositioningMethodsOnly: bool,
  ) -> QGeoPositionInfo:
    """
    Qt's 'QGeoPositionInfo QGeoPositionInfoSource::lastKnownPosition(bool
    fromSatellitePositioningMethodsOnly) const', an abstract method: a class
    built on QGeoPositionInfoSource writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#lastKnownPosition

    Parameters
    ----------

    fromSatellitePositioningMethodsOnly : bool
      Passed on as it is.

    Returns
    -------

    QGeoPositionInfo
      A new cute QGeoPositionInfo around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as
      'super().lastKnownPosition(fromSatellitePositioningMethodsOnly)': Qt
      has no 'lastKnownPosition' of its own to run.
    """
    #  QGeoPositionInfo QGeoPositionInfoSource::lastKnownPosition(bool
    #      fromSatellitePositioningMethodsOnly) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no 'lastKnownPosition'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource17lastKnownPositionEb',
        fromSatellitePositioningMethodsOnly,
    )
    from . import QGeoPositionInfo
    return QGeoPositionInfo._cuteOwning(address)

  @overload()
  def lastKnownPosition(
      self,
      fromSatellitePositioningMethodsOnly: bool = False,
  ) -> QGeoPositionInfo:
    """
    Calls 'lastKnownPosition' with 'fromSatellitePositioningMethodsOnly' left
    out, as Qt's header lets a program do. In a class of a program it calls
    what the class wrote: a class writes the longest form alone.

    Parameters
    ----------

    fromSatellitePositioningMethodsOnly : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QGeoPositionInfo
      A new cute QGeoPositionInfo around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes
      'lastKnownPosition': Qt's QGeoPositionInfoSource has none of its own to
      run.
    """
    return self._callFilled(
        QGeoPositionInfoSource, 'lastKnownPosition',
        fromSatellitePositioningMethodsOnly)

  @AbstractCute
  def supportedPositioningMethods(self) -> PositioningMethods:
    """
    Qt's 'PositioningMethods
    QGeoPositionInfoSource::supportedPositioningMethods() const', an abstract
    method: a class built on QGeoPositionInfoSource writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html

    Returns
    -------

    PositioningMethods
      The value standing for the combination Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as 'super().supportedPositioningMethods()': Qt
      has no 'supportedPositioningMethods' of its own to run.
    """
    #  PositioningMethods
    #      QGeoPositionInfoSource::supportedPositioningMethods() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no
      'supportedPositioningMethods' of its own: it is an abstract method,
      which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QGeoPositionInfoSource.PositioningMethods(self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource27supportedPositioningMethodsEv',
    ))

  @AbstractCute
  def minimumUpdateInterval(self) -> int:
    """
    Qt's 'int QGeoPositionInfoSource::minimumUpdateInterval() const', an
    abstract method: a class built on QGeoPositionInfoSource writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#minimumUpdateInterval

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as 'super().minimumUpdateInterval()': Qt has no
      'minimumUpdateInterval' of its own to run.
    """
    #  int QGeoPositionInfoSource::minimumUpdateInterval() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no
      'minimumUpdateInterval' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource21minimumUpdateIntervalEv',
    )

  def sourceName(self) -> str:
    """
    Calls Qt's 'QString QGeoPositionInfoSource::sourceName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#sourceName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGeoPositionInfoSource::sourceName() const
    return self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource10sourceNameEv',
    )

  @overload(str)
  def backendProperty(self, name: str) -> QVariant:
    """
    Calls Qt's 'QVariant QGeoPositionInfoSource::backendProperty(const
    QString &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#backendProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QGeoPositionInfoSource::backendProperty(const QString &name)
    #      const
    ritual = 'ritual_ZNK22QGeoPositionInfoSource15backendPropertyERK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK22QGeoPositionInfoSource15backendPropertyERK7QStri'
          'ng')
    address = self.uglySide.call(ritual, name)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @AbstractCute
  def error(self) -> Error:
    """
    Qt's 'Error QGeoPositionInfoSource::error() const', an abstract method: a
    class built on QGeoPositionInfoSource writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfosource.html#error

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as 'super().error()': Qt has no 'error' of its
      own to run.
    """
    #  Error QGeoPositionInfoSource::error() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no 'error' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QGeoPositionInfoSource.Error(self.uglySide.call(
        'ritual_ZNK22QGeoPositionInfoSource5errorEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setUpdateInterval(self, msec: int) -> None:
    """
    Calls Qt's 'void QGeoPositionInfoSource::setUpdateInterval(int msec)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#setUpdateInterval

    Parameters
    ----------

    msec : int
      Passed on as it is.
    """
    #  void QGeoPositionInfoSource::setUpdateInterval(int msec)
    ritual = 'ritual_ZN22QGeoPositionInfoSource17setUpdateIntervalEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QGeoPositionInfoSource17setUpdateIntervalEi'
    self.uglySide.call(ritual, msec)

  @overload(PositioningMethods)
  def setPreferredPositioningMethods(
      self,
      methods: PositioningMethods,
  ) -> None:
    """
    Calls Qt's 'void
    QGeoPositionInfoSource::setPreferredPositioningMethods(PositioningMethods
    methods)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html

    Parameters
    ----------

    methods : PositioningMethods
      Passed on as its number.
    """
    #  void QGeoPositionInfoSource::setPreferredPositioningMethods(
    #      PositioningMethods methods)
    ritual = (
        'ritual_ZN22QGeoPositionInfoSource30setPreferredPositioningMethodsE'
        '6QFlagsINS_17PositioningMethodEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QGeoPositionInfoSource30setPreferredPositioningMe'
          'thodsE6QFlagsINS_17PositioningMethodEE')
    self.uglySide.call(ritual, methods.value)

  @overload(str, QVariant)
  def setBackendProperty(self, name: str, value: QVariant) -> bool:
    """
    Calls Qt's 'bool QGeoPositionInfoSource::setBackendProperty(const QString
    &name, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#setBackendProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QGeoPositionInfoSource::setBackendProperty(const QString &name,
    #      const QVariant &value)
    ritual = (
        'ritual_ZN22QGeoPositionInfoSource18setBackendPropertyERK7QStringRK'
        '8QVariant')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QGeoPositionInfoSource18setBackendPropertyERK7QSt'
          'ringRK8QVariant')
    return self.uglySide.call(ritual, name, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'QGeoPositionInfoSource::QGeoPositionInfoSource(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#QGeoPositionInfoSource

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGeoPositionInfoSource::QGeoPositionInfoSource(QObject *parent)
    self._noteCreation(QGeoPositionInfoSource, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN22QGeoPositionInfoSourceC1EP7QObject',
        self._addressOf(parent),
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

  @AbstractCute
  def startUpdates(self) -> None:
    """
    Qt's 'void QGeoPositionInfoSource::startUpdates()', an abstract method: a
    class built on QGeoPositionInfoSource writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#startUpdates

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as 'super().startUpdates()': Qt has no
      'startUpdates' of its own to run.
    """
    #  void QGeoPositionInfoSource::startUpdates()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no 'startUpdates' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN22QGeoPositionInfoSource12startUpdatesEv')

  @AbstractCute
  def stopUpdates(self) -> None:
    """
    Qt's 'void QGeoPositionInfoSource::stopUpdates()', an abstract method: a
    class built on QGeoPositionInfoSource writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#stopUpdates

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as 'super().stopUpdates()': Qt has no
      'stopUpdates' of its own to run.
    """
    #  void QGeoPositionInfoSource::stopUpdates()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no 'stopUpdates' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN22QGeoPositionInfoSource11stopUpdatesEv')

  @overload(int)
  @AbstractCute
  def requestUpdate(self, timeout: int) -> None:
    """
    Qt's 'void QGeoPositionInfoSource::requestUpdate(int timeout)', an
    abstract method: a class built on QGeoPositionInfoSource writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#requestUpdate

    Parameters
    ----------

    timeout : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSource, as 'super().requestUpdate(timeout)': Qt has no
      'requestUpdate' of its own to run.
    """
    #  void QGeoPositionInfoSource::requestUpdate(int timeout)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSource has no 'requestUpdate' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN22QGeoPositionInfoSource13requestUpdateEi', timeout,
    )

  @overload()
  def requestUpdate(self, timeout: int = 0) -> None:
    """
    Calls 'requestUpdate' with 'timeout' left out, as Qt's header lets a
    program do. In a class of a program it calls what the class wrote: a
    class writes the longest form alone.

    Parameters
    ----------

    timeout : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes
      'requestUpdate': Qt's QGeoPositionInfoSource has none of its own to
      run.
    """
    self._callFilled(QGeoPositionInfoSource, 'requestUpdate', timeout)

  @overload(QGeoPositionInfo)
  def positionUpdated(self, update: QGeoPositionInfo) -> None:
    """
    Calls Qt's 'void QGeoPositionInfoSource::positionUpdated(const
    QGeoPositionInfo &update)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#positionUpdated

    Parameters
    ----------

    update : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.
    """
    #  void QGeoPositionInfoSource::positionUpdated(const QGeoPositionInfo
    #      &update)
    self.uglySide.call(
        'ritual_ZN22QGeoPositionInfoSource15positionUpdatedERK16QGeoPositio'
        'nInfo',
        self._valueOf(update),
    )

  @overload(Error)
  def errorOccurred(self, a0: Error) -> None:
    """
    Calls Qt's 'void
    QGeoPositionInfoSource::errorOccurred(QGeoPositionInfoSource::Error a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html#errorOccurred

    Parameters
    ----------

    a0 : Error
      Passed on as its number.
    """
    #  void QGeoPositionInfoSource::errorOccurred(QGeoPositionInfoSource::
    #      Error a0)
    self.uglySide.call(
        'ritual_ZN22QGeoPositionInfoSource13errorOccurredENS_5ErrorE',
        a0.value,
    )

  def supportedPositioningMethodsChanged(self) -> None:
    """
    Calls Qt's 'void
    QGeoPositionInfoSource::supportedPositioningMethodsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosource.html
    """
    #  void QGeoPositionInfoSource::supportedPositioningMethodsChanged()
    self.uglySide.call(
        'ritual_ZN22QGeoPositionInfoSource34supportedPositioningMethodsChan'
        'gedEv',
    )

  def bindablePreferredPositioningMethods(self) -> QBindable:
    """
    Gives the binding of the property 'preferredPositioningMethods', as Qt's
    'QBindable<PositioningMethods>
    QGeoPositionInfoSource::bindablePreferredPositioningMethods()' does; see
    'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'preferredPositioningMethods')

  def bindableUpdateInterval(self) -> QBindable:
    """
    Gives the binding of the property 'updateInterval', as Qt's
    'QBindable<int> QGeoPositionInfoSource::bindableUpdateInterval()' does;
    see 'QBindable'.
    """
    from ..QtCore import QBindable
    return QBindable(self, 'updateInterval')
