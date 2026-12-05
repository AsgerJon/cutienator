"""
QQuickStackTransition binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickstacktransition_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickStackTransition to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItemViewTransitioner
from . import QQuickStackView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickStackElement
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickStackElement = WAIT['QQuickStackElement']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStackTransition(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStackTransition: a plain Python object standing
  in front of one C++ QQuickStackTransition.

  C++ hands a QQuickStackTransition around as a copy, so every C++
  QQuickStackTransition behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickStackTransition that has a ritual and that
  Python can call so far, 6 names in all: 'popExit', 'popEnter', 'pushExit',
  'pushEnter', 'replaceExit', 'replaceEnter'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQuickStackTransition that
  Python can read are attributes, 6 in all: 'target', 'status', 'type',
  'viewBounds', 'element', 'transition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStackTransition::~QQuickStackTransition()': the destructor:
    Python removes its C++ QQuickStackTransition by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickStackTransition is created at the first use, not by
    'QQuickStackTransition(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStackTransition back gives a copy the ritual
    made for Python, in a new cute QQuickStackTransition.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickStackView.Operation, QQuickStackElement, QQuickStackView)
  @overload(QQuickStackView.Operation, QQuickStackElement, NoneType)
  @overload(QQuickStackView.Operation, NoneType, QQuickStackView)
  @overload(QQuickStackView.Operation, NoneType, NoneType)
  def popExit(
      operation: QQuickStackView.Operation,
      element: Optional[QQuickStackElement],
      view: Optional[QQuickStackView],
  ) -> QQuickStackTransition:
    """
    Calls Qt's 'QQuickStackTransition
    QQuickStackTransition::popExit(QQuickStackView::Operation operation,
    QQuickStackElement *element, QQuickStackView *view)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstacktransition.html#popExit

    Parameters
    ----------

    operation : QQuickStackView.Operation
      Passed on as its number.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickStackTransition
      A new cute QQuickStackTransition around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickStackTransition
    #      QQuickStackTransition::popExit(QQuickStackView::Operation
    #      operation, QQuickStackElement *element, QQuickStackView *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickStackTransition7popExitEN15QQuickStackView9Operat'
        'ionEP18QQuickStackElementPS0_',
        operation.value, CuteMixin._addressOf(element),
        CuteMixin._addressOf(view),
    )
    return QQuickStackTransition._cuteOwning(address)

  @staticmethod
  @overload(QQuickStackView.Operation, QQuickStackElement, QQuickStackView)
  @overload(QQuickStackView.Operation, QQuickStackElement, NoneType)
  @overload(QQuickStackView.Operation, NoneType, QQuickStackView)
  @overload(QQuickStackView.Operation, NoneType, NoneType)
  def popEnter(
      operation: QQuickStackView.Operation,
      element: Optional[QQuickStackElement],
      view: Optional[QQuickStackView],
  ) -> QQuickStackTransition:
    """
    Calls Qt's 'QQuickStackTransition
    QQuickStackTransition::popEnter(QQuickStackView::Operation operation,
    QQuickStackElement *element, QQuickStackView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#popEnter

    Parameters
    ----------

    operation : QQuickStackView.Operation
      Passed on as its number.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickStackTransition
      A new cute QQuickStackTransition around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickStackTransition
    #      QQuickStackTransition::popEnter(QQuickStackView::Operation
    #      operation, QQuickStackElement *element, QQuickStackView *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickStackTransition8popEnterEN15QQuickStackView9Opera'
        'tionEP18QQuickStackElementPS0_',
        operation.value, CuteMixin._addressOf(element),
        CuteMixin._addressOf(view),
    )
    return QQuickStackTransition._cuteOwning(address)

  @staticmethod
  @overload(QQuickStackView.Operation, QQuickStackElement, QQuickStackView)
  @overload(QQuickStackView.Operation, QQuickStackElement, NoneType)
  @overload(QQuickStackView.Operation, NoneType, QQuickStackView)
  @overload(QQuickStackView.Operation, NoneType, NoneType)
  def pushExit(
      operation: QQuickStackView.Operation,
      element: Optional[QQuickStackElement],
      view: Optional[QQuickStackView],
  ) -> QQuickStackTransition:
    """
    Calls Qt's 'QQuickStackTransition
    QQuickStackTransition::pushExit(QQuickStackView::Operation operation,
    QQuickStackElement *element, QQuickStackView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#pushExit

    Parameters
    ----------

    operation : QQuickStackView.Operation
      Passed on as its number.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickStackTransition
      A new cute QQuickStackTransition around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickStackTransition
    #      QQuickStackTransition::pushExit(QQuickStackView::Operation
    #      operation, QQuickStackElement *element, QQuickStackView *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickStackTransition8pushExitEN15QQuickStackView9Opera'
        'tionEP18QQuickStackElementPS0_',
        operation.value, CuteMixin._addressOf(element),
        CuteMixin._addressOf(view),
    )
    return QQuickStackTransition._cuteOwning(address)

  @staticmethod
  @overload(QQuickStackView.Operation, QQuickStackElement, QQuickStackView)
  @overload(QQuickStackView.Operation, QQuickStackElement, NoneType)
  @overload(QQuickStackView.Operation, NoneType, QQuickStackView)
  @overload(QQuickStackView.Operation, NoneType, NoneType)
  def pushEnter(
      operation: QQuickStackView.Operation,
      element: Optional[QQuickStackElement],
      view: Optional[QQuickStackView],
  ) -> QQuickStackTransition:
    """
    Calls Qt's 'QQuickStackTransition
    QQuickStackTransition::pushEnter(QQuickStackView::Operation operation,
    QQuickStackElement *element, QQuickStackView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#pushEnter

    Parameters
    ----------

    operation : QQuickStackView.Operation
      Passed on as its number.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickStackTransition
      A new cute QQuickStackTransition around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickStackTransition
    #      QQuickStackTransition::pushEnter(QQuickStackView::Operation
    #      operation, QQuickStackElement *element, QQuickStackView *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickStackTransition9pushEnterEN15QQuickStackView9Oper'
        'ationEP18QQuickStackElementPS0_',
        operation.value, CuteMixin._addressOf(element),
        CuteMixin._addressOf(view),
    )
    return QQuickStackTransition._cuteOwning(address)

  @staticmethod
  @overload(QQuickStackView.Operation, QQuickStackElement, QQuickStackView)
  @overload(QQuickStackView.Operation, QQuickStackElement, NoneType)
  @overload(QQuickStackView.Operation, NoneType, QQuickStackView)
  @overload(QQuickStackView.Operation, NoneType, NoneType)
  def replaceExit(
      operation: QQuickStackView.Operation,
      element: Optional[QQuickStackElement],
      view: Optional[QQuickStackView],
  ) -> QQuickStackTransition:
    """
    Calls Qt's 'QQuickStackTransition
    QQuickStackTransition::replaceExit(QQuickStackView::Operation operation,
    QQuickStackElement *element, QQuickStackView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#replaceExit

    Parameters
    ----------

    operation : QQuickStackView.Operation
      Passed on as its number.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickStackTransition
      A new cute QQuickStackTransition around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickStackTransition
    #      QQuickStackTransition::replaceExit(QQuickStackView::Operation
    #      operation, QQuickStackElement *element, QQuickStackView *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickStackTransition11replaceExitEN15QQuickStackView9O'
        'perationEP18QQuickStackElementPS0_',
        operation.value, CuteMixin._addressOf(element),
        CuteMixin._addressOf(view),
    )
    return QQuickStackTransition._cuteOwning(address)

  @staticmethod
  @overload(QQuickStackView.Operation, QQuickStackElement, QQuickStackView)
  @overload(QQuickStackView.Operation, QQuickStackElement, NoneType)
  @overload(QQuickStackView.Operation, NoneType, QQuickStackView)
  @overload(QQuickStackView.Operation, NoneType, NoneType)
  def replaceEnter(
      operation: QQuickStackView.Operation,
      element: Optional[QQuickStackElement],
      view: Optional[QQuickStackView],
  ) -> QQuickStackTransition:
    """
    Calls Qt's 'QQuickStackTransition
    QQuickStackTransition::replaceEnter(QQuickStackView::Operation operation,
    QQuickStackElement *element, QQuickStackView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#replaceEnter

    Parameters
    ----------

    operation : QQuickStackView.Operation
      Passed on as its number.

    element : Optional[QQuickStackElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    view : Optional[QQuickStackView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQuickStackTransition
      A new cute QQuickStackTransition around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickStackTransition
    #      QQuickStackTransition::replaceEnter(QQuickStackView::Operation
    #      operation, QQuickStackElement *element, QQuickStackView *view)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN21QQuickStackTransition12replaceEnterEN15QQuickStackView9'
        'OperationEP18QQuickStackElementPS0_',
        operation.value, CuteMixin._addressOf(element),
        CuteMixin._addressOf(view),
    )
    return QQuickStackTransition._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStackTransition'

  #  Qt's '~QQuickStackTransition()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickStackTransition behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQuickStackTransitionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickStackTransition, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  target = Field()
  status = Field()
  type = Field()
  viewBounds = Field()
  element = Field()
  transition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickStackTransition::target'.
    """
    #  reads the data member bool QQuickStackTransition::target
    return self.uglySide.call('ritual_get_21QQuickStackTransition6target')

  @status.GET
  def _getStatus(self) -> QQuickStackView.Status:
    """
    Reads Qt's data member 'QQuickStackView::Status
    QQuickStackTransition::status'.
    """
    #  reads the data member QQuickStackView::Status
    #      QQuickStackTransition::status
    return QQuickStackView.Status(self.uglySide.call(
        'ritual_get_21QQuickStackTransition6status',
    ))

  @type.GET
  def _getType(self) -> QQuickItemViewTransitioner.TransitionType:
    """
    Reads Qt's data member 'QQuickItemViewTransitioner::TransitionType
    QQuickStackTransition::type'.
    """
    #  reads the data member QQuickItemViewTransitioner::TransitionType
    #      QQuickStackTransition::type
    return QQuickItemViewTransitioner.TransitionType(self.uglySide.call(
        'ritual_get_21QQuickStackTransition4type',
    ))

  @viewBounds.GET
  def _getViewBounds(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuickStackTransition::viewBounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickStackTransition. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QQuickStackTransition::viewBounds
    address = self.uglySide.call(
        'ritual_get_21QQuickStackTransition10viewBounds',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @element.GET
  def _getElement(self) -> Optional[QQuickStackElement]:
    """
    Reads Qt's data member 'QQuickStackElement *
    QQuickStackTransition::element'.
    """
    #  reads the data member QQuickStackElement *
    #      QQuickStackTransition::element
    address = self.uglySide.call(
        'ritual_get_21QQuickStackTransition7element',
    )
    from . import QQuickStackElement
    return QQuickStackElement._cuteAt(address)

  @transition.GET
  def _getTransition(self) -> Optional[QQuickTransition]:
    """
    Reads Qt's data member 'QQuickTransition *
    QQuickStackTransition::transition'.
    """
    #  reads the data member QQuickTransition *
    #      QQuickStackTransition::transition
    address = self.uglySide.call(
        'ritual_get_21QQuickStackTransition10transition',
    )
    from ..QtQuick import QQuickTransition
    return QQuickTransition._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickStackTransition::target'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('target', value, bool)
    #  writes the data member bool QQuickStackTransition::target
    self.uglySide.call('ritual_set_21QQuickStackTransition6target', value)

  @status.SET
  def _setStatus(self, value: QQuickStackView.Status) -> None:
    """
    Writes Qt's data member 'QQuickStackView::Status
    QQuickStackTransition::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickStackView.Status):
      raise TypeException('status', value, QQuickStackView.Status)
    #  writes the data member QQuickStackView::Status
    #      QQuickStackTransition::status
    self.uglySide.call(
        'ritual_set_21QQuickStackTransition6status', value.value,
    )

  @type.SET
  def _setType(
      self,
      value: QQuickItemViewTransitioner.TransitionType,
  ) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitioner::TransitionType
    QQuickStackTransition::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickItemViewTransitioner.TransitionType):
      raise TypeException(
          'type', value, QQuickItemViewTransitioner.TransitionType)
    #  writes the data member QQuickItemViewTransitioner::TransitionType
    #      QQuickStackTransition::type
    self.uglySide.call(
        'ritual_set_21QQuickStackTransition4type', value.value,
    )

  @viewBounds.SET
  def _setViewBounds(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuickStackTransition::viewBounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('viewBounds', value, QRectF)
    #  writes the data member QRectF QQuickStackTransition::viewBounds
    self.uglySide.call(
        'ritual_set_21QQuickStackTransition10viewBounds',
        self._valueOf(value),
    )

  @element.SET
  def _setElement(self, value: QQuickStackElement) -> None:
    """
    Writes Qt's data member 'QQuickStackElement *
    QQuickStackTransition::element'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickStackElement
    if not isinstance(value, (QQuickStackElement, NoneType)):
      raise TypeException('element', value, QQuickStackElement, NoneType)
    #  writes the data member QQuickStackElement *
    #      QQuickStackTransition::element
    self.uglySide.call(
        'ritual_set_21QQuickStackTransition7element', self._addressOf(value),
    )

  @transition.SET
  def _setTransition(self, value: QQuickTransition) -> None:
    """
    Writes Qt's data member 'QQuickTransition *
    QQuickStackTransition::transition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTransition
    if not isinstance(value, (QQuickTransition, NoneType)):
      raise TypeException('transition', value, QQuickTransition, NoneType)
    #  writes the data member QQuickTransition *
    #      QQuickStackTransition::transition
    self.uglySide.call(
        'ritual_set_21QQuickStackTransition10transition',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickStackTransition:
    """
    Gives a new QQuickStackTransition made by Qt's copy constructor: a C++
    QQuickStackTransition of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickStackTransition(self)

  def __deepcopy__(self, memo: dict) -> QQuickStackTransition:
    """As '__copy__': C++ copies a QQuickStackTransition whole."""
    return QQuickStackTransition(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackTransition::QQuickStackTransition()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#QQuickStackTransition
    """
    #  QQuickStackTransition::QQuickStackTransition()
    self._noteCreation(QQuickStackTransition, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN21QQuickStackTransitionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickStackTransition) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStackTransition::QQuickStackTransition(const QQuickStackTransition
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstacktransition.html#QQuickStackTransition

    Parameters
    ----------

    other : QQuickStackTransition
      Passed on as a value: Qt reads the C++ QQuickStackTransition, which
      stays Python's own.
    """
    #  QQuickStackTransition::QQuickStackTransition(const
    #      QQuickStackTransition &other)
    self._noteCreation(QQuickStackTransition, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN21QQuickStackTransitionC1ERKS_',
        self._valueOf(other),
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
