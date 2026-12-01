"""
QtWebEngineCore::AutofillPopupEventFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/ui_delegates_manager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWebEngineCore::AutofillPopupEventFilter to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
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


class AutofillPopupEventFilter(QObject):
  """
  The cute side of Qt's QtWebEngineCore::AutofillPopupEventFilter: a plain
  Python object standing in front of one C++
  QtWebEngineCore::AutofillPopupEventFilter.

  It is built on the cute 'QObject', as Qt's
  QtWebEngineCore::AutofillPopupEventFilter is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtWebEngineCore::AutofillPopupEventFilter that has a
  ritual and that Python can call so far, 2 names in all: 'metaObject',
  'eventFilter'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QtWebEngineCore::AutofillPopupEventFilter that Python can read are
  attributes, 2 in all: 'm_controller', 'm_manager'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtWebEngineCore::AutofillPopupEventFilter::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QtWebEngineCore::AutofillPopupEventFilter::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QtWebEngineCore::AutofillPopupController *
    QtWebEngineCore::AutofillPopupEventFilter::m_controller': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 2 not a gap; 1 leans on 'QtWebEngineCore;
  1 leans on 'vtable for QtWebEngineCore.

  What to expect
  --------------

  - The C++ QtWebEngineCore::AutofillPopupEventFilter is created at the first
    use, not by 'QtWebEngineCore::AutofillPopupEventFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtWebEngineCore::AutofillPopupEventFilter.
  - Qt tells when it has removed the C++
    QtWebEngineCore::AutofillPopupEventFilter. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's QtWebEngineCore::AutofillPopupEventFilter that has no
    cute function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'QtWebEngineCore::AutofillPopupEventFilter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtWebEngineCore::AutofillPopupEventFilter, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_controller = Field()
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_controller.GET
  def _getM_controller(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtWebEngineCore::AutofillPopupController *
    QtWebEngineCore::AutofillPopupEventFilter::m_controller'.
    """
    #  reads the data member QtWebEngineCore::AutofillPopupController *
    #      QtWebEngineCore::AutofillPopupEventFilter::m_controller
    return self.uglySide.call(
        'ritual_get_15QtWebEngineCore24AutofillPopupEventFilter12m_controll'
        'er',
    )

  @m_manager.GET
  def _getM_manager(self) -> Optional[QtWebEngineCore.UIDelegatesManager]:
    """
    Reads Qt's data member 'QtWebEngineCore::UIDelegatesManager *
    QtWebEngineCore::AutofillPopupEventFilter::m_manager'.
    """
    #  reads the data member UIDelegatesManager *
    #      QtWebEngineCore::AutofillPopupEventFilter::m_manager
    address = self.uglySide.call(
        'ritual_get_15QtWebEngineCore24AutofillPopupEventFilter9m_manager',
    )
    return QtWebEngineCore.UIDelegatesManager._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtWebEngineCore::AutofillPopupEventFilter::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-autofillpopupeventfilter.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QtWebEngineCore::AutofillPopupEventFilter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK15QtWebEngineCore24AutofillPopupEventFilter10metaObjectE'
        'v',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: QtWebEngineCore.UIDelegatesManager) -> None:
    """
    Writes Qt's data member 'QtWebEngineCore::UIDelegatesManager *
    QtWebEngineCore::AutofillPopupEventFilter::m_manager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtWebEngineCore.UIDelegatesManager, NoneType)):
      raise TypeException(
          'm_manager', value, QtWebEngineCore.UIDelegatesManager, NoneType)
    #  writes the data member UIDelegatesManager *
    #      QtWebEngineCore::AutofillPopupEventFilter::m_manager
    self.uglySide.call(
        'ritual_set_15QtWebEngineCore24AutofillPopupEventFilter9m_manager',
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
    Qt's
    'QtWebEngineCore::AutofillPopupEventFilter::AutofillPopupEventFilter(
    QtWebEngineCore::AutofillPopupController *controller, UIDelegatesManager
    *manager, QObject *parent)': leans on 'vtable for
    QtWebEngineCore::AutofillPopupEventFilter', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QtWebEngineCore.AutofillPopupEventFilter.__init__' has no cute "
        "function yet. Qt's "
        "'QtWebEngineCore::AutofillPopupEventFilter::AutofillPopupEventFilte"
        "r(QtWebEngineCore::AutofillPopupController *controller, "
        "UIDelegatesManager *manager, QObject *parent)': leans on 'vtable "
        "for QtWebEngineCore::AutofillPopupEventFilter', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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
  def eventFilter(
      self,
      object: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QtWebEngineCore::AutofillPopupEventFilter::eventFilter(QObject *object,
    QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebenginecore-autofillpopupeventfilter.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QtWebEngineCore::AutofillPopupEventFilter::eventFilter(QObject
    #      *object, QEvent *event)
    return self.uglySide.call(
        'ritual_ZN15QtWebEngineCore24AutofillPopupEventFilter11eventFilterE'
        'P7QObjectP6QEvent',
        self._addressOf(object, 'QObject'), self._addressOf(event),
    )
