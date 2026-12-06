"""
QTextObjectHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QTextObjectHandler to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextObjectHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextObjectHandler: a plain Python object standing in
  front of one C++ QTextObjectHandler.

  C++ hands a QTextObjectHandler around as a copy, so every C++
  QTextObjectHandler behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTextObjectHandler yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QTextObjectHandler that
  Python can read are attributes, 2 in all: 'iface', 'component'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextObjectHandler::~QTextObjectHandler()': the destructor: Python
    removes its C++ QTextObjectHandler by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QObject>
    QTextObjectHandler::component': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QTextObjectHandler is created at the first use, not by
    'QTextObjectHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextObjectHandler back gives a copy the ritual made
    for Python, in a new cute QTextObjectHandler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextObjectHandler'

  #  Qt's '~QTextObjectHandler()'. Naming it makes this a value class: Python
  #  owns every C++ QTextObjectHandler behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QTextObjectHandlerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextObjectHandler, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  iface = Field()
  component = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iface.GET
  def _getIface(self) -> Optional[QTextObjectInterface]:
    """
    Reads Qt's data member 'QTextObjectInterface *
    QTextObjectHandler::iface'.
    """
    #  reads the data member QTextObjectInterface * QTextObjectHandler::iface
    address = self.uglySide.call('ritual_get_18QTextObjectHandler5iface')
    from . import QTextObjectInterface
    return QTextObjectInterface._cuteAt(address)

  @component.GET
  def _getComponent(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject> QTextObjectHandler::component'.
    """
    #  reads the data member QPointer<QObject> QTextObjectHandler::component
    address = self.uglySide.call('ritual_get_18QTextObjectHandler9component')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @iface.SET
  def _setIface(self, value: QTextObjectInterface) -> None:
    """
    Writes Qt's data member 'QTextObjectInterface *
    QTextObjectHandler::iface'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QTextObjectInterface
    if not isinstance(value, (QTextObjectInterface, NoneType)):
      raise TypeException('iface', value, QTextObjectInterface, NoneType)
    #  writes the data member QTextObjectInterface *
    #      QTextObjectHandler::iface
    self.uglySide.call(
        'ritual_set_18QTextObjectHandler5iface',
        self._addressOf(value, 'QTextObjectInterface'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextObjectHandler:
    """
    Gives a new QTextObjectHandler made by Qt's copy constructor: a C++
    QTextObjectHandler of its own, which Python owns, holding what this one
    holds.
    """
    return QTextObjectHandler(self)

  def __deepcopy__(self, memo: dict) -> QTextObjectHandler:
    """As '__copy__': C++ copies a QTextObjectHandler whole."""
    return QTextObjectHandler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTextObjectHandler::QTextObjectHandler()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextobjecthandler.html#QTextObjectHandler
    """
    #  QTextObjectHandler::QTextObjectHandler()
    self._noteCreation(QTextObjectHandler, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextObjectHandlerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextObjectHandler) -> None:
    """
    Notes what was given, for Qt's
    'QTextObjectHandler::QTextObjectHandler(const QTextObjectHandler
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextobjecthandler.html#QTextObjectHandler

    Parameters
    ----------

    other : QTextObjectHandler
      Passed on as a value: Qt reads the C++ QTextObjectHandler, which stays
      Python's own.
    """
    #  QTextObjectHandler::QTextObjectHandler(const QTextObjectHandler
    #      &other)
    self._noteCreation(QTextObjectHandler, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextObjectHandlerC1ERKS_',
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


#  Qt's 'QHash<int, QTextObjectHandler>', which 'QHash[int,
#  QTextObjectHandler]' gives. It is completed here, in the file of the class
#  whose rituals it has. Qt has a name of its own for it.
HandlerHash = QHash.createSpecialization(
    int, QTextObjectHandler, 'value',
    name='HandlerHash',
    make='ritual_map_make_QHash_int_QTextObjectHandler',
    put='ritual_map_put_QHash_int_QTextObjectHandler',
    size='ritual_map_size_QHash_int_QTextObjectHandler',
    key='ritual_map_key_QHash_int_QTextObjectHandler',
    value='ritual_map_value_QHash_int_QTextObjectHandler',
    has='ritual_map_has_QHash_int_QTextObjectHandler',
    get='ritual_map_get_QHash_int_QTextObjectHandler',
    drop='ritual_map_drop_QHash_int_QTextObjectHandler',
)
