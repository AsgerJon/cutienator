"""
QValue3DAxisFormatterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qvalue3daxisformatter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QValue3DAxisFormatterPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QValue3DAxisFormatter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QValue3DAxisFormatter = WAIT['QtDataVisualization:QValue3DAxisFormatter']


class QValue3DAxisFormatterPrivate(QObject):
  """
  The cute side of Qt's QValue3DAxisFormatterPrivate: a plain Python object
  standing in front of one C++ QValue3DAxisFormatterPrivate.

  It is built on the cute 'QObject', as Qt's QValue3DAxisFormatterPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QValue3DAxisFormatterPrivate that has a ritual and
  that Python can call so far, 9 names in all: 'metaObject', 'recalculate',
  'doRecalculate', 'populateCopy', 'doPopulateCopy', 'stringForValue',
  'positionAt', 'valueAt', 'markDirtyNoLabelChange'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QValue3DAxisFormatterPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QValue3DAxisFormatterPrivate::~QValue3DAxisFormatterPrivate()': the
    destructor: Python never removes a C++ QValue3DAxisFormatterPrivate.

  What has no ritual
  ------------------

  6 of the 18 functions Qt declares: 3 leans on
  'QValue3DAxisFormatterPrivate; 2 not a gap; 1 leans on
  'QValue3DAxisPrivate.

  What to expect
  --------------

  - The C++ QValue3DAxisFormatterPrivate is created at the first use, not by
    'QValue3DAxisFormatterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QValue3DAxisFormatterPrivate.
  - Qt tells when it has removed the C++ QValue3DAxisFormatterPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QValue3DAxisFormatterPrivate that has no cute function
    yet, '__init__', 'markDirty', 'setAxis', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QValue3DAxisFormatterPrivate'

  #  A C++ QValue3DAxisFormatterPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QValue3DAxisFormatterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QValue3DAxisFormatterPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QValue3DAxisFormatterPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QValue3DAxisFormatterPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(float)
  def positionAt(self, value: float) -> float:
    """
    Calls Qt's 'float QValue3DAxisFormatterPrivate::positionAt(float value)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#positionAt

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  float QValue3DAxisFormatterPrivate::positionAt(float value) const
    return self.uglySide.call(
        'ritual_ZNK28QValue3DAxisFormatterPrivate10positionAtEf', value,
    )

  @overload(float)
  def valueAt(self, position: float) -> float:
    """
    Calls Qt's 'float QValue3DAxisFormatterPrivate::valueAt(float position)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#valueAt

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  float QValue3DAxisFormatterPrivate::valueAt(float position) const
    return self.uglySide.call(
        'ritual_ZNK28QValue3DAxisFormatterPrivate7valueAtEf', position,
    )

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate(
    QValue3DAxisFormatter *q)': leans on
    'QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QValue3DAxisFormatterPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate(QValue3"
        "DAxisFormatter *q)': leans on "
        "'QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call, int, "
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

  def recalculate(self) -> None:
    """
    Calls Qt's 'void QValue3DAxisFormatterPrivate::recalculate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#recalculate
    """
    #  void QValue3DAxisFormatterPrivate::recalculate()
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate11recalculateEv',
    )

  def doRecalculate(self) -> None:
    """
    Calls Qt's 'void QValue3DAxisFormatterPrivate::doRecalculate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#doRecalculate
    """
    #  void QValue3DAxisFormatterPrivate::doRecalculate()
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate13doRecalculateEv',
    )

  @overload(QValue3DAxisFormatter)
  def populateCopy(self, copy: QValue3DAxisFormatter) -> None:
    """
    Calls Qt's 'void
    QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter &copy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#populateCopy

    Parameters
    ----------

    copy : QValue3DAxisFormatter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter
    #      &copy)
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate12populateCopyER21QValue3DA'
        'xisFormatter',
        self._addressOf(copy),
    )

  @overload(THIS)
  def doPopulateCopy(self, copy: QValue3DAxisFormatterPrivate) -> None:
    """
    Calls Qt's 'void
    QValue3DAxisFormatterPrivate::doPopulateCopy(QValue3DAxisFormatterPrivate
    &copy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#doPopulateCopy

    Parameters
    ----------

    copy : QValue3DAxisFormatterPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QValue3DAxisFormatterPrivate::doPopulateCopy(
    #      QValue3DAxisFormatterPrivate &copy)
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate14doPopulateCopyERS_',
        self._addressOf(copy),
    )

  @overload(float, str)
  def stringForValue(self, value: float, format: str) -> str:
    """
    Calls Qt's 'QString QValue3DAxisFormatterPrivate::stringForValue(qreal
    value, const QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#stringForValue

    Parameters
    ----------

    value : float
      Passed on as it is.

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QValue3DAxisFormatterPrivate::stringForValue(qreal value,
    #      const QString &format)
    return self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate14stringForValueEdRK7QStrin'
        'g',
        value, format,
    )

  def markDirtyNoLabelChange(self) -> None:
    """
    Calls Qt's 'void QValue3DAxisFormatterPrivate::markDirtyNoLabelChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html
    """
    #  void QValue3DAxisFormatterPrivate::markDirtyNoLabelChange()
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate22markDirtyNoLabelChangeEv',
    )

  @staticmethod
  def markDirty(*__, **_) -> Never:
    """
    Qt's 'void QValue3DAxisFormatterPrivate::markDirty(bool labelsChange)':
    leans on 'QValue3DAxisPrivate::formatterDirty()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QValue3DAxisFormatterPrivate.markDirty' has no cute function yet. "
        "Qt's 'void QValue3DAxisFormatterPrivate::markDirty(bool "
        "labelsChange)': leans on 'QValue3DAxisPrivate::formatterDirty()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setAxis(*__, **_) -> Never:
    """
    Qt's 'void QValue3DAxisFormatterPrivate::setAxis(QValue3DAxis *axis)':
    leans on 'QValue3DAxisFormatterPrivate::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QValue3DAxisFormatterPrivate.setAxis' has no cute function yet. "
        "Qt's 'void QValue3DAxisFormatterPrivate::setAxis(QValue3DAxis "
        "*axis)': leans on "
        "'QValue3DAxisFormatterPrivate::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
