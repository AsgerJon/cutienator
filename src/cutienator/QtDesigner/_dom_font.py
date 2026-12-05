"""
DomFont binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomFont to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomFont(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomFont: a plain Python object standing in front of
  one C++ DomFont.

  What exists
  -----------

  Every function of Qt's DomFont that has a ritual and that Python can call
  so far, 50 names in all: 'read', 'write', 'elementFamily',
  'setElementFamily', 'hasElementFamily', 'clearElementFamily',
  'elementPointSize', 'setElementPointSize', 'hasElementPointSize',
  'clearElementPointSize', 'elementWeight', 'setElementWeight',
  'hasElementWeight', 'clearElementWeight', 'elementItalic',
  'setElementItalic', 'hasElementItalic', 'clearElementItalic',
  'elementBold', 'setElementBold', 'hasElementBold', 'clearElementBold',
  'elementUnderline', 'setElementUnderline', 'hasElementUnderline',
  'clearElementUnderline', 'elementStrikeOut', 'setElementStrikeOut',
  'hasElementStrikeOut', 'clearElementStrikeOut', 'elementAntialiasing',
  'setElementAntialiasing', 'hasElementAntialiasing',
  'clearElementAntialiasing', 'elementStyleStrategy',
  'setElementStyleStrategy', 'hasElementStyleStrategy',
  'clearElementStyleStrategy', 'elementKerning', 'setElementKerning',
  'hasElementKerning', 'clearElementKerning', 'elementHintingPreference',
  'setElementHintingPreference', 'hasElementHintingPreference',
  'clearElementHintingPreference', 'elementFontWeight',
  'setElementFontWeight', 'hasElementFontWeight', 'clearElementFontWeight'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's DomFont that Python can read are attributes, 13 in all: 'm_children',
  'm_family', 'm_pointSize', 'm_weight', 'm_italic', 'm_bold', 'm_underline',
  'm_strikeOut', 'm_antialiasing', 'm_styleStrategy', 'm_kerning',
  'm_hintingPreference', 'm_fontWeight'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomFont::~DomFont()': the destructor: Python never removes a C++
    DomFont.

  What has no ritual
  ------------------

  4 of the 56 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomFont is created at the first use, not by 'DomFont(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomFont.
  """

  #  The enums Qt writes inside DomFont, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomFont::Child' of Qt, with the 12 names Qt gives in it."""

    Family = Kee[int](1)
    PointSize = Kee[int](2)
    Weight = Kee[int](4)
    Italic = Kee[int](8)
    Bold = Kee[int](16)
    Underline = Kee[int](32)
    StrikeOut = Kee[int](64)
    Antialiasing = Kee[int](128)
    StyleStrategy = Kee[int](256)
    Kerning = Kee[int](512)
    HintingPreference = Kee[int](1024)
    FontWeight = Kee[int](2048)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomFont'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomFont, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_family = Field()
  m_pointSize = Field()
  m_weight = Field()
  m_italic = Field()
  m_bold = Field()
  m_underline = Field()
  m_strikeOut = Field()
  m_antialiasing = Field()
  m_styleStrategy = Field()
  m_kerning = Field()
  m_hintingPreference = Field()
  m_fontWeight = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomFont::m_children'.
    """
    #  reads the data member uint DomFont::m_children
    return self.uglySide.call('ritual_get_7DomFont10m_children')

  @m_family.GET
  def _getM_family(self) -> str:
    """
    Reads Qt's data member 'QString DomFont::m_family'.
    """
    #  reads the data member QString DomFont::m_family
    return self.uglySide.call('ritual_get_7DomFont8m_family')

  @m_pointSize.GET
  def _getM_pointSize(self) -> int:
    """
    Reads Qt's data member 'int DomFont::m_pointSize'.
    """
    #  reads the data member int DomFont::m_pointSize
    return self.uglySide.call('ritual_get_7DomFont11m_pointSize')

  @m_weight.GET
  def _getM_weight(self) -> int:
    """
    Reads Qt's data member 'int DomFont::m_weight'.
    """
    #  reads the data member int DomFont::m_weight
    return self.uglySide.call('ritual_get_7DomFont8m_weight')

  @m_italic.GET
  def _getM_italic(self) -> bool:
    """
    Reads Qt's data member 'bool DomFont::m_italic'.
    """
    #  reads the data member bool DomFont::m_italic
    return self.uglySide.call('ritual_get_7DomFont8m_italic')

  @m_bold.GET
  def _getM_bold(self) -> bool:
    """
    Reads Qt's data member 'bool DomFont::m_bold'.
    """
    #  reads the data member bool DomFont::m_bold
    return self.uglySide.call('ritual_get_7DomFont6m_bold')

  @m_underline.GET
  def _getM_underline(self) -> bool:
    """
    Reads Qt's data member 'bool DomFont::m_underline'.
    """
    #  reads the data member bool DomFont::m_underline
    return self.uglySide.call('ritual_get_7DomFont11m_underline')

  @m_strikeOut.GET
  def _getM_strikeOut(self) -> bool:
    """
    Reads Qt's data member 'bool DomFont::m_strikeOut'.
    """
    #  reads the data member bool DomFont::m_strikeOut
    return self.uglySide.call('ritual_get_7DomFont11m_strikeOut')

  @m_antialiasing.GET
  def _getM_antialiasing(self) -> bool:
    """
    Reads Qt's data member 'bool DomFont::m_antialiasing'.
    """
    #  reads the data member bool DomFont::m_antialiasing
    return self.uglySide.call('ritual_get_7DomFont14m_antialiasing')

  @m_styleStrategy.GET
  def _getM_styleStrategy(self) -> str:
    """
    Reads Qt's data member 'QString DomFont::m_styleStrategy'.
    """
    #  reads the data member QString DomFont::m_styleStrategy
    return self.uglySide.call('ritual_get_7DomFont15m_styleStrategy')

  @m_kerning.GET
  def _getM_kerning(self) -> bool:
    """
    Reads Qt's data member 'bool DomFont::m_kerning'.
    """
    #  reads the data member bool DomFont::m_kerning
    return self.uglySide.call('ritual_get_7DomFont9m_kerning')

  @m_hintingPreference.GET
  def _getM_hintingPreference(self) -> str:
    """
    Reads Qt's data member 'QString DomFont::m_hintingPreference'.
    """
    #  reads the data member QString DomFont::m_hintingPreference
    return self.uglySide.call('ritual_get_7DomFont19m_hintingPreference')

  @m_fontWeight.GET
  def _getM_fontWeight(self) -> str:
    """
    Reads Qt's data member 'QString DomFont::m_fontWeight'.
    """
    #  reads the data member QString DomFont::m_fontWeight
    return self.uglySide.call('ritual_get_7DomFont12m_fontWeight')

  def elementFamily(self) -> str:
    """
    Calls Qt's 'QString DomFont::elementFamily() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementFamily

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomFont::elementFamily() const
    return self.uglySide.call('ritual_ZNK7DomFont13elementFamilyEv')

  def hasElementFamily(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementFamily() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementFamily
    """
    #  bool DomFont::hasElementFamily() const
    return self.uglySide.call('ritual_ZNK7DomFont16hasElementFamilyEv')

  def elementPointSize(self) -> int:
    """
    Calls Qt's 'int DomFont::elementPointSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementPointSize
    """
    #  int DomFont::elementPointSize() const
    return self.uglySide.call('ritual_ZNK7DomFont16elementPointSizeEv')

  def hasElementPointSize(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementPointSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementPointSize
    """
    #  bool DomFont::hasElementPointSize() const
    return self.uglySide.call('ritual_ZNK7DomFont19hasElementPointSizeEv')

  def elementWeight(self) -> int:
    """
    Calls Qt's 'int DomFont::elementWeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementWeight
    """
    #  int DomFont::elementWeight() const
    return self.uglySide.call('ritual_ZNK7DomFont13elementWeightEv')

  def hasElementWeight(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementWeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementWeight
    """
    #  bool DomFont::hasElementWeight() const
    return self.uglySide.call('ritual_ZNK7DomFont16hasElementWeightEv')

  def elementItalic(self) -> bool:
    """
    Calls Qt's 'bool DomFont::elementItalic() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementItalic
    """
    #  bool DomFont::elementItalic() const
    return self.uglySide.call('ritual_ZNK7DomFont13elementItalicEv')

  def hasElementItalic(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementItalic() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementItalic
    """
    #  bool DomFont::hasElementItalic() const
    return self.uglySide.call('ritual_ZNK7DomFont16hasElementItalicEv')

  def elementBold(self) -> bool:
    """
    Calls Qt's 'bool DomFont::elementBold() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementBold
    """
    #  bool DomFont::elementBold() const
    return self.uglySide.call('ritual_ZNK7DomFont11elementBoldEv')

  def hasElementBold(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementBold() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementBold
    """
    #  bool DomFont::hasElementBold() const
    return self.uglySide.call('ritual_ZNK7DomFont14hasElementBoldEv')

  def elementUnderline(self) -> bool:
    """
    Calls Qt's 'bool DomFont::elementUnderline() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementUnderline
    """
    #  bool DomFont::elementUnderline() const
    return self.uglySide.call('ritual_ZNK7DomFont16elementUnderlineEv')

  def hasElementUnderline(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementUnderline() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementUnderline
    """
    #  bool DomFont::hasElementUnderline() const
    return self.uglySide.call('ritual_ZNK7DomFont19hasElementUnderlineEv')

  def elementStrikeOut(self) -> bool:
    """
    Calls Qt's 'bool DomFont::elementStrikeOut() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementStrikeOut
    """
    #  bool DomFont::elementStrikeOut() const
    return self.uglySide.call('ritual_ZNK7DomFont16elementStrikeOutEv')

  def hasElementStrikeOut(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementStrikeOut() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementStrikeOut
    """
    #  bool DomFont::hasElementStrikeOut() const
    return self.uglySide.call('ritual_ZNK7DomFont19hasElementStrikeOutEv')

  def elementAntialiasing(self) -> bool:
    """
    Calls Qt's 'bool DomFont::elementAntialiasing() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementAntialiasing
    """
    #  bool DomFont::elementAntialiasing() const
    return self.uglySide.call('ritual_ZNK7DomFont19elementAntialiasingEv')

  def hasElementAntialiasing(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementAntialiasing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#hasElementAntialiasing
    """
    #  bool DomFont::hasElementAntialiasing() const
    return self.uglySide.call('ritual_ZNK7DomFont22hasElementAntialiasingEv')

  def elementStyleStrategy(self) -> str:
    """
    Calls Qt's 'QString DomFont::elementStyleStrategy() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementStyleStrategy

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomFont::elementStyleStrategy() const
    return self.uglySide.call('ritual_ZNK7DomFont20elementStyleStrategyEv')

  def hasElementStyleStrategy(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementStyleStrategy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#hasElementStyleStrategy
    """
    #  bool DomFont::hasElementStyleStrategy() const
    return self.uglySide.call(
        'ritual_ZNK7DomFont23hasElementStyleStrategyEv',
    )

  def elementKerning(self) -> bool:
    """
    Calls Qt's 'bool DomFont::elementKerning() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementKerning
    """
    #  bool DomFont::elementKerning() const
    return self.uglySide.call('ritual_ZNK7DomFont14elementKerningEv')

  def hasElementKerning(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementKerning() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementKerning
    """
    #  bool DomFont::hasElementKerning() const
    return self.uglySide.call('ritual_ZNK7DomFont17hasElementKerningEv')

  def elementHintingPreference(self) -> str:
    """
    Calls Qt's 'QString DomFont::elementHintingPreference() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#elementHintingPreference

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomFont::elementHintingPreference() const
    return self.uglySide.call(
        'ritual_ZNK7DomFont24elementHintingPreferenceEv',
    )

  def hasElementHintingPreference(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementHintingPreference() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#hasElementHintingPreference
    """
    #  bool DomFont::hasElementHintingPreference() const
    return self.uglySide.call(
        'ritual_ZNK7DomFont27hasElementHintingPreferenceEv',
    )

  def elementFontWeight(self) -> str:
    """
    Calls Qt's 'QString DomFont::elementFontWeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#elementFontWeight

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomFont::elementFontWeight() const
    return self.uglySide.call('ritual_ZNK7DomFont17elementFontWeightEv')

  def hasElementFontWeight(self) -> bool:
    """
    Calls Qt's 'bool DomFont::hasElementFontWeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#hasElementFontWeight
    """
    #  bool DomFont::hasElementFontWeight() const
    return self.uglySide.call('ritual_ZNK7DomFont20hasElementFontWeightEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomFont::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomFont::m_children
    self.uglySide.call('ritual_set_7DomFont10m_children', value)

  @m_family.SET
  def _setM_family(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomFont::m_family'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_family', value, str)
    #  writes the data member QString DomFont::m_family
    self.uglySide.call('ritual_set_7DomFont8m_family', value)

  @m_pointSize.SET
  def _setM_pointSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomFont::m_pointSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pointSize', value, int)
    #  writes the data member int DomFont::m_pointSize
    self.uglySide.call('ritual_set_7DomFont11m_pointSize', value)

  @m_weight.SET
  def _setM_weight(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomFont::m_weight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weight', value, int)
    #  writes the data member int DomFont::m_weight
    self.uglySide.call('ritual_set_7DomFont8m_weight', value)

  @m_italic.SET
  def _setM_italic(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomFont::m_italic'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_italic', value, bool)
    #  writes the data member bool DomFont::m_italic
    self.uglySide.call('ritual_set_7DomFont8m_italic', value)

  @m_bold.SET
  def _setM_bold(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomFont::m_bold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bold', value, bool)
    #  writes the data member bool DomFont::m_bold
    self.uglySide.call('ritual_set_7DomFont6m_bold', value)

  @m_underline.SET
  def _setM_underline(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomFont::m_underline'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_underline', value, bool)
    #  writes the data member bool DomFont::m_underline
    self.uglySide.call('ritual_set_7DomFont11m_underline', value)

  @m_strikeOut.SET
  def _setM_strikeOut(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomFont::m_strikeOut'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_strikeOut', value, bool)
    #  writes the data member bool DomFont::m_strikeOut
    self.uglySide.call('ritual_set_7DomFont11m_strikeOut', value)

  @m_antialiasing.SET
  def _setM_antialiasing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomFont::m_antialiasing'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_antialiasing', value, bool)
    #  writes the data member bool DomFont::m_antialiasing
    self.uglySide.call('ritual_set_7DomFont14m_antialiasing', value)

  @m_styleStrategy.SET
  def _setM_styleStrategy(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomFont::m_styleStrategy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_styleStrategy', value, str)
    #  writes the data member QString DomFont::m_styleStrategy
    self.uglySide.call('ritual_set_7DomFont15m_styleStrategy', value)

  @m_kerning.SET
  def _setM_kerning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomFont::m_kerning'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_kerning', value, bool)
    #  writes the data member bool DomFont::m_kerning
    self.uglySide.call('ritual_set_7DomFont9m_kerning', value)

  @m_hintingPreference.SET
  def _setM_hintingPreference(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomFont::m_hintingPreference'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_hintingPreference', value, str)
    #  writes the data member QString DomFont::m_hintingPreference
    self.uglySide.call('ritual_set_7DomFont19m_hintingPreference', value)

  @m_fontWeight.SET
  def _setM_fontWeight(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomFont::m_fontWeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fontWeight', value, str)
    #  writes the data member QString DomFont::m_fontWeight
    self.uglySide.call('ritual_set_7DomFont12m_fontWeight', value)

  @overload(str)
  def setElementFamily(self, a: str) -> None:
    """
    Calls Qt's 'void DomFont::setElementFamily(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementFamily

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomFont::setElementFamily(const QString &a)
    self.uglySide.call('ritual_ZN7DomFont16setElementFamilyERK7QString', a)

  @overload(int)
  def setElementPointSize(self, a: int) -> None:
    """
    Calls Qt's 'void DomFont::setElementPointSize(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementPointSize

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomFont::setElementPointSize(int a)
    self.uglySide.call('ritual_ZN7DomFont19setElementPointSizeEi', a)

  @overload(int)
  def setElementWeight(self, a: int) -> None:
    """
    Calls Qt's 'void DomFont::setElementWeight(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementWeight

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomFont::setElementWeight(int a)
    self.uglySide.call('ritual_ZN7DomFont16setElementWeightEi', a)

  @overload(bool)
  def setElementItalic(self, a: bool) -> None:
    """
    Calls Qt's 'void DomFont::setElementItalic(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementItalic

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomFont::setElementItalic(bool a)
    self.uglySide.call('ritual_ZN7DomFont16setElementItalicEb', a)

  @overload(bool)
  def setElementBold(self, a: bool) -> None:
    """
    Calls Qt's 'void DomFont::setElementBold(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementBold

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomFont::setElementBold(bool a)
    self.uglySide.call('ritual_ZN7DomFont14setElementBoldEb', a)

  @overload(bool)
  def setElementUnderline(self, a: bool) -> None:
    """
    Calls Qt's 'void DomFont::setElementUnderline(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementUnderline

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomFont::setElementUnderline(bool a)
    self.uglySide.call('ritual_ZN7DomFont19setElementUnderlineEb', a)

  @overload(bool)
  def setElementStrikeOut(self, a: bool) -> None:
    """
    Calls Qt's 'void DomFont::setElementStrikeOut(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementStrikeOut

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomFont::setElementStrikeOut(bool a)
    self.uglySide.call('ritual_ZN7DomFont19setElementStrikeOutEb', a)

  @overload(bool)
  def setElementAntialiasing(self, a: bool) -> None:
    """
    Calls Qt's 'void DomFont::setElementAntialiasing(bool a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#setElementAntialiasing

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomFont::setElementAntialiasing(bool a)
    self.uglySide.call('ritual_ZN7DomFont22setElementAntialiasingEb', a)

  @overload(str)
  def setElementStyleStrategy(self, a: str) -> None:
    """
    Calls Qt's 'void DomFont::setElementStyleStrategy(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#setElementStyleStrategy

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomFont::setElementStyleStrategy(const QString &a)
    self.uglySide.call(
        'ritual_ZN7DomFont23setElementStyleStrategyERK7QString', a,
    )

  @overload(bool)
  def setElementKerning(self, a: bool) -> None:
    """
    Calls Qt's 'void DomFont::setElementKerning(bool a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementKerning

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void DomFont::setElementKerning(bool a)
    self.uglySide.call('ritual_ZN7DomFont17setElementKerningEb', a)

  @overload(str)
  def setElementHintingPreference(self, a: str) -> None:
    """
    Calls Qt's 'void DomFont::setElementHintingPreference(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#setElementHintingPreference

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomFont::setElementHintingPreference(const QString &a)
    self.uglySide.call(
        'ritual_ZN7DomFont27setElementHintingPreferenceERK7QString', a,
    )

  @overload(str)
  def setElementFontWeight(self, a: str) -> None:
    """
    Calls Qt's 'void DomFont::setElementFontWeight(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#setElementFontWeight

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomFont::setElementFontWeight(const QString &a)
    self.uglySide.call(
        'ritual_ZN7DomFont20setElementFontWeightERK7QString', a,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomFont::DomFont()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#DomFont
    """
    #  DomFont::DomFont()
    self._noteCreation(DomFont, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN7DomFontC1Ev',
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

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomFont::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomFont::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN7DomFont4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomFont::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomFont::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK7DomFont5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementFamily(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementFamily()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementFamily
    """
    #  void DomFont::clearElementFamily()
    self.uglySide.call('ritual_ZN7DomFont18clearElementFamilyEv')

  def clearElementPointSize(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementPointSize()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementPointSize
    """
    #  void DomFont::clearElementPointSize()
    self.uglySide.call('ritual_ZN7DomFont21clearElementPointSizeEv')

  def clearElementWeight(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementWeight()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementWeight
    """
    #  void DomFont::clearElementWeight()
    self.uglySide.call('ritual_ZN7DomFont18clearElementWeightEv')

  def clearElementItalic(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementItalic()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementItalic
    """
    #  void DomFont::clearElementItalic()
    self.uglySide.call('ritual_ZN7DomFont18clearElementItalicEv')

  def clearElementBold(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementBold()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementBold
    """
    #  void DomFont::clearElementBold()
    self.uglySide.call('ritual_ZN7DomFont16clearElementBoldEv')

  def clearElementUnderline(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementUnderline()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementUnderline
    """
    #  void DomFont::clearElementUnderline()
    self.uglySide.call('ritual_ZN7DomFont21clearElementUnderlineEv')

  def clearElementStrikeOut(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementStrikeOut()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementStrikeOut
    """
    #  void DomFont::clearElementStrikeOut()
    self.uglySide.call('ritual_ZN7DomFont21clearElementStrikeOutEv')

  def clearElementAntialiasing(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementAntialiasing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#clearElementAntialiasing
    """
    #  void DomFont::clearElementAntialiasing()
    self.uglySide.call('ritual_ZN7DomFont24clearElementAntialiasingEv')

  def clearElementStyleStrategy(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementStyleStrategy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#clearElementStyleStrategy
    """
    #  void DomFont::clearElementStyleStrategy()
    self.uglySide.call('ritual_ZN7DomFont25clearElementStyleStrategyEv')

  def clearElementKerning(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementKerning()'.

    Qt's own words: https://doc.qt.io/qt-6/domfont.html#clearElementKerning
    """
    #  void DomFont::clearElementKerning()
    self.uglySide.call('ritual_ZN7DomFont19clearElementKerningEv')

  def clearElementHintingPreference(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementHintingPreference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#clearElementHintingPreference
    """
    #  void DomFont::clearElementHintingPreference()
    self.uglySide.call('ritual_ZN7DomFont29clearElementHintingPreferenceEv')

  def clearElementFontWeight(self) -> None:
    """
    Calls Qt's 'void DomFont::clearElementFontWeight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domfont.html#clearElementFontWeight
    """
    #  void DomFont::clearElementFontWeight()
    self.uglySide.call('ritual_ZN7DomFont22clearElementFontWeightEv')
