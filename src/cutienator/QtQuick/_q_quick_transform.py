"""
QQuickTransform binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qquickitem.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4
  from . import QQuickItem, QQuickTransformPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QQuickItem = WAIT['QQuickItem']
  QQuickTransformPrivate = WAIT['QQuickTransformPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTransform(QObject):
  """
  The cute side of Qt's QQuickTransform: a plain Python object standing in
  front of one C++ QQuickTransform.

  It is built on the cute 'QObject', as Qt's QQuickTransform is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTransform that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'tr', 'appendToItem',
  'prependToItem', 'applyTo', 'update', 'd_func'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTransform::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickTransform::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickTransform::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQuickTransform::~QQuickTransform()': the destructor: Python never
    removes a C++ QQuickTransform.
  - Qt's 'const QQuickTransformPrivate *QQuickTransform::d_func() const':
    takes in Python what 'QQuickTransformPrivate *QQuickTransform::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickTransform is created at the first use, not by
    'QQuickTransform(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTransform.
  - Qt tells when it has removed the C++ QQuickTransform. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickTransform, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickTransform::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QQuickTransform::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#tr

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
    #  QString QQuickTransform::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QQuickTransform2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTransform'

  #  A C++ QQuickTransform Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTransform'

  #  The functions Qt calls itself that QQuickTransform is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'applyTo': (
          ('_ZNK15QQuickTransform7applyToEP10QMatrix4x4',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QMatrix4x4'),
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
    Calls Qt's 'const QMetaObject *QQuickTransform::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTransform::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QQuickTransform10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QQuickTransform::QQuickTransform(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransform.html#QQuickTransform

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickTransform::QQuickTransform(QObject *parent)
    self._noteCreation(QQuickTransform, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QQuickTransformC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QQuickTransformPrivate, QObject)
  @overload(QQuickTransformPrivate, NoneType)
  def __init__(
      self,
      dd: QQuickTransformPrivate,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTransform::QQuickTransform(QQuickTransformPrivate &dd, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransform.html#QQuickTransform

    Parameters
    ----------

    dd : QQuickTransformPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickTransform::QQuickTransform(QQuickTransformPrivate &dd, QObject
    #      *parent)
    self._noteCreation(QQuickTransform, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN15QQuickTransformC1ER22QQuickTransformPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  @overload(QQuickItem)
  @overload(NoneType)
  def appendToItem(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickTransform::appendToItem(QQuickItem *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#appendToItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTransform::appendToItem(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN15QQuickTransform12appendToItemEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def prependToItem(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickTransform::prependToItem(QQuickItem *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#prependToItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTransform::prependToItem(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN15QQuickTransform13prependToItemEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QMatrix4x4)
  @overload(NoneType)
  @abstract
  def applyTo(self, matrix: Optional[QMatrix4x4]) -> None:
    """
    Qt's 'void QQuickTransform::applyTo(QMatrix4x4 *matrix) const', an
    abstract method: a class built on QQuickTransform writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#applyTo

    Parameters
    ----------

    matrix : Optional[QMatrix4x4]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  def update(self) -> None:
    """
    Calls Qt's 'void QQuickTransform::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#update
    """
    #  void QQuickTransform::update()
    self.uglySide.call('ritual_ZN15QQuickTransform6updateEv')

  def d_func(self) -> Optional[QQuickTransformPrivate]:
    """
    Calls Qt's 'QQuickTransformPrivate *QQuickTransform::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransform.html#d_func

    Returns
    -------

    Optional[QQuickTransformPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTransformPrivate *QQuickTransform::d_func()
    address = self.uglySide.call('ritual_ZN15QQuickTransform6d_funcEv')
    from . import QQuickTransformPrivate
    return QQuickTransformPrivate._cuteAt(address)


#  Qt's 'QList<QQuickTransform *>': the list of QQuickTransform, which
#  'QList[QQuickTransform]' gives. It is made here, so that there is one as
#  soon as there can be a QQuickTransform.
QList.createSpecialization(
    QQuickTransform, 'address',
    make='ritual_list_make_QQuickTransform_ptr',
    add='ritual_list_add_QQuickTransform_ptr',
    size='ritual_list_size_QQuickTransform_ptr',
    at='ritual_list_at_QQuickTransform_ptr',
    drop='ritual_list_drop_QQuickTransform_ptr',
)
