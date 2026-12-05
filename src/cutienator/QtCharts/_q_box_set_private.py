"""
QBoxSetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qboxset_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QBoxSetPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QBoxSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBoxSet = WAIT['QBoxSet']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBoxSetPrivate(QObject):
  """
  The cute side of Qt's QBoxSetPrivate: a plain Python object standing in
  front of one C++ QBoxSetPrivate.

  It is built on the cute 'QObject', as Qt's QBoxSetPrivate is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBoxSetPrivate that has a ritual and that Python can
  call so far, 9 names in all: 'metaObject', 'tr', 'append', 'clear',
  'setValue', 'value', 'restructuredBox', 'updatedBox', 'updatedLayout'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QBoxSetPrivate that Python can read are attributes, 9 in all: 'q_ptr',
  'm_label', 'm_valuesCount', 'm_appendCount', 'm_pen', 'm_brush',
  'm_labelBrush', 'm_labelFont', 'm_series'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBoxSetPrivate::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QBoxSetPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QBoxSetPrivate::~QBoxSetPrivate()': the destructor: Python never
    removes a C++ QBoxSetPrivate.

  What has no ritual
  ------------------

  3 of the 17 functions Qt declares: 2 not a gap; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QBoxSetPrivate is created at the first use, not by
    'QBoxSetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBoxSetPrivate.
  - Qt tells when it has removed the C++ QBoxSetPrivate. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QBoxSetPrivate that has no cute function yet, 'remove',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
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
    Calls Qt's 'QString QBoxSetPrivate::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#tr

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
    #  QString QBoxSetPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN14QBoxSetPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBoxSetPrivate'
  #  The signals Qt declares in QBoxSetPrivate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('restructuredBox', 'updatedBox', 'updatedLayout')

  #  A C++ QBoxSetPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBoxSetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBoxSetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_label = Field()
  m_valuesCount = Field()
  m_appendCount = Field()
  m_pen = Field()
  m_brush = Field()
  m_labelBrush = Field()
  m_labelFont = Field()
  m_series = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QBoxSet]:
    """
    Reads Qt's data member 'const QBoxSet * QBoxSetPrivate::q_ptr'.
    """
    #  reads the data member const QBoxSet * QBoxSetPrivate::q_ptr
    address = self.uglySide.call('ritual_get_14QBoxSetPrivate5q_ptr')
    from . import QBoxSet
    return QBoxSet._cuteAt(address)

  @m_label.GET
  def _getM_label(self) -> str:
    """
    Reads Qt's data member 'QString QBoxSetPrivate::m_label'.
    """
    #  reads the data member QString QBoxSetPrivate::m_label
    return self.uglySide.call('ritual_get_14QBoxSetPrivate7m_label')

  @m_valuesCount.GET
  def _getM_valuesCount(self) -> int:
    """
    Reads Qt's data member 'int QBoxSetPrivate::m_valuesCount'.
    """
    #  reads the data member const int QBoxSetPrivate::m_valuesCount
    return self.uglySide.call('ritual_get_14QBoxSetPrivate13m_valuesCount')

  @m_appendCount.GET
  def _getM_appendCount(self) -> int:
    """
    Reads Qt's data member 'int QBoxSetPrivate::m_appendCount'.
    """
    #  reads the data member int QBoxSetPrivate::m_appendCount
    return self.uglySide.call('ritual_get_14QBoxSetPrivate13m_appendCount')

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QBoxSetPrivate::m_pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBoxSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QBoxSetPrivate::m_pen
    address = self.uglySide.call('ritual_get_14QBoxSetPrivate5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QBoxSetPrivate::m_brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBoxSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QBoxSetPrivate::m_brush
    address = self.uglySide.call('ritual_get_14QBoxSetPrivate7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_labelBrush.GET
  def _getM_labelBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QBoxSetPrivate::m_labelBrush' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBoxSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QBoxSetPrivate::m_labelBrush
    address = self.uglySide.call('ritual_get_14QBoxSetPrivate12m_labelBrush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_labelFont.GET
  def _getM_labelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QBoxSetPrivate::m_labelFont' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QBoxSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QBoxSetPrivate::m_labelFont
    address = self.uglySide.call('ritual_get_14QBoxSetPrivate11m_labelFont')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_series.GET
  def _getM_series(self) -> Optional[QBoxPlotSeriesPrivate]:
    """
    Reads Qt's data member 'QBoxPlotSeriesPrivate *
    QBoxSetPrivate::m_series'.
    """
    #  reads the data member QBoxPlotSeriesPrivate * QBoxSetPrivate::m_series
    address = self.uglySide.call('ritual_get_14QBoxSetPrivate8m_series')
    from . import QBoxPlotSeriesPrivate
    return QBoxPlotSeriesPrivate._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBoxSetPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBoxSetPrivate::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QBoxSetPrivate10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QBoxSet) -> None:
    """
    Writes Qt's data member 'const QBoxSet * QBoxSetPrivate::q_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QBoxSet
    if not isinstance(value, (QBoxSet, NoneType)):
      raise TypeException('q_ptr', value, QBoxSet, NoneType)
    #  writes the data member const QBoxSet * QBoxSetPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_14QBoxSetPrivate5q_ptr', self._addressOf(value),
    )

  @m_label.SET
  def _setM_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBoxSetPrivate::m_label'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_label', value, str)
    #  writes the data member QString QBoxSetPrivate::m_label
    self.uglySide.call('ritual_set_14QBoxSetPrivate7m_label', value)

  @m_appendCount.SET
  def _setM_appendCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QBoxSetPrivate::m_appendCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_appendCount', value, int)
    #  writes the data member int QBoxSetPrivate::m_appendCount
    self.uglySide.call('ritual_set_14QBoxSetPrivate13m_appendCount', value)

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QBoxSetPrivate::m_pen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QBoxSetPrivate::m_pen
    self.uglySide.call(
        'ritual_set_14QBoxSetPrivate5m_pen', self._valueOf(value),
    )

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QBoxSetPrivate::m_brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush QBoxSetPrivate::m_brush
    self.uglySide.call(
        'ritual_set_14QBoxSetPrivate7m_brush', self._valueOf(value),
    )

  @m_labelBrush.SET
  def _setM_labelBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QBoxSetPrivate::m_labelBrush'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_labelBrush', value, QBrush)
    #  writes the data member QBrush QBoxSetPrivate::m_labelBrush
    self.uglySide.call(
        'ritual_set_14QBoxSetPrivate12m_labelBrush', self._valueOf(value),
    )

  @m_labelFont.SET
  def _setM_labelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QBoxSetPrivate::m_labelFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_labelFont', value, QFont)
    #  writes the data member QFont QBoxSetPrivate::m_labelFont
    self.uglySide.call(
        'ritual_set_14QBoxSetPrivate11m_labelFont', self._valueOf(value),
    )

  @m_series.SET
  def _setM_series(self, value: QBoxPlotSeriesPrivate) -> None:
    """
    Writes Qt's data member 'QBoxPlotSeriesPrivate *
    QBoxSetPrivate::m_series'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QBoxPlotSeriesPrivate
    if not isinstance(value, (QBoxPlotSeriesPrivate, NoneType)):
      raise TypeException('m_series', value, QBoxPlotSeriesPrivate, NoneType)
    #  writes the data member QBoxPlotSeriesPrivate *
    #      QBoxSetPrivate::m_series
    self.uglySide.call(
        'ritual_set_14QBoxSetPrivate8m_series', self._addressOf(value),
    )

  @overload(int, float)
  def setValue(self, index: int, value: float) -> None:
    """
    Calls Qt's 'void QBoxSetPrivate::setValue(const int index, const qreal
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#setValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QBoxSetPrivate::setValue(const int index, const qreal value)
    self.uglySide.call('ritual_ZN14QBoxSetPrivate8setValueEid', index, value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QBoxSet)
  @overload(str, NoneType)
  def __init__(self, label: str, parent: Optional[QBoxSet]) -> None:
    """
    Notes what was given, for Qt's 'QBoxSetPrivate::QBoxSetPrivate(const
    QString label, QBoxSet *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#QBoxSetPrivate

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QBoxSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QBoxSetPrivate::QBoxSetPrivate(const QString label, QBoxSet *parent)
    self._noteCreation(QBoxSetPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN14QBoxSetPrivateC1E7QStringP7QBoxSet',
        label, self._addressOf(parent),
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

  @overload(float)
  def append(self, value: float) -> bool:
    """
    Calls Qt's 'bool QBoxSetPrivate::append(qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#append

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  bool QBoxSetPrivate::append(qreal value)
    return self.uglySide.call('ritual_ZN14QBoxSetPrivate6appendEd', value)

  @overload(QList[float])
  def append(self, values: QList[float]) -> bool:
    """
    Calls Qt's 'bool QBoxSetPrivate::append(const QList<qreal> &values)'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#append

    Parameters
    ----------

    values : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QBoxSetPrivate::append(const QList<qreal> &values)
    return self.uglySide.call(
        'ritual_ZN14QBoxSetPrivate6appendERK5QListIdE',
        self._valueOf(values),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QBoxSetPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#clear
    """
    #  void QBoxSetPrivate::clear()
    self.uglySide.call('ritual_ZN14QBoxSetPrivate5clearEv')

  @overload(int)
  def value(self, index: int) -> float:
    """
    Calls Qt's 'qreal QBoxSetPrivate::value(const int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  qreal QBoxSetPrivate::value(const int index)
    return self.uglySide.call('ritual_ZN14QBoxSetPrivate5valueEi', index)

  def restructuredBox(self) -> None:
    """
    Calls Qt's 'void QBoxSetPrivate::restructuredBox()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qboxsetprivate.html#restructuredBox
    """
    #  void QBoxSetPrivate::restructuredBox()
    self.uglySide.call('ritual_ZN14QBoxSetPrivate15restructuredBoxEv')

  def updatedBox(self) -> None:
    """
    Calls Qt's 'void QBoxSetPrivate::updatedBox()'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#updatedBox
    """
    #  void QBoxSetPrivate::updatedBox()
    self.uglySide.call('ritual_ZN14QBoxSetPrivate10updatedBoxEv')

  def updatedLayout(self) -> None:
    """
    Calls Qt's 'void QBoxSetPrivate::updatedLayout()'.

    Qt's own words: https://doc.qt.io/qt-6/qboxsetprivate.html#updatedLayout
    """
    #  void QBoxSetPrivate::updatedLayout()
    self.uglySide.call('ritual_ZN14QBoxSetPrivate13updatedLayoutEv')

  @staticmethod
  def remove(*__, **_) -> Never:
    """
    Qt's 'int QBoxSetPrivate::remove(const int index, const int count)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QBoxSetPrivate.remove' has no cute function yet. Qt's 'int "
        "QBoxSetPrivate::remove(const int index, const int count)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
