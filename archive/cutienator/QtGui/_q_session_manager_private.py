"""
QSessionManagerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qsessionmanager_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSessionManagerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSessionManagerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QSessionManagerPrivate: a plain Python object
  standing in front of one C++ QSessionManagerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QSessionManagerPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's QSessionManagerPrivate yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSessionManagerPrivate
  that Python can read are attributes, 1 in all: 'platformSessionManager';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSessionManagerPrivate::~QSessionManagerPrivate()': the destructor:
    Python never removes a C++ QSessionManagerPrivate.

  What to expect
  --------------

  - The C++ QSessionManagerPrivate is created at the first use, not by
    'QSessionManagerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSessionManagerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSessionManagerPrivate'

  #  A C++ QSessionManagerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSessionManagerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSessionManagerPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  platformSessionManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @platformSessionManager.GET
  def _getPlatformSessionManager(self) -> Optional[QPlatformSessionManager]:
    """
    Reads Qt's data member 'QPlatformSessionManager *
    QSessionManagerPrivate::platformSessionManager'.
    """
    #  reads the data member QPlatformSessionManager *
    #      QSessionManagerPrivate::platformSessionManager
    address = self.uglySide.call(
        'ritual_get_22QSessionManagerPrivate22platformSessionManager',
    )
    from . import QPlatformSessionManager
    return QPlatformSessionManager._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @platformSessionManager.SET
  def _setPlatformSessionManager(
      self,
      value: QPlatformSessionManager,
  ) -> None:
    """
    Writes Qt's data member 'QPlatformSessionManager *
    QSessionManagerPrivate::platformSessionManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QPlatformSessionManager
    if not isinstance(value, (QPlatformSessionManager, NoneType)):
      raise TypeException(
          'platformSessionManager', value, QPlatformSessionManager, NoneType)
    #  writes the data member QPlatformSessionManager *
    #      QSessionManagerPrivate::platformSessionManager
    self.uglySide.call(
        'ritual_set_22QSessionManagerPrivate22platformSessionManager',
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

  @overload(str, str)
  def __init__(self, id: str, key: str) -> None:
    """
    Notes what was given, for Qt's
    'QSessionManagerPrivate::QSessionManagerPrivate(const QString &id, const
    QString &key)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsessionmanagerprivate.html#QSessionManagerPrivate

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QSessionManagerPrivate::QSessionManagerPrivate(const QString &id,
    #      const QString &key)
    self._noteCreation(QSessionManagerPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QSessionManagerPrivateC1ERK7QStringS2_',
        id, key,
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
