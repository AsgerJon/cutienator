"""
QAbstractDataProxyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qabstractdataproxy_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstractDataProxyPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import QAbstractDataProxy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QAbstract3DSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstract3DSeries = WAIT['QtDataVisualization:QAbstract3DSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractDataProxyPrivate(QObject):
  """
  The cute side of Qt's QAbstractDataProxyPrivate: a plain Python object
  standing in front of one C++ QAbstractDataProxyPrivate.

  It is built on the cute 'QObject', as Qt's QAbstractDataProxyPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractDataProxyPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'series',
  'setSeries'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QAbstractDataProxyPrivate that Python can read are attributes, 3 in all:
  'q_ptr', 'm_type', 'm_series'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractDataProxyPrivate::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QAbstractDataProxyPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractDataProxyPrivate::~QAbstractDataProxyPrivate()': the
    destructor: Python never removes a C++ QAbstractDataProxyPrivate.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 not a gap; 2 leans on
  'QAbstractDataProxyPrivate.

  What to expect
  --------------

  - The C++ QAbstractDataProxyPrivate is created at the first use, not by
    'QAbstractDataProxyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractDataProxyPrivate.
  - Qt tells when it has removed the C++ QAbstractDataProxyPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstractDataProxyPrivate that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractDataProxyPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  A C++ QAbstractDataProxyPrivate Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractDataProxyPrivate'

  #  The functions Qt calls itself that QAbstractDataProxyPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setSeries': (
          ('_ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSeries',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtDataVisualization:QAbstract3DSeries'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractDataProxyPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_type = Field()
  m_series = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QAbstractDataProxy]:
    """
    Reads Qt's data member 'QAbstractDataProxy *
    QAbstractDataProxyPrivate::q_ptr'.
    """
    #  reads the data member QAbstractDataProxy *
    #      QAbstractDataProxyPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_25QAbstractDataProxyPrivate5q_ptr',
    )
    return QAbstractDataProxy._cuteAt(address)

  @m_type.GET
  def _getM_type(self) -> QAbstractDataProxy.DataType:
    """
    Reads Qt's data member 'QAbstractDataProxy::DataType
    QAbstractDataProxyPrivate::m_type'.
    """
    #  reads the data member QAbstractDataProxy::DataType
    #      QAbstractDataProxyPrivate::m_type
    return QAbstractDataProxy.DataType(self.uglySide.call(
        'ritual_get_25QAbstractDataProxyPrivate6m_type',
    ))

  @m_series.GET
  def _getM_series(self) -> Optional[QAbstract3DSeries]:
    """
    Reads Qt's data member 'QAbstract3DSeries *
    QAbstractDataProxyPrivate::m_series'.
    """
    #  reads the data member QAbstract3DSeries *
    #      QAbstractDataProxyPrivate::m_series
    address = self.uglySide.call(
        'ritual_get_25QAbstractDataProxyPrivate8m_series',
    )
    from . import QAbstract3DSeries
    return QAbstract3DSeries._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractDataProxyPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdataproxyprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractDataProxyPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QAbstractDataProxyPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QAbstractDataProxy) -> None:
    """
    Writes Qt's data member 'QAbstractDataProxy *
    QAbstractDataProxyPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstractDataProxy, NoneType)):
      raise TypeException('q_ptr', value, QAbstractDataProxy, NoneType)
    #  writes the data member QAbstractDataProxy *
    #      QAbstractDataProxyPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_25QAbstractDataProxyPrivate5q_ptr',
        self._addressOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: QAbstractDataProxy.DataType) -> None:
    """
    Writes Qt's data member 'QAbstractDataProxy::DataType
    QAbstractDataProxyPrivate::m_type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractDataProxy.DataType):
      raise TypeException('m_type', value, QAbstractDataProxy.DataType)
    #  writes the data member QAbstractDataProxy::DataType
    #      QAbstractDataProxyPrivate::m_type
    self.uglySide.call(
        'ritual_set_25QAbstractDataProxyPrivate6m_type', value.value,
    )

  @m_series.SET
  def _setM_series(self, value: QAbstract3DSeries) -> None:
    """
    Writes Qt's data member 'QAbstract3DSeries *
    QAbstractDataProxyPrivate::m_series'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstract3DSeries
    if not isinstance(value, (QAbstract3DSeries, NoneType)):
      raise TypeException('m_series', value, QAbstract3DSeries, NoneType)
    #  writes the data member QAbstract3DSeries *
    #      QAbstractDataProxyPrivate::m_series
    self.uglySide.call(
        'ritual_set_25QAbstractDataProxyPrivate8m_series',
        self._addressOf(value),
    )

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def setSeries(self, series: Optional[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void QAbstractDataProxyPrivate::setSeries(QAbstract3DSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdataproxyprivate.html#setSeries

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractDataProxyPrivate::setSeries(QAbstract3DSeries *series)
    ritual = (
        'ritual_ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3DSerie'
        's')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QAbstractDataProxyPrivate9setSeriesEP17QAbstract3'
          'DSeries')
    self.uglySide.call(ritual, self._addressOf(series))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QAbstractDataProxyPrivate::QAbstractDataProxyPrivate(QAbstractDataProxy
    *q, QAbstractDataProxy::DataType type)': leans on
    'QAbstractDataProxyPrivate::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractDataProxyPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QAbstractDataProxyPrivate::QAbstractDataProxyPrivate(QAbstractData"
        "Proxy *q, QAbstractDataProxy::DataType type)': leans on "
        "'QAbstractDataProxyPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def series(self) -> Optional[QAbstract3DSeries]:
    """
    Calls Qt's 'QAbstract3DSeries *QAbstractDataProxyPrivate::series()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdataproxyprivate.html#series

    Returns
    -------

    Optional[QAbstract3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstract3DSeries *QAbstractDataProxyPrivate::series()
    address = self.uglySide.call(
        'ritual_ZN25QAbstractDataProxyPrivate6seriesEv',
    )
    from . import QAbstract3DSeries
    return QAbstract3DSeries._cuteAt(address)
