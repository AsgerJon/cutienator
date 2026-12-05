"""
QSvgStaticStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgStaticStyle to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QPainter
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgStaticStyle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgStaticStyle: a plain Python object standing in
  front of one C++ QSvgStaticStyle.

  What exists
  -----------

  Every function of Qt's QSvgStaticStyle that has a ritual and that Python
  can call so far, 4 names in all: 'apply', 'revert', 'property',
  'isDefaultProperty'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgStaticStyle::~QSvgStaticStyle()': the destructor: Python never
    removes a C++ QSvgStaticStyle.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QSvgStaticStyle is created at the first use, not by
    'QSvgStaticStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgStaticStyle.
  - Each name of Qt's QSvgStaticStyle that has no cute function yet,
    'appendProperty', holds a function that raises 'NotImplementedError', and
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
  __qt_class__ = 'QSvgStaticStyle'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSvgStyleProperty.Type)
  def property(
      self,
      type: QSvgStyleProperty.Type,
  ) -> Optional[QSvgStyleProperty]:
    """
    Calls Qt's 'QSvgStyleProperty
    *QSvgStaticStyle::property(QSvgStyleProperty::Type type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstaticstyle.html#property

    Parameters
    ----------

    type : QSvgStyleProperty.Type
      Passed on as its number.

    Returns
    -------

    Optional[QSvgStyleProperty]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgStyleProperty *QSvgStaticStyle::property(QSvgStyleProperty::Type
    #      type) const
    address = self.uglySide.call(
        'ritual_ZNK15QSvgStaticStyle8propertyEN17QSvgStyleProperty4TypeE',
        type.value,
    )
    return QSvgStyleProperty._cuteAt(address)

  @overload(QSvgStyleProperty.Type)
  def isDefaultProperty(self, type: QSvgStyleProperty.Type) -> bool:
    """
    Calls Qt's 'bool
    QSvgStaticStyle::isDefaultProperty(QSvgStyleProperty::Type type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstaticstyle.html#isDefaultProperty

    Parameters
    ----------

    type : QSvgStyleProperty.Type
      Passed on as its number.
    """
    #  bool QSvgStaticStyle::isDefaultProperty(QSvgStyleProperty::Type type)
    #      const
    return self.uglySide.call(
        'ritual_ZNK15QSvgStaticStyle17isDefaultPropertyEN17QSvgStylePropert'
        'y4TypeE',
        type.value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgStaticStyle::QSvgStaticStyle()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstaticstyle.html#QSvgStaticStyle
    """
    #  QSvgStaticStyle::QSvgStaticStyle()
    self._noteCreation(QSvgStaticStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgStaticStyleC1Ev',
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def apply(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgStaticStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstaticstyle.html#apply

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgStaticStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN15QSvgStaticStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtra'
        'States',
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgStaticStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstaticstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgStaticStyle::revert(QPainter *p, QSvgExtraStates &states)
    self.uglySide.call(
        'ritual_ZN15QSvgStaticStyle6revertEP8QPainterR15QSvgExtraStates',
        self._addressOf(p), self._addressOf(states),
    )

  @staticmethod
  def appendProperty(*__, **_) -> Never:
    """
    Qt's 'void QSvgStaticStyle::appendProperty(QSvgStylePropertyPtr prop)':
    the compiler refuses its ritual as it would be written here: call to
    deleted constructor of 'QSvgStylePropertyPtr' (aka
    'std::unique_ptr<QSvgStyleProperty>').
    """
    raise NotImplementedError(
        "'QSvgStaticStyle.appendProperty' has no cute function yet. Qt's "
        "'void QSvgStaticStyle::appendProperty(QSvgStylePropertyPtr prop)': "
        "the compiler refuses its ritual as it would be written here: call "
        "to deleted constructor of 'QSvgStylePropertyPtr' (aka "
        "'std::unique_ptr<QSvgStyleProperty>').")
