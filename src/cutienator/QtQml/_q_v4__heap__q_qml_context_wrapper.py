"""
QV4::Heap::QQmlContextWrapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4qmlcontext_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::QQmlContextWrapper to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlContextWrapper(QV4.Heap.Object, QV4.Heap.QQmlContextWrapperData):
  """
  The cute side of Qt's QV4::Heap::QQmlContextWrapper: a plain Python object
  standing in front of one C++ QV4::Heap::QQmlContextWrapper.

  It is built on the cute 'QV4::Heap::Object', as Qt's
  QV4::Heap::QQmlContextWrapper is built on Qt's QV4::Heap::Object, and has
  everything that class has. It is built on the cute
  'QV4::Heap::QQmlContextWrapperData' as well, as Qt's
  QV4::Heap::QQmlContextWrapper is built on Qt's
  QV4::Heap::QQmlContextWrapperData too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::QQmlContextWrapper that has a ritual and
  that Python can call so far, 2 names in all: 'markObjects', 'destroy'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QV4::Heap::QQmlContextWrapper that
  Python can read are attributes, 1 in all: 'context'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QV4::Heap::QQmlContextWrapper::init(QQmlRefPointer<QQmlContextData>
    context, QObject *scopeObject)': takes a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::QQmlContextWrapper is created at the first use, not by
    'QV4::Heap::QQmlContextWrapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::QQmlContextWrapper.
  - Each name of Qt's QV4::Heap::QQmlContextWrapper that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QV4.Heap.Base, WAIT['QV4.MarkStack'])
  @overload(QV4.Heap.Base, NoneType)
  @overload(NoneType, WAIT['QV4.MarkStack'])
  @overload(NoneType, NoneType)
  def markObjects(
      b: Optional[QV4.Heap.Base],
      stack: Optional[QV4.MarkStack],
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::QQmlContextWrapper::markObjects(Heap::Base
    *b, MarkStack *stack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qqmlcontextwrapper.html#markObjects

    Parameters
    ----------

    b : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::QQmlContextWrapper::markObjects(Heap::Base *b,
    #      MarkStack *stack)
    Rituals.call(
        'ritual_ZN3QV44Heap18QQmlContextWrapper11markObjectsEPNS0_4BaseEPNS'
        '_9MarkStackE',
        CuteMixin._addressOf(b), CuteMixin._addressOf(stack),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::QQmlContextWrapper'

  #  Qt's QV4::Heap::QQmlContextWrapper is built on more than one class. The
  #  part of a C++ QV4::Heap::QQmlContextWrapper that belongs to a class
  #  after the first begins somewhere inside the object, and the ritual named
  #  for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QV4::Heap::QQmlContextWrapperData':
          'ritual_cast_QV4_Heap_QQmlContextWrapper_QV4_Heap_QQmlContextWrapperData',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::QQmlContextWrapper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData *
    QV4::Heap::QQmlContextWrapper::context'.
    """
    #  reads the data member QQmlContextData *
    #      QV4::Heap::QQmlContextWrapper::context
    address = self.uglySide.call(
        'ritual_get_3QV44Heap18QQmlContextWrapper7context',
    )
    from . import QQmlContextData
    return QQmlContextData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData *
    QV4::Heap::QQmlContextWrapper::context'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlContextData
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('context', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData *
    #      QV4::Heap::QQmlContextWrapper::context
    self.uglySide.call(
        'ritual_set_3QV44Heap18QQmlContextWrapper7context',
        self._addressOf(value),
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
    Qt's 'QV4::Heap::QQmlContextWrapper::QQmlContextWrapper()': the compiler
    refuses its ritual as it would be written here: call to deleted function
    'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.QQmlContextWrapper.__init__' has no cute function yet. "
        "Qt's 'QV4::Heap::QQmlContextWrapper::QQmlContextWrapper()': the "
        "compiler refuses its ritual as it would be written here: call to "
        "deleted function 'operator new'.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::QQmlContextWrapper::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-qqmlcontextwrapper.html#destroy
    """
    #  void QV4::Heap::QQmlContextWrapper::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap18QQmlContextWrapper7destroyEv')
