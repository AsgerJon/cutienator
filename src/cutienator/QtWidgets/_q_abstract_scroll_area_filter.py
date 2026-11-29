"""
QAbstractScrollAreaFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractscrollarea_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractScrollAreaFilter to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractScrollAreaFilter(QObject):
  """
  The cute side of Qt's QAbstractScrollAreaFilter: a plain Python object
  standing in front of one C++ QAbstractScrollAreaFilter.

  It is built on the cute 'QObject', as Qt's QAbstractScrollAreaFilter is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractScrollAreaFilter that has a ritual and that
  Python can call so far, 2 names in all: 'metaObject', 'eventFilter'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QAbstractScrollAreaFilter that
  Python can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractScrollAreaFilter::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QAbstractScrollAreaFilter::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 2 not a gap; 1 leans on
  'QAbstractScrollAreaFilter; 1 leans on 'vtable for
  QAbstractScrollAreaFilter', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QAbstractScrollAreaFilter is created at the first use, not by
    'QAbstractScrollAreaFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractScrollAreaFilter.
  - Qt tells when it has removed the C++ QAbstractScrollAreaFilter. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAbstractScrollAreaFilter that has no cute function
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
  __qt_class__ = 'QAbstractScrollAreaFilter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractScrollAreaFilter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QAbstractScrollAreaPrivate]:
    """
    Reads Qt's data member 'QAbstractScrollAreaPrivate *
    QAbstractScrollAreaFilter::d'.
    """
    #  reads the data member QAbstractScrollAreaPrivate *
    #      QAbstractScrollAreaFilter::d
    address = self.uglySide.call('ritual_get_25QAbstractScrollAreaFilter1d')
    from . import QAbstractScrollAreaPrivate
    return QAbstractScrollAreaPrivate._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractScrollAreaFilter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareafilter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractScrollAreaFilter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QAbstractScrollAreaFilter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QAbstractScrollAreaPrivate) -> None:
    """
    Writes Qt's data member 'QAbstractScrollAreaPrivate *
    QAbstractScrollAreaFilter::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractScrollAreaPrivate
    if not isinstance(value, (QAbstractScrollAreaPrivate, NoneType)):
      raise TypeException('d', value, QAbstractScrollAreaPrivate, NoneType)
    #  writes the data member QAbstractScrollAreaPrivate *
    #      QAbstractScrollAreaFilter::d
    self.uglySide.call(
        'ritual_set_25QAbstractScrollAreaFilter1d', self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAbstractScrollAreaFilter::QAbstractScrollAreaFilter(
    QAbstractScrollAreaPrivate *p)': leans on 'vtable for
    QAbstractScrollAreaFilter', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractScrollAreaFilter.__init__' has no cute function yet. "
        "Qt's "
        "'QAbstractScrollAreaFilter::QAbstractScrollAreaFilter(QAbstractScro"
        "llAreaPrivate *p)': leans on 'vtable for "
        "QAbstractScrollAreaFilter', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(self, o: Optional[QObject], e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QAbstractScrollAreaFilter::eventFilter(QObject *o,
    QEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractscrollareafilter.html#eventFilter

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractScrollAreaFilter::eventFilter(QObject *o, QEvent *e)
    ritual = (
        'ritual_ZN25QAbstractScrollAreaFilter11eventFilterEP7QObjectP6QEven'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QAbstractScrollAreaFilter11eventFilterEP7QObjectP'
          '6QEvent')
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), self._addressOf(e),
    )
