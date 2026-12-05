"""
QBarSetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/qbarset_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QBarSetPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF
  from . import QBarSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBarSet = WAIT['QtCharts:QBarSet']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBarSetPrivate(QObject):
  """
  The cute side of Qt's QBarSetPrivate: a plain Python object standing in
  front of one C++ QBarSetPrivate.

  It is built on the cute 'QObject', as Qt's QBarSetPrivate is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QBarSetPrivate that has a ritual and that Python can
  call so far, 18 names in all: 'metaObject', 'tr', 'append', 'insert',
  'remove', 'replace', 'pos', 'value', 'setVisualsDirty', 'visualsDirty',
  'setLabelsDirty', 'labelsDirty', 'setBarSelected', 'isBarSelected',
  'updatedBars', 'valueChanged', 'valueAdded', 'valueRemoved'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QBarSetPrivate that Python can read are attributes, 11 in all: 'q_ptr',
  'm_label', 'm_values', 'm_selectedBars', 'm_pen', 'm_brush',
  'm_labelBrush', 'm_labelFont', 'm_selectedColor', 'm_visualsDirty',
  'm_labelsDirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QBarSetPrivate::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QBarSetPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QBarSetPrivate::~QBarSetPrivate()': the destructor: Python never
    removes a C++ QBarSetPrivate.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QBarSetPrivate is created at the first use, not by
    'QBarSetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBarSetPrivate.
  - Qt tells when it has removed the C++ QBarSetPrivate. Every call on the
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
    Calls Qt's 'QString QBarSetPrivate::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#tr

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
    #  QString QBarSetPrivate::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCharts', 'ritual_ZN14QBarSetPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBarSetPrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtCharts'
  #  The signals Qt declares in QBarSetPrivate, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'updatedBars', 'valueChanged', 'valueAdded', 'valueRemoved',
  )

  #  A C++ QBarSetPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBarSetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBarSetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_label = Field()
  m_values = Field()
  m_selectedBars = Field()
  m_pen = Field()
  m_brush = Field()
  m_labelBrush = Field()
  m_labelFont = Field()
  m_selectedColor = Field()
  m_visualsDirty = Field()
  m_labelsDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QBarSet]:
    """
    Reads Qt's data member 'QBarSet * QBarSetPrivate::q_ptr'.
    """
    #  reads the data member QBarSet *const QBarSetPrivate::q_ptr
    address = self.uglySide.call('ritual_get_14QBarSetPrivate5q_ptr')
    from . import QBarSet
    return QBarSet._cuteAt(address)

  @m_label.GET
  def _getM_label(self) -> str:
    """
    Reads Qt's data member 'QString QBarSetPrivate::m_label'.
    """
    #  reads the data member QString QBarSetPrivate::m_label
    return self.uglySide.call('ritual_get_14QBarSetPrivate7m_label')

  @m_values.GET
  def _getM_values(self) -> QList[QPointF]:
    """
    Reads Qt's data member 'QList<QPointF> QBarSetPrivate::m_values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QBarSetPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPointF> QBarSetPrivate::m_values
    address = self.uglySide.call('ritual_get_14QBarSetPrivate8m_values')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteInside(address, self)

  @m_selectedBars.GET
  def _getM_selectedBars(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int> QBarSetPrivate::m_selectedBars' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QBarSetPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSet<int> QBarSetPrivate::m_selectedBars
    address = self.uglySide.call(
        'ritual_get_14QBarSetPrivate14m_selectedBars',
    )
    return QSet[int]._cuteInside(address, self)

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QBarSetPrivate::m_pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QBarSetPrivate::m_pen
    address = self.uglySide.call('ritual_get_14QBarSetPrivate5m_pen')
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QBarSetPrivate::m_brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QBarSetPrivate::m_brush
    address = self.uglySide.call('ritual_get_14QBarSetPrivate7m_brush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_labelBrush.GET
  def _getM_labelBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QBarSetPrivate::m_labelBrush' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QBarSetPrivate::m_labelBrush
    address = self.uglySide.call('ritual_get_14QBarSetPrivate12m_labelBrush')
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_labelFont.GET
  def _getM_labelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QBarSetPrivate::m_labelFont' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QBarSetPrivate::m_labelFont
    address = self.uglySide.call('ritual_get_14QBarSetPrivate11m_labelFont')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_selectedColor.GET
  def _getM_selectedColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QBarSetPrivate::m_selectedColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBarSetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QBarSetPrivate::m_selectedColor
    address = self.uglySide.call(
        'ritual_get_14QBarSetPrivate15m_selectedColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_visualsDirty.GET
  def _getM_visualsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QBarSetPrivate::m_visualsDirty'.
    """
    #  reads the data member bool QBarSetPrivate::m_visualsDirty
    return self.uglySide.call('ritual_get_14QBarSetPrivate14m_visualsDirty')

  @m_labelsDirty.GET
  def _getM_labelsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QBarSetPrivate::m_labelsDirty'.
    """
    #  reads the data member bool QBarSetPrivate::m_labelsDirty
    return self.uglySide.call('ritual_get_14QBarSetPrivate13m_labelsDirty')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QBarSetPrivate::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QBarSetPrivate::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QBarSetPrivate10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def visualsDirty(self) -> bool:
    """
    Calls Qt's 'bool QBarSetPrivate::visualsDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#visualsDirty
    """
    #  bool QBarSetPrivate::visualsDirty() const
    return self.uglySide.call('ritual_ZNK14QBarSetPrivate12visualsDirtyEv')

  def labelsDirty(self) -> bool:
    """
    Calls Qt's 'bool QBarSetPrivate::labelsDirty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#labelsDirty
    """
    #  bool QBarSetPrivate::labelsDirty() const
    return self.uglySide.call('ritual_ZNK14QBarSetPrivate11labelsDirtyEv')

  @overload(int)
  def isBarSelected(self, index: int) -> bool:
    """
    Calls Qt's 'bool QBarSetPrivate::isBarSelected(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#isBarSelected

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QBarSetPrivate::isBarSelected(int index) const
    return self.uglySide.call(
        'ritual_ZNK14QBarSetPrivate13isBarSelectedEi', index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_label.SET
  def _setM_label(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBarSetPrivate::m_label'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_label', value, str)
    #  writes the data member QString QBarSetPrivate::m_label
    self.uglySide.call('ritual_set_14QBarSetPrivate7m_label', value)

  @m_values.SET
  def _setM_values(self, value: QList[QPointF]) -> None:
    """
    Writes Qt's data member 'QList<QPointF> QBarSetPrivate::m_values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if isinstance(value, (list, tuple)):
      value = QList[QPointF](value)
    if not isinstance(value, QList[QPointF]):
      raise TypeException('m_values', value, QList[QPointF])
    #  writes the data member QList<QPointF> QBarSetPrivate::m_values
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate8m_values', self._valueOf(value),
    )

  @m_selectedBars.SET
  def _setM_selectedBars(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int> QBarSetPrivate::m_selectedBars'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('m_selectedBars', value, QSet[int])
    #  writes the data member QSet<int> QBarSetPrivate::m_selectedBars
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate14m_selectedBars', self._valueOf(value),
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QBarSetPrivate::m_pen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QBarSetPrivate::m_pen
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate5m_pen', self._valueOf(value),
    )

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QBarSetPrivate::m_brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush QBarSetPrivate::m_brush
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate7m_brush', self._valueOf(value),
    )

  @m_labelBrush.SET
  def _setM_labelBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QBarSetPrivate::m_labelBrush'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_labelBrush', value, QBrush)
    #  writes the data member QBrush QBarSetPrivate::m_labelBrush
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate12m_labelBrush', self._valueOf(value),
    )

  @m_labelFont.SET
  def _setM_labelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QBarSetPrivate::m_labelFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_labelFont', value, QFont)
    #  writes the data member QFont QBarSetPrivate::m_labelFont
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate11m_labelFont', self._valueOf(value),
    )

  @m_selectedColor.SET
  def _setM_selectedColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QBarSetPrivate::m_selectedColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_selectedColor', value, QColor)
    #  writes the data member QColor QBarSetPrivate::m_selectedColor
    self.uglySide.call(
        'ritual_set_14QBarSetPrivate15m_selectedColor', self._valueOf(value),
    )

  @m_visualsDirty.SET
  def _setM_visualsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBarSetPrivate::m_visualsDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visualsDirty', value, bool)
    #  writes the data member bool QBarSetPrivate::m_visualsDirty
    self.uglySide.call('ritual_set_14QBarSetPrivate14m_visualsDirty', value)

  @m_labelsDirty.SET
  def _setM_labelsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBarSetPrivate::m_labelsDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsDirty', value, bool)
    #  writes the data member bool QBarSetPrivate::m_labelsDirty
    self.uglySide.call('ritual_set_14QBarSetPrivate13m_labelsDirty', value)

  @overload(bool)
  def setVisualsDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::setVisualsDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbarsetprivate.html#setVisualsDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QBarSetPrivate::setVisualsDirty(bool dirty)
    self.uglySide.call('ritual_ZN14QBarSetPrivate15setVisualsDirtyEb', dirty)

  @overload(bool)
  def setLabelsDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::setLabelsDirty(bool dirty)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#setLabelsDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QBarSetPrivate::setLabelsDirty(bool dirty)
    self.uglySide.call('ritual_ZN14QBarSetPrivate14setLabelsDirtyEb', dirty)

  @overload(int, bool, bool)
  def setBarSelected(
      self,
      index: int,
      selected: bool,
      callSignal: bool,
  ) -> bool:
    """
    Calls Qt's 'void QBarSetPrivate::setBarSelected(int index, bool selected,
    bool &callSignal)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#setBarSelected

    Parameters
    ----------

    index : int
      Passed on as it is.

    selected : bool
      Passed on as it is.

    callSignal : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    bool
      What Qt left in 'callSignal', in that order.
    """
    #  void QBarSetPrivate::setBarSelected(int index, bool selected, bool
    #      &callSignal)
    callSignal = ctypes.c_bool(callSignal)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate14setBarSelectedEibRb',
        index, selected, ctypes.addressof(callSignal),
    )
    return callSignal.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QBarSet)
  @overload(str, NoneType)
  def __init__(self, label: str, parent: Optional[QBarSet]) -> None:
    """
    Notes what was given, for Qt's 'QBarSetPrivate::QBarSetPrivate(const
    QString label, QBarSet *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#QBarSetPrivate

    Parameters
    ----------

    label : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QBarSet]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QBarSetPrivate::QBarSetPrivate(const QString label, QBarSet *parent)
    self._noteCreation(QBarSetPrivate, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN14QBarSetPrivateC1E7QStringP7QBarSet',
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

  @overload(QPointF)
  def append(self, value: QPointF) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::append(QPointF value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#append

    Parameters
    ----------

    value : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QBarSetPrivate::append(QPointF value)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6appendE7QPointF',
        self._valueOf(value, 'QPointF'),
    )

  @overload(QList[QPointF])
  def append(self, values: QList[QPointF]) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::append(const QList<QPointF> &values)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#append

    Parameters
    ----------

    values : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBarSetPrivate::append(const QList<QPointF> &values)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6appendERK5QListI7QPointFE',
        self._valueOf(values),
    )

  @overload(QList[float])
  def append(self, values: QList[float]) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::append(const QList<qreal> &values)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#append

    Parameters
    ----------

    values : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QBarSetPrivate::append(const QList<qreal> &values)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6appendERK5QListIdE',
        self._valueOf(values),
    )

  @overload(int, float)
  def insert(self, index: int, value: float) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::insert(const int index, const qreal
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QBarSetPrivate::insert(const int index, const qreal value)
    self.uglySide.call('ritual_ZN14QBarSetPrivate6insertEid', index, value)

  @overload(int, QPointF)
  def insert(self, index: int, value: QPointF) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::insert(const int index, const QPointF
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#insert

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QBarSetPrivate::insert(const int index, const QPointF value)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6insertEi7QPointF',
        index, self._valueOf(value, 'QPointF'),
    )

  @overload(int, int)
  def remove(self, index: int, count: int) -> int:
    """
    Calls Qt's 'int QBarSetPrivate::remove(const int index, const int
    count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#remove

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  int QBarSetPrivate::remove(const int index, const int count)
    return self.uglySide.call(
        'ritual_ZN14QBarSetPrivate6removeEii', index, count,
    )

  @overload(int, float)
  def replace(self, index: int, value: float) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::replace(const int index, const qreal
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#replace

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : float
      Passed on as it is.
    """
    #  void QBarSetPrivate::replace(const int index, const qreal value)
    self.uglySide.call('ritual_ZN14QBarSetPrivate7replaceEid', index, value)

  @overload(int)
  def pos(self, index: int) -> float:
    """
    Calls Qt's 'qreal QBarSetPrivate::pos(const int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#pos

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  qreal QBarSetPrivate::pos(const int index)
    return self.uglySide.call('ritual_ZN14QBarSetPrivate3posEi', index)

  @overload(int)
  def value(self, index: int) -> float:
    """
    Calls Qt's 'qreal QBarSetPrivate::value(const int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  qreal QBarSetPrivate::value(const int index)
    return self.uglySide.call('ritual_ZN14QBarSetPrivate5valueEi', index)

  def updatedBars(self) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::updatedBars()'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#updatedBars
    """
    #  void QBarSetPrivate::updatedBars()
    self.uglySide.call('ritual_ZN14QBarSetPrivate11updatedBarsEv')

  @overload(int)
  def valueChanged(self, index: int) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::valueChanged(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#valueChanged

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QBarSetPrivate::valueChanged(int index)
    self.uglySide.call('ritual_ZN14QBarSetPrivate12valueChangedEi', index)

  @overload(int, int)
  def valueAdded(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::valueAdded(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#valueAdded

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QBarSetPrivate::valueAdded(int index, int count)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate10valueAddedEii', index, count,
    )

  @overload(int, int)
  def valueRemoved(self, index: int, count: int) -> None:
    """
    Calls Qt's 'void QBarSetPrivate::valueRemoved(int index, int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qbarsetprivate.html#valueRemoved

    Parameters
    ----------

    index : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QBarSetPrivate::valueRemoved(int index, int count)
    self.uglySide.call(
        'ritual_ZN14QBarSetPrivate12valueRemovedEii', index, count,
    )
