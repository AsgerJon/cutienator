"""
QCharAttributes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qunicodetools_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCharAttributes to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCharAttributes(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCharAttributes: a plain Python object standing in
  front of one C++ QCharAttributes.

  C++ hands a QCharAttributes around as a copy, so every C++ QCharAttributes
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCharAttributes yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCharAttributes that Python
  can read are attributes, 8 in all: 'graphemeBoundary', 'wordBreak',
  'sentenceBoundary', 'lineBreak', 'whiteSpace', 'wordStart', 'wordEnd',
  'mandatoryBreak'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCharAttributes::~QCharAttributes()': the destructor: Python
    removes its C++ QCharAttributes by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCharAttributes is created at the first use, not by
    'QCharAttributes(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCharAttributes back gives a copy the ritual made for
    Python, in a new cute QCharAttributes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCharAttributes'

  #  Qt's '~QCharAttributes()'. Naming it makes this a value class: Python
  #  owns every C++ QCharAttributes behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QCharAttributesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCharAttributes, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  graphemeBoundary = Field()
  wordBreak = Field()
  sentenceBoundary = Field()
  lineBreak = Field()
  whiteSpace = Field()
  wordStart = Field()
  wordEnd = Field()
  mandatoryBreak = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @graphemeBoundary.GET
  def _getGraphemeBoundary(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::graphemeBoundary'.
    """
    #  reads the data member uchar QCharAttributes::graphemeBoundary
    return self.uglySide.call(
        'ritual_get_15QCharAttributes16graphemeBoundary',
    )

  @wordBreak.GET
  def _getWordBreak(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::wordBreak'.
    """
    #  reads the data member uchar QCharAttributes::wordBreak
    return self.uglySide.call('ritual_get_15QCharAttributes9wordBreak')

  @sentenceBoundary.GET
  def _getSentenceBoundary(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::sentenceBoundary'.
    """
    #  reads the data member uchar QCharAttributes::sentenceBoundary
    return self.uglySide.call(
        'ritual_get_15QCharAttributes16sentenceBoundary',
    )

  @lineBreak.GET
  def _getLineBreak(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::lineBreak'.
    """
    #  reads the data member uchar QCharAttributes::lineBreak
    return self.uglySide.call('ritual_get_15QCharAttributes9lineBreak')

  @whiteSpace.GET
  def _getWhiteSpace(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::whiteSpace'.
    """
    #  reads the data member uchar QCharAttributes::whiteSpace
    return self.uglySide.call('ritual_get_15QCharAttributes10whiteSpace')

  @wordStart.GET
  def _getWordStart(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::wordStart'.
    """
    #  reads the data member uchar QCharAttributes::wordStart
    return self.uglySide.call('ritual_get_15QCharAttributes9wordStart')

  @wordEnd.GET
  def _getWordEnd(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::wordEnd'.
    """
    #  reads the data member uchar QCharAttributes::wordEnd
    return self.uglySide.call('ritual_get_15QCharAttributes7wordEnd')

  @mandatoryBreak.GET
  def _getMandatoryBreak(self) -> int:
    """
    Reads Qt's data member 'uchar QCharAttributes::mandatoryBreak'.
    """
    #  reads the data member uchar QCharAttributes::mandatoryBreak
    return self.uglySide.call('ritual_get_15QCharAttributes14mandatoryBreak')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @graphemeBoundary.SET
  def _setGraphemeBoundary(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::graphemeBoundary'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('graphemeBoundary', value, int)
    #  writes the data member uchar QCharAttributes::graphemeBoundary
    self.uglySide.call(
        'ritual_set_15QCharAttributes16graphemeBoundary', value,
    )

  @wordBreak.SET
  def _setWordBreak(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::wordBreak'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wordBreak', value, int)
    #  writes the data member uchar QCharAttributes::wordBreak
    self.uglySide.call('ritual_set_15QCharAttributes9wordBreak', value)

  @sentenceBoundary.SET
  def _setSentenceBoundary(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::sentenceBoundary'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sentenceBoundary', value, int)
    #  writes the data member uchar QCharAttributes::sentenceBoundary
    self.uglySide.call(
        'ritual_set_15QCharAttributes16sentenceBoundary', value,
    )

  @lineBreak.SET
  def _setLineBreak(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::lineBreak'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineBreak', value, int)
    #  writes the data member uchar QCharAttributes::lineBreak
    self.uglySide.call('ritual_set_15QCharAttributes9lineBreak', value)

  @whiteSpace.SET
  def _setWhiteSpace(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::whiteSpace'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('whiteSpace', value, int)
    #  writes the data member uchar QCharAttributes::whiteSpace
    self.uglySide.call('ritual_set_15QCharAttributes10whiteSpace', value)

  @wordStart.SET
  def _setWordStart(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::wordStart'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wordStart', value, int)
    #  writes the data member uchar QCharAttributes::wordStart
    self.uglySide.call('ritual_set_15QCharAttributes9wordStart', value)

  @wordEnd.SET
  def _setWordEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::wordEnd'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wordEnd', value, int)
    #  writes the data member uchar QCharAttributes::wordEnd
    self.uglySide.call('ritual_set_15QCharAttributes7wordEnd', value)

  @mandatoryBreak.SET
  def _setMandatoryBreak(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar QCharAttributes::mandatoryBreak'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mandatoryBreak', value, int)
    #  writes the data member uchar QCharAttributes::mandatoryBreak
    self.uglySide.call('ritual_set_15QCharAttributes14mandatoryBreak', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCharAttributes:
    """
    Gives a new QCharAttributes made by Qt's copy constructor: a C++
    QCharAttributes of its own, which Python owns, holding what this one
    holds.
    """
    return QCharAttributes(self)

  def __deepcopy__(self, memo: dict) -> QCharAttributes:
    """As '__copy__': C++ copies a QCharAttributes whole."""
    return QCharAttributes(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCharAttributes::QCharAttributes()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcharattributes.html#QCharAttributes
    """
    #  QCharAttributes::QCharAttributes()
    self._noteCreation(QCharAttributes, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QCharAttributesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCharAttributes) -> None:
    """
    Notes what was given, for Qt's 'QCharAttributes::QCharAttributes(const
    QCharAttributes &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcharattributes.html#QCharAttributes

    Parameters
    ----------

    other : QCharAttributes
      Passed on as a value: Qt reads the C++ QCharAttributes, which stays
      Python's own.
    """
    #  QCharAttributes::QCharAttributes(const QCharAttributes &other)
    self._noteCreation(QCharAttributes, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QCharAttributesC1ERKS_', self._valueOf(other),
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
