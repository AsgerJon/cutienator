"""
QBinaryJsonPrivate::DocumentFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBinaryJsonPrivate::DocumentFrame to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QBinaryJsonPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DocumentFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBinaryJsonPrivate::DocumentFrame: a plain Python
  object standing in front of one C++ QBinaryJsonPrivate::DocumentFrame.

  C++ hands a QBinaryJsonPrivate::DocumentFrame around as a copy, so every
  C++ QBinaryJsonPrivate::DocumentFrame behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QBinaryJsonPrivate::DocumentFrame yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QBinaryJsonPrivate::DocumentFrame that Python can read are attributes, 6 in
  all: 'base', 'key', 'object', 'array', 'index', 'isObject'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBinaryJsonPrivate::DocumentFrame::~DocumentFrame()': the
    destructor: Python removes its C++ QBinaryJsonPrivate::DocumentFrame by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QBinaryJsonPrivate::DocumentFrame is created at the first use,
    not by 'QBinaryJsonPrivate::DocumentFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBinaryJsonPrivate::DocumentFrame back gives a copy
    the ritual made for Python, in a new cute
    QBinaryJsonPrivate::DocumentFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBinaryJsonPrivate::DocumentFrame'

  #  Qt's '~QBinaryJsonPrivate::DocumentFrame()'. Naming it makes this a
  #  value class: Python owns every C++ QBinaryJsonPrivate::DocumentFrame
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18QBinaryJsonPrivate13DocumentFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBinaryJsonPrivate::DocumentFrame, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  base = Field()
  key = Field()
  object = Field()
  array = Field()
  index = Field()
  isObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.GET
  def _getBase(self) -> Optional[QBinaryJsonPrivate.Base]:
    """
    Reads Qt's data member 'const QBinaryJsonPrivate::Base *
    QBinaryJsonPrivate::DocumentFrame::base'.
    """
    #  reads the data member const Base *
    #      QBinaryJsonPrivate::DocumentFrame::base
    address = self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate13DocumentFrame4base',
    )
    return QBinaryJsonPrivate.Base._cuteAt(address)

  @key.GET
  def _getKey(self) -> str:
    """
    Reads Qt's data member 'QString QBinaryJsonPrivate::DocumentFrame::key'.
    """
    #  reads the data member QString QBinaryJsonPrivate::DocumentFrame::key
    return self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate13DocumentFrame3key',
    )

  @object.GET
  def _getObject(self) -> QJsonObject:
    """
    Reads Qt's data member 'QJsonObject
    QBinaryJsonPrivate::DocumentFrame::object' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBinaryJsonPrivate::DocumentFrame. It keeps this object alive while it is
    held.
    """
    #  reads the data member QJsonObject
    #      QBinaryJsonPrivate::DocumentFrame::object
    address = self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate13DocumentFrame6object',
    )
    from ..QtCore import QJsonObject
    return QJsonObject._cuteInside(address, self)

  @array.GET
  def _getArray(self) -> QJsonArray:
    """
    Reads Qt's data member 'QJsonArray
    QBinaryJsonPrivate::DocumentFrame::array' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBinaryJsonPrivate::DocumentFrame. It keeps this object alive while it is
    held.
    """
    #  reads the data member QJsonArray
    #      QBinaryJsonPrivate::DocumentFrame::array
    address = self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate13DocumentFrame5array',
    )
    from ..QtCore import QJsonArray
    return QJsonArray._cuteInside(address, self)

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'uint QBinaryJsonPrivate::DocumentFrame::index'.
    """
    #  reads the data member uint QBinaryJsonPrivate::DocumentFrame::index
    return self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate13DocumentFrame5index',
    )

  @isObject.GET
  def _getIsObject(self) -> bool:
    """
    Reads Qt's data member 'bool
    QBinaryJsonPrivate::DocumentFrame::isObject'.
    """
    #  reads the data member bool QBinaryJsonPrivate::DocumentFrame::isObject
    return self.uglySide.call(
        'ritual_get_18QBinaryJsonPrivate13DocumentFrame8isObject',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @base.SET
  def _setBase(self, value: QBinaryJsonPrivate.Base) -> None:
    """
    Writes Qt's data member 'const QBinaryJsonPrivate::Base *
    QBinaryJsonPrivate::DocumentFrame::base'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QBinaryJsonPrivate.Base, NoneType)):
      raise TypeException('base', value, QBinaryJsonPrivate.Base, NoneType)
    #  writes the data member const Base *
    #      QBinaryJsonPrivate::DocumentFrame::base
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate13DocumentFrame4base',
        self._addressOf(value),
    )

  @key.SET
  def _setKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBinaryJsonPrivate::DocumentFrame::key'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('key', value, str)
    #  writes the data member QString QBinaryJsonPrivate::DocumentFrame::key
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate13DocumentFrame3key', value,
    )

  @object.SET
  def _setObject(self, value: QJsonObject) -> None:
    """
    Writes Qt's data member 'QJsonObject
    QBinaryJsonPrivate::DocumentFrame::object'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QJsonObject
    if not isinstance(value, QJsonObject):
      raise TypeException('object', value, QJsonObject)
    #  writes the data member QJsonObject
    #      QBinaryJsonPrivate::DocumentFrame::object
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate13DocumentFrame6object',
        self._valueOf(value),
    )

  @array.SET
  def _setArray(self, value: QJsonArray) -> None:
    """
    Writes Qt's data member 'QJsonArray
    QBinaryJsonPrivate::DocumentFrame::array'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QJsonArray
    if not isinstance(value, QJsonArray):
      raise TypeException('array', value, QJsonArray)
    #  writes the data member QJsonArray
    #      QBinaryJsonPrivate::DocumentFrame::array
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate13DocumentFrame5array',
        self._valueOf(value),
    )

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QBinaryJsonPrivate::DocumentFrame::index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member uint QBinaryJsonPrivate::DocumentFrame::index
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate13DocumentFrame5index', value,
    )

  @isObject.SET
  def _setIsObject(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QBinaryJsonPrivate::DocumentFrame::isObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isObject', value, bool)
    #  writes the data member bool
    #      QBinaryJsonPrivate::DocumentFrame::isObject
    self.uglySide.call(
        'ritual_set_18QBinaryJsonPrivate13DocumentFrame8isObject', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DocumentFrame:
    """
    Gives a new QBinaryJsonPrivate::DocumentFrame made by Qt's copy
    constructor: a C++ QBinaryJsonPrivate::DocumentFrame of its own, which
    Python owns, holding what this one holds.
    """
    return DocumentFrame(self)

  def __deepcopy__(self, memo: dict) -> DocumentFrame:
    """As '__copy__': C++ copies a QBinaryJsonPrivate::DocumentFrame whole."""
    return DocumentFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QBinaryJsonPrivate.Base'])
  @overload(NoneType)
  @overload(WAIT['QBinaryJsonPrivate.Base'], str)
  @overload(NoneType, str)
  def __init__(
      self,
      b: Optional[QBinaryJsonPrivate.Base],
      k: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's
    'QBinaryJsonPrivate::DocumentFrame::DocumentFrame(const Base *b, QString
    k)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-documentframe.html

    Parameters
    ----------

    b : Optional[QBinaryJsonPrivate.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    k : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QBinaryJsonPrivate::DocumentFrame::DocumentFrame(const Base *b,
    #      QString k)
    self._noteCreation(DocumentFrame, lambda: Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN18QBinaryJsonPrivate13DocumentFrameC1EPKNS_4BaseE7QString',
        self._addressOf(b), k,
    ))

  @overload(THIS)
  def __init__(self, other: DocumentFrame) -> None:
    """
    Notes what was given, for Qt's
    'QBinaryJsonPrivate::DocumentFrame::DocumentFrame(const
    QBinaryJsonPrivate::DocumentFrame &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-documentframe.html

    Parameters
    ----------

    other : DocumentFrame
      Passed on as a value: Qt reads the C++
      QBinaryJsonPrivate::DocumentFrame, which stays Python's own.
    """
    #  QBinaryJsonPrivate::DocumentFrame::DocumentFrame(const
    #      QBinaryJsonPrivate::DocumentFrame &other)
    self._noteCreation(DocumentFrame, lambda: Rituals.callFrom(
        'QtCore5Compat',
        'ritual_ZN18QBinaryJsonPrivate13DocumentFrameC1ERKS0_',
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
