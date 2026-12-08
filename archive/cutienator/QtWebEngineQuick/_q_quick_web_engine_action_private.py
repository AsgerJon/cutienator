"""
QQuickWebEngineActionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineaction_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickWebEngineActionPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
  from . import QQuickWebEngineAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWebEngineActionPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickWebEngineActionPrivate: a plain Python object
  standing in front of one C++ QQuickWebEngineActionPrivate.

  C++ hands a QQuickWebEngineActionPrivate around as a copy, so every C++
  QQuickWebEngineActionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickWebEngineActionPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'q_func', 'setEnabled',
  'data', 'trigger'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QQuickWebEngineActionPrivate that Python can read
  are attributes, 5 in all: 'm_data', 'm_text', 'm_iconName', 'm_enabled',
  'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickWebEngineAction *QQuickWebEngineActionPrivate::q_func()
    const': takes in Python what 'QQuickWebEngineAction
    *QQuickWebEngineActionPrivate::q_func()' takes.
  - Qt's 'QQuickWebEngineActionPrivate::~QQuickWebEngineActionPrivate()': the
    destructor: Python removes its C++ QQuickWebEngineActionPrivate by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickWebEngineActionPrivate is created at the first use, not by
    'QQuickWebEngineActionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickWebEngineActionPrivate back gives a copy the
    ritual made for Python, in a new cute QQuickWebEngineActionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineActionPrivate'

  #  Qt's '~QQuickWebEngineActionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickWebEngineActionPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QQuickWebEngineActionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWebEngineActionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_data = Field()
  m_text = Field()
  m_iconName = Field()
  m_enabled = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickWebEngineActionPrivate::m_data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickWebEngineActionPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant QQuickWebEngineActionPrivate::m_data
    address = self.uglySide.call(
        'ritual_get_28QQuickWebEngineActionPrivate6m_data',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QQuickWebEngineActionPrivate::m_text'.
    """
    #  reads the data member QString QQuickWebEngineActionPrivate::m_text
    return self.uglySide.call(
        'ritual_get_28QQuickWebEngineActionPrivate6m_text',
    )

  @m_iconName.GET
  def _getM_iconName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickWebEngineActionPrivate::m_iconName'.
    """
    #  reads the data member QString QQuickWebEngineActionPrivate::m_iconName
    return self.uglySide.call(
        'ritual_get_28QQuickWebEngineActionPrivate10m_iconName',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWebEngineActionPrivate::m_enabled'.
    """
    #  reads the data member bool QQuickWebEngineActionPrivate::m_enabled
    return self.uglySide.call(
        'ritual_get_28QQuickWebEngineActionPrivate9m_enabled',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QQuickWebEngineAction]:
    """
    Reads Qt's data member 'QQuickWebEngineAction *
    QQuickWebEngineActionPrivate::q_ptr'.
    """
    #  reads the data member QQuickWebEngineAction *
    #      QQuickWebEngineActionPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_28QQuickWebEngineActionPrivate5q_ptr',
    )
    from . import QQuickWebEngineAction
    return QQuickWebEngineAction._cuteAt(address)

  def data(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickWebEngineActionPrivate::data() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebengineactionprivate.html#data

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickWebEngineActionPrivate::data() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickWebEngineActionPrivate4dataEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQuickWebEngineActionPrivate::m_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_data', value, QVariant)
    #  writes the data member QVariant QQuickWebEngineActionPrivate::m_data
    self.uglySide.call(
        'ritual_set_28QQuickWebEngineActionPrivate6m_data',
        self._valueOf(value),
    )

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickWebEngineActionPrivate::m_text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QQuickWebEngineActionPrivate::m_text
    self.uglySide.call(
        'ritual_set_28QQuickWebEngineActionPrivate6m_text', value,
    )

  @m_iconName.SET
  def _setM_iconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickWebEngineActionPrivate::m_iconName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_iconName', value, str)
    #  writes the data member QString
    #      QQuickWebEngineActionPrivate::m_iconName
    self.uglySide.call(
        'ritual_set_28QQuickWebEngineActionPrivate10m_iconName', value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWebEngineActionPrivate::m_enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickWebEngineActionPrivate::m_enabled
    self.uglySide.call(
        'ritual_set_28QQuickWebEngineActionPrivate9m_enabled', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QQuickWebEngineAction) -> None:
    """
    Writes Qt's data member 'QQuickWebEngineAction *
    QQuickWebEngineActionPrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickWebEngineAction
    if not isinstance(value, (QQuickWebEngineAction, NoneType)):
      raise TypeException('q_ptr', value, QQuickWebEngineAction, NoneType)
    #  writes the data member QQuickWebEngineAction *
    #      QQuickWebEngineActionPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_28QQuickWebEngineActionPrivate5q_ptr',
        self._addressOf(value),
    )

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineActionPrivate::setEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebengineactionprivate.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineActionPrivate::setEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN28QQuickWebEngineActionPrivate10setEnabledEb', enabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickWebEngineActionPrivate:
    """
    Gives a new QQuickWebEngineActionPrivate made by Qt's copy constructor: a
    C++ QQuickWebEngineActionPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickWebEngineActionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickWebEngineActionPrivate:
    """As '__copy__': C++ copies a QQuickWebEngineActionPrivate whole."""
    return QQuickWebEngineActionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant, str, str, bool)
  def __init__(
      self,
      data: QVariant,
      text: str,
      iconName: str,
      enabled: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const
    QVariant &data, const QString &text, const QString &iconName, bool
    enabled)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebengineactionprivate.html

    Parameters
    ----------

    data : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    text : str
      Passed on as it is: a QString is made of it for the call.

    iconName : str
      Passed on as it is: a QString is made of it for the call.

    enabled : bool
      Passed on as it is.
    """
    #  QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const
    #      QVariant &data, const QString &text, const QString &iconName, bool
    #      enabled)
    self._noteCreation(
        QQuickWebEngineActionPrivate, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN28QQuickWebEngineActionPrivateC1ERK8QVariantRK7QStrin'
            'gS5_b',
            self._valueOf(data), text, iconName, enabled,
        ))

  @overload(THIS)
  def __init__(self, other: QQuickWebEngineActionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const
    QQuickWebEngineActionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebengineactionprivate.html

    Parameters
    ----------

    other : QQuickWebEngineActionPrivate
      Passed on as a value: Qt reads the C++ QQuickWebEngineActionPrivate,
      which stays Python's own.
    """
    #  QQuickWebEngineActionPrivate::QQuickWebEngineActionPrivate(const
    #      QQuickWebEngineActionPrivate &other)
    self._noteCreation(
        QQuickWebEngineActionPrivate, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN28QQuickWebEngineActionPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QQuickWebEngineAction]:
    """
    Calls Qt's 'QQuickWebEngineAction
    *QQuickWebEngineActionPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebengineactionprivate.html#q_func

    Returns
    -------

    Optional[QQuickWebEngineAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWebEngineAction *QQuickWebEngineActionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QQuickWebEngineActionPrivate6q_funcEv',
    )
    from . import QQuickWebEngineAction
    return QQuickWebEngineAction._cuteAt(address)

  def trigger(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineActionPrivate::trigger()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwebengineactionprivate.html#trigger
    """
    #  void QQuickWebEngineActionPrivate::trigger()
    self.uglySide.call('ritual_ZN28QQuickWebEngineActionPrivate7triggerEv')
