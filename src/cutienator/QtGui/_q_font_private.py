"""
QFontPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QFontPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from . import QFont

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QChar
  from . import QFontEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontPrivate: a plain Python object standing in front
  of one C++ QFontPrivate.

  C++ hands a QFontPrivate around as a copy, so every C++ QFontPrivate behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFontPrivate that has a ritual and that Python can
  call so far, 13 names in all: 'engineForScript', 'engineForCharacter',
  'alterCharForCapitalization', 'smallCapsFont', 'smallCapsFontPrivate',
  'get', 'resolve', 'detachButKeepEngineData', 'setFeature', 'unsetFeature',
  'setVariableAxis', 'unsetVariableAxis', 'hasVariableAxis'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QFontPrivate that Python can read are attributes, 13 in all: 'ref',
  'request', 'engineData', 'dpi', 'underline', 'overline', 'strikeOut',
  'kerning', 'capital', 'letterSpacingIsAbsolute', 'letterSpacing',
  'wordSpacing', 'scFont'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontPrivate::~QFontPrivate()': the destructor: Python removes its
    C++ QFontPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 17 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QFontPrivate is created at the first use, not by
    'QFontPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontPrivate back gives a copy the ritual made for
    Python, in a new cute QFontPrivate.
  """

  #  The enums Qt writes inside QFontPrivate, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class EngineQueryOption(CuteFlags, scoped=True):
    """
    The flags enum 'QFontPrivate::EngineQueryOption' of Qt, with the 2 names
    Qt gives in it. Qt names the type of its combinations
    'QFontPrivate::EngineQueryOptions'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Default = 0x0
    IgnoreSmallCapsEngine = 0x1

  EngineQueryOptions = EngineQueryOption

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QFont)
  def get(font: QFont) -> Optional[QFontPrivate]:
    """
    Calls Qt's 'QFontPrivate *QFontPrivate::get(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#get

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    Returns
    -------

    Optional[QFontPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontPrivate *QFontPrivate::get(const QFont &font)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontPrivate3getERK5QFont',
        CuteMixin._valueOf(font),
    )
    return QFontPrivate._cuteAt(address)

  @staticmethod
  @overload(QFont)
  @overload(NoneType)
  def detachButKeepEngineData(font: Optional[QFont]) -> None:
    """
    Calls Qt's 'void QFontPrivate::detachButKeepEngineData(QFont *font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontprivate.html#detachButKeepEngineData

    Parameters
    ----------

    font : Optional[QFont]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFontPrivate::detachButKeepEngineData(QFont *font)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontPrivate23detachButKeepEngineDataEP5QFont',
        CuteMixin._addressOf(font),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontPrivate'

  #  Qt's '~QFontPrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QFontPrivate behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QFontPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ref = Field()
  request = Field()
  engineData = Field()
  dpi = Field()
  underline = Field()
  overline = Field()
  strikeOut = Field()
  kerning = Field()
  capital = Field()
  letterSpacingIsAbsolute = Field()
  letterSpacing = Field()
  wordSpacing = Field()
  scFont = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QFontPrivate::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QFontPrivate::ref
    address = self.uglySide.call('ritual_get_12QFontPrivate3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @request.GET
  def _getRequest(self) -> QFontDef:
    """
    Reads Qt's data member 'QFontDef QFontPrivate::request' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFontDef QFontPrivate::request
    address = self.uglySide.call('ritual_get_12QFontPrivate7request')
    from . import QFontDef
    return QFontDef._cuteInside(address, self)

  @engineData.GET
  def _getEngineData(self) -> Optional[QFontEngineData]:
    """
    Reads Qt's data member 'QFontEngineData * QFontPrivate::engineData'.
    """
    #  reads the data member QFontEngineData * QFontPrivate::engineData
    address = self.uglySide.call('ritual_get_12QFontPrivate10engineData')
    from . import QFontEngineData
    return QFontEngineData._cuteAt(address)

  @dpi.GET
  def _getDpi(self) -> int:
    """
    Reads Qt's data member 'int QFontPrivate::dpi'.
    """
    #  reads the data member int QFontPrivate::dpi
    return self.uglySide.call('ritual_get_12QFontPrivate3dpi')

  @underline.GET
  def _getUnderline(self) -> int:
    """
    Reads Qt's data member 'uint QFontPrivate::underline'.
    """
    #  reads the data member uint QFontPrivate::underline
    return self.uglySide.call('ritual_get_12QFontPrivate9underline')

  @overline.GET
  def _getOverline(self) -> int:
    """
    Reads Qt's data member 'uint QFontPrivate::overline'.
    """
    #  reads the data member uint QFontPrivate::overline
    return self.uglySide.call('ritual_get_12QFontPrivate8overline')

  @strikeOut.GET
  def _getStrikeOut(self) -> int:
    """
    Reads Qt's data member 'uint QFontPrivate::strikeOut'.
    """
    #  reads the data member uint QFontPrivate::strikeOut
    return self.uglySide.call('ritual_get_12QFontPrivate9strikeOut')

  @kerning.GET
  def _getKerning(self) -> int:
    """
    Reads Qt's data member 'uint QFontPrivate::kerning'.
    """
    #  reads the data member uint QFontPrivate::kerning
    return self.uglySide.call('ritual_get_12QFontPrivate7kerning')

  @capital.GET
  def _getCapital(self) -> int:
    """
    Reads Qt's data member 'uint QFontPrivate::capital'.
    """
    #  reads the data member uint QFontPrivate::capital
    return self.uglySide.call('ritual_get_12QFontPrivate7capital')

  @letterSpacingIsAbsolute.GET
  def _getLetterSpacingIsAbsolute(self) -> bool:
    """
    Reads Qt's data member 'bool QFontPrivate::letterSpacingIsAbsolute'.
    """
    #  reads the data member bool QFontPrivate::letterSpacingIsAbsolute
    return self.uglySide.call(
        'ritual_get_12QFontPrivate23letterSpacingIsAbsolute',
    )

  @letterSpacing.GET
  def _getLetterSpacing(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFontPrivate::letterSpacing' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFontPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFontPrivate::letterSpacing
    address = self.uglySide.call('ritual_get_12QFontPrivate13letterSpacing')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @wordSpacing.GET
  def _getWordSpacing(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFontPrivate::wordSpacing' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QFontPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFontPrivate::wordSpacing
    address = self.uglySide.call('ritual_get_12QFontPrivate11wordSpacing')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @scFont.GET
  def _getScFont(self) -> Optional[QFontPrivate]:
    """
    Reads Qt's data member 'QFontPrivate * QFontPrivate::scFont'.
    """
    #  reads the data member QFontPrivate * QFontPrivate::scFont
    address = self.uglySide.call('ritual_get_12QFontPrivate6scFont')
    return QFontPrivate._cuteAt(address)

  @overload(int)
  def engineForScript(self, script: int) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFontPrivate::engineForScript(int script)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#engineForScript

    Parameters
    ----------

    script : int
      Passed on as it is.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFontPrivate::engineForScript(int script) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontPrivate15engineForScriptEi', script,
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @overload(int)
  @overload(int, EngineQueryOptions)
  def engineForCharacter(
      self,
      c: int,
      opt: EngineQueryOptions = EngineQueryOptions(),
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFontPrivate::engineForCharacter(char32_t c,
    EngineQueryOptions opt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontprivate.html#engineForCharacter

    Parameters
    ----------

    c : int
      Passed on as it is.

    opt : EngineQueryOptions
      Passed on as its number. May be left out, as in Qt: it is then
      EngineQueryOptions().

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFontPrivate::engineForCharacter(char32_t c,
    #      EngineQueryOptions opt) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontPrivate18engineForCharacterEDi6QFlagsINS_17Engine'
        'QueryOptionEE',
        c, opt.value,
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  def smallCapsFont(self) -> QFont:
    """
    Calls Qt's 'QFont QFontPrivate::smallCapsFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#smallCapsFont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QFontPrivate::smallCapsFont() const
    address = self.uglySide.call('ritual_ZNK12QFontPrivate13smallCapsFontEv')
    return QFont._cuteOwning(address)

  def smallCapsFontPrivate(self) -> Optional[QFontPrivate]:
    """
    Calls Qt's 'QFontPrivate *QFontPrivate::smallCapsFontPrivate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontprivate.html#smallCapsFontPrivate

    Returns
    -------

    Optional[QFontPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontPrivate *QFontPrivate::smallCapsFontPrivate() const
    address = self.uglySide.call(
        'ritual_ZNK12QFontPrivate20smallCapsFontPrivateEv',
    )
    return QFontPrivate._cuteAt(address)

  @overload(QFont.Tag, float)
  def hasVariableAxis(self, tag: QFont.Tag, value: float) -> bool:
    """
    Calls Qt's 'bool QFontPrivate::hasVariableAxis(QFont::Tag tag, float
    value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#hasVariableAxis

    Parameters
    ----------

    tag : QFont.Tag
      Passed on as a value: Qt reads the C++ QFont::Tag, which stays Python's
      own.

    value : float
      Passed on as it is.
    """
    #  bool QFontPrivate::hasVariableAxis(QFont::Tag tag, float value) const
    return self.uglySide.call(
        'ritual_ZNK12QFontPrivate15hasVariableAxisEN5QFont3TagEf',
        self._valueOf(tag), value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QFontPrivate::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QFontPrivate::ref
    self.uglySide.call('ritual_set_12QFontPrivate3ref', self._valueOf(value))

  @request.SET
  def _setRequest(self, value: QFontDef) -> None:
    """
    Writes Qt's data member 'QFontDef QFontPrivate::request'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFontDef
    if not isinstance(value, QFontDef):
      raise TypeException('request', value, QFontDef)
    #  writes the data member QFontDef QFontPrivate::request
    self.uglySide.call(
        'ritual_set_12QFontPrivate7request', self._valueOf(value),
    )

  @engineData.SET
  def _setEngineData(self, value: QFontEngineData) -> None:
    """
    Writes Qt's data member 'QFontEngineData * QFontPrivate::engineData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFontEngineData
    if not isinstance(value, (QFontEngineData, NoneType)):
      raise TypeException('engineData', value, QFontEngineData, NoneType)
    #  writes the data member QFontEngineData * QFontPrivate::engineData
    self.uglySide.call(
        'ritual_set_12QFontPrivate10engineData', self._addressOf(value),
    )

  @dpi.SET
  def _setDpi(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFontPrivate::dpi'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dpi', value, int)
    #  writes the data member int QFontPrivate::dpi
    self.uglySide.call('ritual_set_12QFontPrivate3dpi', value)

  @underline.SET
  def _setUnderline(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontPrivate::underline'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('underline', value, int)
    #  writes the data member uint QFontPrivate::underline
    self.uglySide.call('ritual_set_12QFontPrivate9underline', value)

  @overline.SET
  def _setOverline(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontPrivate::overline'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('overline', value, int)
    #  writes the data member uint QFontPrivate::overline
    self.uglySide.call('ritual_set_12QFontPrivate8overline', value)

  @strikeOut.SET
  def _setStrikeOut(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontPrivate::strikeOut'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strikeOut', value, int)
    #  writes the data member uint QFontPrivate::strikeOut
    self.uglySide.call('ritual_set_12QFontPrivate9strikeOut', value)

  @kerning.SET
  def _setKerning(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontPrivate::kerning'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('kerning', value, int)
    #  writes the data member uint QFontPrivate::kerning
    self.uglySide.call('ritual_set_12QFontPrivate7kerning', value)

  @capital.SET
  def _setCapital(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontPrivate::capital'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('capital', value, int)
    #  writes the data member uint QFontPrivate::capital
    self.uglySide.call('ritual_set_12QFontPrivate7capital', value)

  @letterSpacingIsAbsolute.SET
  def _setLetterSpacingIsAbsolute(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontPrivate::letterSpacingIsAbsolute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('letterSpacingIsAbsolute', value, bool)
    #  writes the data member bool QFontPrivate::letterSpacingIsAbsolute
    self.uglySide.call(
        'ritual_set_12QFontPrivate23letterSpacingIsAbsolute', value,
    )

  @letterSpacing.SET
  def _setLetterSpacing(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFontPrivate::letterSpacing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('letterSpacing', value, QFixed)
    #  writes the data member QFixed QFontPrivate::letterSpacing
    self.uglySide.call(
        'ritual_set_12QFontPrivate13letterSpacing', self._valueOf(value),
    )

  @wordSpacing.SET
  def _setWordSpacing(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFontPrivate::wordSpacing'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('wordSpacing', value, QFixed)
    #  writes the data member QFixed QFontPrivate::wordSpacing
    self.uglySide.call(
        'ritual_set_12QFontPrivate11wordSpacing', self._valueOf(value),
    )

  @scFont.SET
  def _setScFont(self, value: QFontPrivate) -> None:
    """
    Writes Qt's data member 'QFontPrivate * QFontPrivate::scFont'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QFontPrivate, NoneType)):
      raise TypeException('scFont', value, QFontPrivate, NoneType)
    #  writes the data member QFontPrivate * QFontPrivate::scFont
    self.uglySide.call(
        'ritual_set_12QFontPrivate6scFont', self._addressOf(value),
    )

  @overload(QFont.Tag, int)
  def setFeature(self, tag: QFont.Tag, value: int) -> None:
    """
    Calls Qt's 'void QFontPrivate::setFeature(QFont::Tag tag, quint32
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#setFeature

    Parameters
    ----------

    tag : QFont.Tag
      Passed on as a value: Qt reads the C++ QFont::Tag, which stays Python's
      own.

    value : int
      Passed on as it is.
    """
    #  void QFontPrivate::setFeature(QFont::Tag tag, quint32 value)
    self.uglySide.call(
        'ritual_ZN12QFontPrivate10setFeatureEN5QFont3TagEj',
        self._valueOf(tag), value,
    )

  @overload(QFont.Tag, float)
  def setVariableAxis(self, tag: QFont.Tag, value: float) -> None:
    """
    Calls Qt's 'void QFontPrivate::setVariableAxis(QFont::Tag tag, float
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#setVariableAxis

    Parameters
    ----------

    tag : QFont.Tag
      Passed on as a value: Qt reads the C++ QFont::Tag, which stays Python's
      own.

    value : float
      Passed on as it is.
    """
    #  void QFontPrivate::setVariableAxis(QFont::Tag tag, float value)
    self.uglySide.call(
        'ritual_ZN12QFontPrivate15setVariableAxisEN5QFont3TagEf',
        self._valueOf(tag), value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFontPrivate:
    """
    Gives a new QFontPrivate made by Qt's copy constructor: a C++
    QFontPrivate of its own, which Python owns, holding what this one holds.
    """
    return QFontPrivate(self)

  def __deepcopy__(self, memo: dict) -> QFontPrivate:
    """As '__copy__': C++ copies a QFontPrivate whole."""
    return QFontPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QFontPrivate::QFontPrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#QFontPrivate
    """
    #  QFontPrivate::QFontPrivate()
    self._noteCreation(QFontPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFontPrivate) -> None:
    """
    Notes what was given, for Qt's 'QFontPrivate::QFontPrivate(const
    QFontPrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#QFontPrivate

    Parameters
    ----------

    other : QFontPrivate
      Passed on as a value: Qt reads the C++ QFontPrivate, which stays
      Python's own.
    """
    #  QFontPrivate::QFontPrivate(const QFontPrivate &other)
    self._noteCreation(QFontPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontPrivateC1ERKS_', self._valueOf(other),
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

  @overload(QChar)
  def alterCharForCapitalization(self, c: QChar) -> None:
    """
    Calls Qt's 'void QFontPrivate::alterCharForCapitalization(QChar &c)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontprivate.html#alterCharForCapitalization

    Parameters
    ----------

    c : QChar
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFontPrivate::alterCharForCapitalization(QChar &c) const
    self.uglySide.call(
        'ritual_ZNK12QFontPrivate26alterCharForCapitalizationER5QChar',
        self._addressOf(c),
    )

  @overload(int, THIS)
  @overload(int, NoneType)
  def resolve(self, mask: int, other: Optional[QFontPrivate]) -> None:
    """
    Calls Qt's 'void QFontPrivate::resolve(uint mask, const QFontPrivate
    *other)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#resolve

    Parameters
    ----------

    mask : int
      Passed on as it is.

    other : Optional[QFontPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFontPrivate::resolve(uint mask, const QFontPrivate *other)
    self.uglySide.call(
        'ritual_ZN12QFontPrivate7resolveEjPKS_',
        mask, self._addressOf(other),
    )

  @overload(QFont.Tag)
  def unsetFeature(self, tag: QFont.Tag) -> None:
    """
    Calls Qt's 'void QFontPrivate::unsetFeature(QFont::Tag tag)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontprivate.html#unsetFeature

    Parameters
    ----------

    tag : QFont.Tag
      Passed on as a value: Qt reads the C++ QFont::Tag, which stays Python's
      own.
    """
    #  void QFontPrivate::unsetFeature(QFont::Tag tag)
    self.uglySide.call(
        'ritual_ZN12QFontPrivate12unsetFeatureEN5QFont3TagE',
        self._valueOf(tag),
    )

  @overload(QFont.Tag)
  def unsetVariableAxis(self, tag: QFont.Tag) -> None:
    """
    Calls Qt's 'void QFontPrivate::unsetVariableAxis(QFont::Tag tag)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontprivate.html#unsetVariableAxis

    Parameters
    ----------

    tag : QFont.Tag
      Passed on as a value: Qt reads the C++ QFont::Tag, which stays Python's
      own.
    """
    #  void QFontPrivate::unsetVariableAxis(QFont::Tag tag)
    self.uglySide.call(
        'ritual_ZN12QFontPrivate17unsetVariableAxisEN5QFont3TagE',
        self._valueOf(tag),
    )
