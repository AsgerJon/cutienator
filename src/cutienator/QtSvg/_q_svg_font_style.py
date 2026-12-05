"""
QSvgFontStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgFontStyle to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtGui import QFont
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgFontStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgFontStyle: a plain Python object standing in
  front of one C++ QSvgFontStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgFontStyle is built
  on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgFontStyle around as a copy, so every C++ QSvgFontStyle
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgFontStyle that has a ritual and that Python can
  call so far, 10 names in all: 'apply', 'revert', 'type', 'setSize',
  'setTextAnchor', 'setFamily', 'setStyle', 'setVariant', 'setWeight',
  'qfont'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QSvgFontStyle that Python can read are attributes, 13 in
  all: 'm_qfont', 'm_weight', 'm_textAnchor', 'm_oldSvgFont', 'm_oldQFont',
  'm_oldTextAnchor', 'm_oldWeight', 'm_familySet', 'm_sizeSet', 'm_styleSet',
  'm_variantSet', 'm_weightSet', 'm_textAnchorSet'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgFontStyle::~QSvgFontStyle()': the destructor: Python removes
    its C++ QSvgFontStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgFontStyle is created at the first use, not by
    'QSvgFontStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgFontStyle back gives a copy the ritual made for
    Python, in a new cute QSvgFontStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgFontStyle'

  #  A C++ QSvgFontStyle Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgFontStyle'

  #  Qt's '~QSvgFontStyle()'. Naming it makes this a value class: Python owns
  #  every C++ QSvgFontStyle behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSvgFontStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgFontStyle, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_qfont = Field()
  m_weight = Field()
  m_textAnchor = Field()
  m_oldSvgFont = Field()
  m_oldQFont = Field()
  m_oldTextAnchor = Field()
  m_oldWeight = Field()
  m_familySet = Field()
  m_sizeSet = Field()
  m_styleSet = Field()
  m_variantSet = Field()
  m_weightSet = Field()
  m_textAnchorSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_qfont.GET
  def _getM_qfont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QSvgFontStyle::m_qfont' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSvgFontStyle. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QSvgFontStyle::m_qfont
    address = self.uglySide.call('ritual_get_13QSvgFontStyle7m_qfont')
    return QFont._cuteInside(address, self)

  @m_weight.GET
  def _getM_weight(self) -> int:
    """
    Reads Qt's data member 'int QSvgFontStyle::m_weight'.
    """
    #  reads the data member int QSvgFontStyle::m_weight
    return self.uglySide.call('ritual_get_13QSvgFontStyle8m_weight')

  @m_textAnchor.GET
  def _getM_textAnchor(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QSvgFontStyle::m_textAnchor'.
    """
    #  reads the data member Qt::Alignment QSvgFontStyle::m_textAnchor
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_13QSvgFontStyle12m_textAnchor',
    ))

  @m_oldSvgFont.GET
  def _getM_oldSvgFont(self) -> Optional[QSvgFont]:
    """
    Reads Qt's data member 'QSvgFont * QSvgFontStyle::m_oldSvgFont'.
    """
    #  reads the data member QSvgFont * QSvgFontStyle::m_oldSvgFont
    address = self.uglySide.call('ritual_get_13QSvgFontStyle12m_oldSvgFont')
    from . import QSvgFont
    return QSvgFont._cuteAt(address)

  @m_oldQFont.GET
  def _getM_oldQFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QSvgFontStyle::m_oldQFont' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSvgFontStyle. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QSvgFontStyle::m_oldQFont
    address = self.uglySide.call('ritual_get_13QSvgFontStyle10m_oldQFont')
    return QFont._cuteInside(address, self)

  @m_oldTextAnchor.GET
  def _getM_oldTextAnchor(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QSvgFontStyle::m_oldTextAnchor'.
    """
    #  reads the data member Qt::Alignment QSvgFontStyle::m_oldTextAnchor
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_13QSvgFontStyle15m_oldTextAnchor',
    ))

  @m_oldWeight.GET
  def _getM_oldWeight(self) -> int:
    """
    Reads Qt's data member 'int QSvgFontStyle::m_oldWeight'.
    """
    #  reads the data member int QSvgFontStyle::m_oldWeight
    return self.uglySide.call('ritual_get_13QSvgFontStyle11m_oldWeight')

  @m_familySet.GET
  def _getM_familySet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFontStyle::m_familySet'.
    """
    #  reads the data member uint QSvgFontStyle::m_familySet
    return self.uglySide.call('ritual_get_13QSvgFontStyle11m_familySet')

  @m_sizeSet.GET
  def _getM_sizeSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFontStyle::m_sizeSet'.
    """
    #  reads the data member uint QSvgFontStyle::m_sizeSet
    return self.uglySide.call('ritual_get_13QSvgFontStyle9m_sizeSet')

  @m_styleSet.GET
  def _getM_styleSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFontStyle::m_styleSet'.
    """
    #  reads the data member uint QSvgFontStyle::m_styleSet
    return self.uglySide.call('ritual_get_13QSvgFontStyle10m_styleSet')

  @m_variantSet.GET
  def _getM_variantSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFontStyle::m_variantSet'.
    """
    #  reads the data member uint QSvgFontStyle::m_variantSet
    return self.uglySide.call('ritual_get_13QSvgFontStyle12m_variantSet')

  @m_weightSet.GET
  def _getM_weightSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFontStyle::m_weightSet'.
    """
    #  reads the data member uint QSvgFontStyle::m_weightSet
    return self.uglySide.call('ritual_get_13QSvgFontStyle11m_weightSet')

  @m_textAnchorSet.GET
  def _getM_textAnchorSet(self) -> int:
    """
    Reads Qt's data member 'uint QSvgFontStyle::m_textAnchorSet'.
    """
    #  reads the data member uint QSvgFontStyle::m_textAnchorSet
    return self.uglySide.call('ritual_get_13QSvgFontStyle15m_textAnchorSet')

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgFontStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgFontStyle::type() const
    ritual = 'ritual_ZNK13QSvgFontStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QSvgFontStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def qfont(self) -> QFont:
    """
    Calls Qt's 'const QFont &QSvgFontStyle::qfont() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#qfont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  const QFont &QSvgFontStyle::qfont() const
    address = self.uglySide.call('ritual_ZNK13QSvgFontStyle5qfontEv')
    return QFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_qfont.SET
  def _setM_qfont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QSvgFontStyle::m_qfont'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFont):
      raise TypeException('m_qfont', value, QFont)
    #  writes the data member QFont QSvgFontStyle::m_qfont
    self.uglySide.call(
        'ritual_set_13QSvgFontStyle7m_qfont', self._valueOf(value),
    )

  @m_weight.SET
  def _setM_weight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgFontStyle::m_weight'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weight', value, int)
    #  writes the data member int QSvgFontStyle::m_weight
    self.uglySide.call('ritual_set_13QSvgFontStyle8m_weight', value)

  @m_textAnchor.SET
  def _setM_textAnchor(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QSvgFontStyle::m_textAnchor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_textAnchor', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QSvgFontStyle::m_textAnchor
    self.uglySide.call(
        'ritual_set_13QSvgFontStyle12m_textAnchor', value.value,
    )

  @m_oldSvgFont.SET
  def _setM_oldSvgFont(self, value: QSvgFont) -> None:
    """
    Writes Qt's data member 'QSvgFont * QSvgFontStyle::m_oldSvgFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgFont
    if not isinstance(value, (QSvgFont, NoneType)):
      raise TypeException('m_oldSvgFont', value, QSvgFont, NoneType)
    #  writes the data member QSvgFont * QSvgFontStyle::m_oldSvgFont
    self.uglySide.call(
        'ritual_set_13QSvgFontStyle12m_oldSvgFont', self._addressOf(value),
    )

  @m_oldQFont.SET
  def _setM_oldQFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QSvgFontStyle::m_oldQFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFont):
      raise TypeException('m_oldQFont', value, QFont)
    #  writes the data member QFont QSvgFontStyle::m_oldQFont
    self.uglySide.call(
        'ritual_set_13QSvgFontStyle10m_oldQFont', self._valueOf(value),
    )

  @m_oldTextAnchor.SET
  def _setM_oldTextAnchor(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QSvgFontStyle::m_oldTextAnchor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_oldTextAnchor', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QSvgFontStyle::m_oldTextAnchor
    self.uglySide.call(
        'ritual_set_13QSvgFontStyle15m_oldTextAnchor', value.value,
    )

  @m_oldWeight.SET
  def _setM_oldWeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSvgFontStyle::m_oldWeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_oldWeight', value, int)
    #  writes the data member int QSvgFontStyle::m_oldWeight
    self.uglySide.call('ritual_set_13QSvgFontStyle11m_oldWeight', value)

  @m_familySet.SET
  def _setM_familySet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFontStyle::m_familySet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_familySet', value, int)
    #  writes the data member uint QSvgFontStyle::m_familySet
    self.uglySide.call('ritual_set_13QSvgFontStyle11m_familySet', value)

  @m_sizeSet.SET
  def _setM_sizeSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFontStyle::m_sizeSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sizeSet', value, int)
    #  writes the data member uint QSvgFontStyle::m_sizeSet
    self.uglySide.call('ritual_set_13QSvgFontStyle9m_sizeSet', value)

  @m_styleSet.SET
  def _setM_styleSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFontStyle::m_styleSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_styleSet', value, int)
    #  writes the data member uint QSvgFontStyle::m_styleSet
    self.uglySide.call('ritual_set_13QSvgFontStyle10m_styleSet', value)

  @m_variantSet.SET
  def _setM_variantSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFontStyle::m_variantSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_variantSet', value, int)
    #  writes the data member uint QSvgFontStyle::m_variantSet
    self.uglySide.call('ritual_set_13QSvgFontStyle12m_variantSet', value)

  @m_weightSet.SET
  def _setM_weightSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFontStyle::m_weightSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weightSet', value, int)
    #  writes the data member uint QSvgFontStyle::m_weightSet
    self.uglySide.call('ritual_set_13QSvgFontStyle11m_weightSet', value)

  @m_textAnchorSet.SET
  def _setM_textAnchorSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSvgFontStyle::m_textAnchorSet'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textAnchorSet', value, int)
    #  writes the data member uint QSvgFontStyle::m_textAnchorSet
    self.uglySide.call('ritual_set_13QSvgFontStyle15m_textAnchorSet', value)

  @overload(float)
  def setSize(self, size: float) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::setSize(qreal size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#setSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void QSvgFontStyle::setSize(qreal size)
    self.uglySide.call('ritual_ZN13QSvgFontStyle7setSizeEd', size)

  @overload(Qt.Alignment)
  def setTextAnchor(self, anchor: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::setTextAnchor(Qt::Alignment anchor)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#setTextAnchor

    Parameters
    ----------

    anchor : Qt.Alignment
      Passed on as its number.
    """
    #  void QSvgFontStyle::setTextAnchor(Qt::Alignment anchor)
    self.uglySide.call(
        'ritual_ZN13QSvgFontStyle13setTextAnchorE6QFlagsIN2Qt13AlignmentFla'
        'gEE',
        anchor.value,
    )

  @overload(str)
  def setFamily(self, family: str) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::setFamily(const QString &family)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#setFamily

    Parameters
    ----------

    family : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgFontStyle::setFamily(const QString &family)
    self.uglySide.call(
        'ritual_ZN13QSvgFontStyle9setFamilyERK7QString', family,
    )

  @overload(QFont.Style)
  def setStyle(self, fontStyle: QFont.Style) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::setStyle(QFont::Style fontStyle)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#setStyle

    Parameters
    ----------

    fontStyle : QFont.Style
      Passed on as its number.
    """
    #  void QSvgFontStyle::setStyle(QFont::Style fontStyle)
    self.uglySide.call(
        'ritual_ZN13QSvgFontStyle8setStyleEN5QFont5StyleE', fontStyle.value,
    )

  @overload(QFont.Capitalization)
  def setVariant(self, fontVariant: QFont.Capitalization) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::setVariant(QFont::Capitalization
    fontVariant)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#setVariant

    Parameters
    ----------

    fontVariant : QFont.Capitalization
      Passed on as its number.
    """
    #  void QSvgFontStyle::setVariant(QFont::Capitalization fontVariant)
    self.uglySide.call(
        'ritual_ZN13QSvgFontStyle10setVariantEN5QFont14CapitalizationE',
        fontVariant.value,
    )

  @overload(int)
  def setWeight(self, weight: int) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::setWeight(int weight)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#setWeight

    Parameters
    ----------

    weight : int
      Passed on as it is.
    """
    #  void QSvgFontStyle::setWeight(int weight)
    self.uglySide.call('ritual_ZN13QSvgFontStyle9setWeightEi', weight)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgFontStyle:
    """
    Gives a new QSvgFontStyle made by Qt's copy constructor: a C++
    QSvgFontStyle of its own, which Python owns, holding what this one holds.
    """
    return QSvgFontStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgFontStyle:
    """As '__copy__': C++ copies a QSvgFontStyle whole."""
    return QSvgFontStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSvgFontStyle::QSvgFontStyle()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#QSvgFontStyle
    """
    #  QSvgFontStyle::QSvgFontStyle()
    self._noteCreation(QSvgFontStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgFontStyleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSvgFontStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgFontStyle::QSvgFontStyle(const
    QSvgFontStyle &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#QSvgFontStyle

    Parameters
    ----------

    other : QSvgFontStyle
      Passed on as a value: Qt reads the C++ QSvgFontStyle, which stays
      Python's own.
    """
    #  QSvgFontStyle::QSvgFontStyle(const QSvgFontStyle &other)
    self._noteCreation(QSvgFontStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgFontStyleC1ERKS_', self._valueOf(other),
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def apply(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::apply(QPainter *p, const QSvgNode *node,
    QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#apply

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgFontStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN13QSvgFontStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraSt'
        'ates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QSvgFontStyle5applyEP8QPainterPK8QSvgNodeR15QSvgE'
          'xtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgFontStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgfontstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgFontStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN13QSvgFontStyle6revertEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QSvgFontStyle6revertEP8QPainterR15QSvgExtraStates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
