"""
QNetworkProxyFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qnetworkproxy.h, Qt 6.12.0. Changes made here are lost, save
#  'queryProxy', written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNetworkProxy, QNetworkProxyQuery
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNetworkProxyQuery = WAIT['QNetworkProxyQuery']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkProxyFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNetworkProxyFactory: a plain Python object standing
  in front of one C++ QNetworkProxyFactory.

  What exists
  -----------

  Every function of Qt's QNetworkProxyFactory that has a ritual and that
  Python can call so far, 6 names in all: 'queryProxy',
  'usesSystemConfiguration', 'setUseSystemConfiguration',
  'setApplicationProxyFactory', 'proxyForQuery', 'systemProxyForQuery'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkProxyFactory::~QNetworkProxyFactory()': the destructor:
    Python never removes a C++ QNetworkProxyFactory.

  What to expect
  --------------

  - The C++ QNetworkProxyFactory is created at the first use, not by
    'QNetworkProxyFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkProxyFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def usesSystemConfiguration() -> bool:
    """
    Calls Qt's 'bool QNetworkProxyFactory::usesSystemConfiguration()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html#usesSystemConfiguration
    """
    #  bool QNetworkProxyFactory::usesSystemConfiguration()
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN20QNetworkProxyFactory23usesSystemConfigurationEv',
    )

  @staticmethod
  @overload(bool)
  def setUseSystemConfiguration(enable: bool) -> None:
    """
    Calls Qt's 'void QNetworkProxyFactory::setUseSystemConfiguration(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QNetworkProxyFactory::setUseSystemConfiguration(bool enable)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN20QNetworkProxyFactory25setUseSystemConfigurationEb',
        enable,
    )

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def setApplicationProxyFactory(
      factory: Optional[QNetworkProxyFactory],
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkProxyFactory::setApplicationProxyFactory(QNetworkProxyFactory
    *factory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html

    Parameters
    ----------

    factory : Optional[QNetworkProxyFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkProxyFactory::setApplicationProxyFactory(
    #      QNetworkProxyFactory *factory)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN20QNetworkProxyFactory26setApplicationProxyFactoryEPS_',
        CuteMixin._addressOf(factory),
    )

  @staticmethod
  @overload(QNetworkProxyQuery)
  def proxyForQuery(query: QNetworkProxyQuery) -> QList[QNetworkProxy]:
    """
    Calls Qt's 'QList<QNetworkProxy>
    QNetworkProxyFactory::proxyForQuery(const QNetworkProxyQuery &query)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html#proxyForQuery

    Parameters
    ----------

    query : QNetworkProxyQuery
      Passed on as a value: Qt reads the C++ QNetworkProxyQuery, which stays
      Python's own.

    Returns
    -------

    QList[QNetworkProxy]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNetworkProxy> QNetworkProxyFactory::proxyForQuery(const
    #      QNetworkProxyQuery &query)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN20QNetworkProxyFactory13proxyForQueryERK18QNetworkProxyQu'
        'ery',
        CuteMixin._valueOf(query),
    )
    from . import QNetworkProxy
    return QList[QNetworkProxy]._cuteOwning(address)

  @staticmethod
  @overload()
  @overload(QNetworkProxyQuery)
  def systemProxyForQuery(
      query: Optional[QNetworkProxyQuery] = None,
  ) -> QList[QNetworkProxy]:
    """
    Calls Qt's 'QList<QNetworkProxy>
    QNetworkProxyFactory::systemProxyForQuery(const QNetworkProxyQuery
    &query)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html#systemProxyForQuery

    Parameters
    ----------

    query : Optional[QNetworkProxyQuery]
      Passed on as a value: Qt reads the C++ QNetworkProxyQuery, which stays
      Python's own. May be left out, as in Qt: a new 'QNetworkProxyQuery()'
      is then passed on.

    Returns
    -------

    QList[QNetworkProxy]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNetworkProxy> QNetworkProxyFactory::systemProxyForQuery(const
    #      QNetworkProxyQuery &query)
    if query is None:
      from . import QNetworkProxyQuery
      query = QNetworkProxyQuery()
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN20QNetworkProxyFactory19systemProxyForQueryERK18QNetworkP'
        'roxyQuery',
        CuteMixin._valueOf(query),
    )
    from . import QNetworkProxy
    return QList[QNetworkProxy]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkProxyFactory'

  #  A C++ QNetworkProxyFactory Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkProxyFactory'

  #  The functions Qt calls itself that QNetworkProxyFactory is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'queryProxy': (
          ('_ZN20QNetworkProxyFactory10queryProxyERK18QNetworkProxyQuery',
           ('address', 'list', 'QList|QtNetwork:QNetworkProxy'),
           (
               ('address', 'value', 'QtNetwork:QNetworkProxyQuery'),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkProxyFactory::QNetworkProxyFactory()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html#QNetworkProxyFactory
    """
    #  QNetworkProxyFactory::QNetworkProxyFactory()
    self._noteCreation(QNetworkProxyFactory, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN20QNetworkProxyFactoryC1Ev',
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

  @overload(QNetworkProxyQuery)
  @AbstractCute
  def queryProxy(self, query: QNetworkProxyQuery) -> QList[QNetworkProxy]:
    """
    Qt's 'QList<QNetworkProxy> QNetworkProxyFactory::queryProxy(const
    QNetworkProxyQuery &query)', an abstract method: a class built on
    QNetworkProxyFactory writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkproxyfactory.html#queryProxy

    Parameters
    ----------

    query : QNetworkProxyQuery
      Passed on as a value: Qt reads the C++ QNetworkProxyQuery, which stays
      Python's own.

    Returns
    -------

    QList[QNetworkProxy]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QNetworkProxyFactory, as 'super().queryProxy(query)': Qt has no
      'queryProxy' of its own to run.
    """
    #  QList<QNetworkProxy> QNetworkProxyFactory::queryProxy(const
    #      QNetworkProxyQuery &query)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNetworkProxyFactory has no 'queryProxy' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN20QNetworkProxyFactory10queryProxyERK18QNetworkProxyQuery',
        self._valueOf(query),
    )
    from . import QNetworkProxy
    return QList[QNetworkProxy]._cuteOwning(address)

  @overload()
  def queryProxy(
      self,
      query: Optional[QNetworkProxyQuery] = None,
  ) -> QList[QNetworkProxy]:
    """
    Calls 'queryProxy' with 'query' left out, as Qt's header lets a program
    do. In a class of a program it calls what the class wrote: a class writes
    the longest form alone.

    Parameters
    ----------

    query : Optional[QNetworkProxyQuery]
      Passed on as a value: Qt reads the C++ QNetworkProxyQuery, which stays
      Python's own. May be left out, as in Qt: a new 'QNetworkProxyQuery()'
      is then passed on.

    Returns
    -------

    QList[QNetworkProxy]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'queryProxy':
      Qt's QNetworkProxyFactory has none of its own to run.
    """
    if query is None:
      from . import QNetworkProxyQuery
      query = QNetworkProxyQuery()
    return self._callFilled(QNetworkProxyFactory, 'queryProxy', query)
