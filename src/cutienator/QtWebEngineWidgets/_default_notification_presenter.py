"""
DefaultNotificationPresenter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineWidgets/6.12.0/QtWebEngineWidgets/private/qwebenginenotificationpresenter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means DefaultNotificationPresenter to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtWebEngineCore import QWebEngineNotification
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWebEngineNotification = WAIT['QWebEngineNotification']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DefaultNotificationPresenter(QObject):
  """
  The cute side of Qt's DefaultNotificationPresenter: a plain Python object
  standing in front of one C++ DefaultNotificationPresenter.

  It is built on the cute 'QObject', as Qt's DefaultNotificationPresenter is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DefaultNotificationPresenter that has a ritual and
  that Python can call so far, 4 names in all: 'metaObject', 'show',
  'messageClicked', 'closeNotification'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's DefaultNotificationPresenter that Python can read are
  attributes, 2 in all: 'm_systemTrayIcon', 'm_notificationIcon'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *DefaultNotificationPresenter::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int DefaultNotificationPresenter::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'DefaultNotificationPresenter::~DefaultNotificationPresenter()': the
    destructor: Python never removes a C++ DefaultNotificationPresenter.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 not a gap; 2 leans on
  'DefaultNotificationPresenter.

  What to expect
  --------------

  - The C++ DefaultNotificationPresenter is created at the first use, not by
    'DefaultNotificationPresenter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DefaultNotificationPresenter.
  - Qt tells when it has removed the C++ DefaultNotificationPresenter. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's DefaultNotificationPresenter that has no cute function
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
  __qt_class__ = 'DefaultNotificationPresenter'

  #  A C++ DefaultNotificationPresenter Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DefaultNotificationPresenter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DefaultNotificationPresenter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_systemTrayIcon = Field()
  m_notificationIcon = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_systemTrayIcon.GET
  def _getM_systemTrayIcon(self) -> Optional[QSystemTrayIcon]:
    """
    Reads Qt's data member 'QSystemTrayIcon *
    DefaultNotificationPresenter::m_systemTrayIcon'.
    """
    #  reads the data member QSystemTrayIcon *
    #      DefaultNotificationPresenter::m_systemTrayIcon
    address = self.uglySide.call(
        'ritual_get_28DefaultNotificationPresenter16m_systemTrayIcon',
    )
    from ..QtWidgets import QSystemTrayIcon
    return QSystemTrayIcon._cuteAt(address)

  @m_notificationIcon.GET
  def _getM_notificationIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon
    DefaultNotificationPresenter::m_notificationIcon' in place: what it gives
    stands for the member itself, and a change made through it changes this
    DefaultNotificationPresenter. It keeps this object alive while it is
    held.
    """
    #  reads the data member QIcon
    #      DefaultNotificationPresenter::m_notificationIcon
    address = self.uglySide.call(
        'ritual_get_28DefaultNotificationPresenter18m_notificationIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *DefaultNotificationPresenter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/defaultnotificationpresenter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *DefaultNotificationPresenter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28DefaultNotificationPresenter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_systemTrayIcon.SET
  def _setM_systemTrayIcon(self, value: QSystemTrayIcon) -> None:
    """
    Writes Qt's data member 'QSystemTrayIcon *
    DefaultNotificationPresenter::m_systemTrayIcon'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QSystemTrayIcon
    if not isinstance(value, (QSystemTrayIcon, NoneType)):
      raise TypeException(
          'm_systemTrayIcon', value, QSystemTrayIcon, NoneType)
    #  writes the data member QSystemTrayIcon *
    #      DefaultNotificationPresenter::m_systemTrayIcon
    self.uglySide.call(
        'ritual_set_28DefaultNotificationPresenter16m_systemTrayIcon',
        self._addressOf(value),
    )

  @m_notificationIcon.SET
  def _setM_notificationIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon
    DefaultNotificationPresenter::m_notificationIcon'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('m_notificationIcon', value, QIcon)
    #  writes the data member QIcon
    #      DefaultNotificationPresenter::m_notificationIcon
    self.uglySide.call(
        'ritual_set_28DefaultNotificationPresenter18m_notificationIcon',
        self._valueOf(value),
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
    Qt's 'DefaultNotificationPresenter::DefaultNotificationPresenter(QObject
    *parent)': leans on
    'DefaultNotificationPresenter::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'DefaultNotificationPresenter.__init__' has no cute function yet. "
        "Qt's "
        "'DefaultNotificationPresenter::DefaultNotificationPresenter(QObject"
        " *parent)': leans on "
        "'DefaultNotificationPresenter::qt_metacall(QMetaObject::Call, int, "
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

  @overload(QWebEngineNotification)
  @overload(NoneType)
  def show(self, notification: Optional[QWebEngineNotification]) -> None:
    """
    Calls Qt's 'void DefaultNotificationPresenter::show(std::
    unique_ptr<QWebEngineNotification> notification)'.

    Qt's own words:
    https://doc.qt.io/qt-6/defaultnotificationpresenter.html#show

    Parameters
    ----------

    notification : Optional[QWebEngineNotification]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QWebEngineNotification> of C++; Python must have owned
      it alone. None is passed on as no object.
    """
    #  void DefaultNotificationPresenter::show(std::
    #      unique_ptr<QWebEngineNotification> notification)
    self.uglySide.call(
        'ritual_ZN28DefaultNotificationPresenter4showESt10unique_ptrI22QWeb'
        'EngineNotificationSt14default_deleteIS1_EE',
        self._addressOf(notification),
    )

  def messageClicked(self) -> None:
    """
    Calls Qt's 'void DefaultNotificationPresenter::messageClicked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/defaultnotificationpresenter.html#messageClicked
    """
    #  void DefaultNotificationPresenter::messageClicked()
    self.uglySide.call(
        'ritual_ZN28DefaultNotificationPresenter14messageClickedEv',
    )

  def closeNotification(self) -> None:
    """
    Calls Qt's 'void DefaultNotificationPresenter::closeNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/defaultnotificationpresenter.html
    """
    #  void DefaultNotificationPresenter::closeNotification()
    self.uglySide.call(
        'ritual_ZN28DefaultNotificationPresenter17closeNotificationEv',
    )
