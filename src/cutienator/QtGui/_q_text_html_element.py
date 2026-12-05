"""
QTextHtmlElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTextHtmlElement to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QTextHTMLElements


class QTextHtmlElement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextHtmlElement: a plain Python object standing in
  front of one C++ QTextHtmlElement.

  C++ hands a QTextHtmlElement around as a copy, so every C++
  QTextHtmlElement behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTextHtmlElement yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QTextHtmlElement that Python
  can read are attributes, 2 in all: 'name', 'id'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextHtmlElement::~QTextHtmlElement()': the destructor: Python
    removes its C++ QTextHtmlElement by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextHtmlElement is created at the first use, not by
    'QTextHtmlElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextHtmlElement back gives a copy the ritual made
    for Python, in a new cute QTextHtmlElement.
  """

  #  The enums Qt writes inside QTextHtmlElement, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DisplayMode(CuteNum):
    """
    The enum 'QTextHtmlElement::DisplayMode' of Qt, with the 4 names Qt gives
    in it.
    """

    DisplayBlock = Kee[int](0)
    DisplayInline = Kee[int](1)
    DisplayTable = Kee[int](2)
    DisplayNone = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextHtmlElement'

  #  Qt's '~QTextHtmlElement()'. Naming it makes this a value class: Python
  #  owns every C++ QTextHtmlElement behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QTextHtmlElementD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextHtmlElement, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArrayView:
    """
    Reads Qt's data member 'QByteArrayView QTextHtmlElement::name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTextHtmlElement. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArrayView QTextHtmlElement::name
    address = self.uglySide.call('ritual_get_16QTextHtmlElement4name')
    from ..QtCore import QByteArrayView
    return QByteArrayView._cuteInside(address, self)

  @id.GET
  def _getId(self) -> QTextHTMLElements:
    """
    Reads Qt's data member 'QTextHTMLElements QTextHtmlElement::id'.
    """
    #  reads the data member QTextHTMLElements QTextHtmlElement::id
    return QTextHTMLElements(self.uglySide.call(
        'ritual_get_16QTextHtmlElement2id',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArrayView) -> None:
    """
    Writes Qt's data member 'QByteArrayView QTextHtmlElement::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArrayView
    if not isinstance(value, QByteArrayView):
      raise TypeException('name', value, QByteArrayView)
    #  writes the data member QByteArrayView QTextHtmlElement::name
    self.uglySide.call(
        'ritual_set_16QTextHtmlElement4name', self._valueOf(value),
    )

  @id.SET
  def _setId(self, value: QTextHTMLElements) -> None:
    """
    Writes Qt's data member 'QTextHTMLElements QTextHtmlElement::id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextHTMLElements):
      raise TypeException('id', value, QTextHTMLElements)
    #  writes the data member QTextHTMLElements QTextHtmlElement::id
    self.uglySide.call('ritual_set_16QTextHtmlElement2id', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextHtmlElement:
    """
    Gives a new QTextHtmlElement made by Qt's copy constructor: a C++
    QTextHtmlElement of its own, which Python owns, holding what this one
    holds.
    """
    return QTextHtmlElement(self)

  def __deepcopy__(self, memo: dict) -> QTextHtmlElement:
    """As '__copy__': C++ copies a QTextHtmlElement whole."""
    return QTextHtmlElement(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextHtmlElement::QTextHtmlElement()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlelement.html#QTextHtmlElement
    """
    #  QTextHtmlElement::QTextHtmlElement()
    self._noteCreation(QTextHtmlElement, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextHtmlElementC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextHtmlElement) -> None:
    """
    Notes what was given, for Qt's 'QTextHtmlElement::QTextHtmlElement(const
    QTextHtmlElement &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlelement.html#QTextHtmlElement

    Parameters
    ----------

    other : QTextHtmlElement
      Passed on as a value: Qt reads the C++ QTextHtmlElement, which stays
      Python's own.
    """
    #  QTextHtmlElement::QTextHtmlElement(const QTextHtmlElement &other)
    self._noteCreation(QTextHtmlElement, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextHtmlElementC1ERKS_', self._valueOf(other),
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
