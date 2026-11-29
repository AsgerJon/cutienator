"""
QQmlJS::AST::StringLiteralPropertyName binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::StringLiteralPropertyName to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StringLiteralPropertyName(QQmlJS.AST.PropertyName):
  """
  The cute side of Qt's QQmlJS::AST::StringLiteralPropertyName: a plain
  Python object standing in front of one C++
  QQmlJS::AST::StringLiteralPropertyName.

  It is built on the cute 'QQmlJS::AST::PropertyName', as Qt's
  QQmlJS::AST::StringLiteralPropertyName is built on Qt's
  QQmlJS::AST::PropertyName, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::StringLiteralPropertyName that has a
  ritual and that Python can call so far, 1 name in all: 'asString'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::StringLiteralPropertyName that Python can read are attributes,
  1 in all: 'id'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlJS::AST::StringLiteralPropertyName::accept0(BaseVisitor
    *visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute class
    yet.

  What to expect
  --------------

  - The C++ QQmlJS::AST::StringLiteralPropertyName is created at the first
    use, not by 'QQmlJS::AST::StringLiteralPropertyName(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::StringLiteralPropertyName.
  - Each name of Qt's QQmlJS::AST::StringLiteralPropertyName that has no cute
    function yet, 'accept0', holds a function that raises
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
  __qt_class__ = 'QQmlJS::AST::StringLiteralPropertyName'

  #  A C++ QQmlJS::AST::StringLiteralPropertyName Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_StringLiteralPropertyName'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::StringLiteralPropertyName, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::StringLiteralPropertyName::id'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::StringLiteralPropertyName::id
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST25StringLiteralPropertyName2id',
    )

  def asString(self) -> str:
    """
    Calls Qt's 'QString QQmlJS::AST::StringLiteralPropertyName::asString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-stringliteralpropertyname.html#asString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJS::AST::StringLiteralPropertyName::asString() const
    ritual = 'ritual_ZNK6QQmlJS3AST25StringLiteralPropertyName8asStringEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST25StringLiteralPropertyName8asStringEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::StringLiteralPropertyName::id'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::StringLiteralPropertyName::id
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST25StringLiteralPropertyName2id', value,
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

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool], n: str) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::StringLiteralPropertyName::StringLiteralPropertyName(
    QStringView n)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-stringliteralpropertyname.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::StringLiteralPropertyName::StringLiteralPropertyName(
    #      QStringView n)
    self._noteCreation(StringLiteralPropertyName, lambda: Rituals.call(
        'ritual_ZN6QQmlJS3AST25StringLiteralPropertyNameC1E11QStringView',
        self._addressOf(pool), n,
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

  @staticmethod
  def accept0(*__, **_) -> Never:
    """
    Qt's 'void QQmlJS::AST::StringLiteralPropertyName::accept0(BaseVisitor
    *visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlJS.AST.StringLiteralPropertyName.accept0' has no cute "
        "function yet. Qt's 'void "
        "QQmlJS::AST::StringLiteralPropertyName::accept0(BaseVisitor "
        "*visitor)': names 'QQmlJS::AST::BaseVisitor', which has no cute "
        "class yet.")
