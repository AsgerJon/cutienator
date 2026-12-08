"""
QFontSubset binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontsubset_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QFontSubset to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QFontEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFontEngine = WAIT['QFontEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontSubset(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontSubset: a plain Python object standing in front
  of one C++ QFontSubset.

  C++ hands a QFontSubset around as a copy, so every C++ QFontSubset behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFontSubset that has a ritual and that Python can
  call so far, 3 names in all: 'getReverseMap', 'addGlyph', 'nGlyphs'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QFontSubset that Python can read are attributes, 8 in all: 'object_id',
  'noEmbed', 'fontEngine', 'glyph_indices', 'downloaded_glyphs',
  'standard_font', 'emSquare', 'widths'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontSubset::~QFontSubset()': the destructor: Python removes its
    C++ QFontSubset by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'QPdf.

  What to expect
  --------------

  - The C++ QFontSubset is created at the first use, not by
    'QFontSubset(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontSubset back gives a copy the ritual made for
    Python, in a new cute QFontSubset.
  - Each name of Qt's QFontSubset that has no cute function yet,
    'createToUnicodeMap', 'glyphName', 'toTruetype', 'widthArray', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontSubset'

  #  Qt's '~QFontSubset()'. Naming it makes this a value class: Python owns
  #  every C++ QFontSubset behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QFontSubsetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontSubset, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  object_id = Field()
  noEmbed = Field()
  fontEngine = Field()
  glyph_indices = Field()
  downloaded_glyphs = Field()
  standard_font = Field()
  emSquare = Field()
  widths = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @object_id.GET
  def _getObject_id(self) -> int:
    """
    Reads Qt's data member 'uint QFontSubset::object_id'.
    """
    #  reads the data member const uint QFontSubset::object_id
    return self.uglySide.call('ritual_get_11QFontSubset9object_id')

  @noEmbed.GET
  def _getNoEmbed(self) -> bool:
    """
    Reads Qt's data member 'bool QFontSubset::noEmbed'.
    """
    #  reads the data member bool QFontSubset::noEmbed
    return self.uglySide.call('ritual_get_11QFontSubset7noEmbed')

  @fontEngine.GET
  def _getFontEngine(self) -> Optional[QFontEngine]:
    """
    Reads Qt's data member 'QFontEngine * QFontSubset::fontEngine'.
    """
    #  reads the data member QFontEngine * QFontSubset::fontEngine
    address = self.uglySide.call('ritual_get_11QFontSubset10fontEngine')
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @glyph_indices.GET
  def _getGlyph_indices(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QFontSubset::glyph_indices' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFontSubset. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint> QFontSubset::glyph_indices
    address = self.uglySide.call('ritual_get_11QFontSubset13glyph_indices')
    return QList['quint32']._cuteInside(address, self)

  @downloaded_glyphs.GET
  def _getDownloaded_glyphs(self) -> int:
    """
    Reads Qt's data member 'int QFontSubset::downloaded_glyphs'.
    """
    #  reads the data member int QFontSubset::downloaded_glyphs
    return self.uglySide.call('ritual_get_11QFontSubset17downloaded_glyphs')

  @standard_font.GET
  def _getStandard_font(self) -> bool:
    """
    Reads Qt's data member 'bool QFontSubset::standard_font'.
    """
    #  reads the data member bool QFontSubset::standard_font
    return self.uglySide.call('ritual_get_11QFontSubset13standard_font')

  @emSquare.GET
  def _getEmSquare(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFontSubset::emSquare' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontSubset. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFontSubset::emSquare
    address = self.uglySide.call('ritual_get_11QFontSubset8emSquare')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @widths.GET
  def _getWidths(self) -> QList[QFixed]:
    """
    Reads Qt's data member 'QList<QFixed> QFontSubset::widths' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QFontSubset. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QFixed> QFontSubset::widths
    address = self.uglySide.call('ritual_get_11QFontSubset6widths')
    from . import QFixed
    return QList[QFixed]._cuteInside(address, self)

  def getReverseMap(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QFontSubset::getReverseMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontsubset.html#getReverseMap

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QFontSubset::getReverseMap() const
    address = self.uglySide.call('ritual_ZNK11QFontSubset13getReverseMapEv')
    return QList[int]._cuteOwning(address)

  def nGlyphs(self) -> int:
    """
    Calls Qt's 'qsizetype QFontSubset::nGlyphs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontsubset.html#nGlyphs
    """
    #  qsizetype QFontSubset::nGlyphs() const
    return self.uglySide.call('ritual_ZNK11QFontSubset7nGlyphsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @noEmbed.SET
  def _setNoEmbed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontSubset::noEmbed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('noEmbed', value, bool)
    #  writes the data member bool QFontSubset::noEmbed
    self.uglySide.call('ritual_set_11QFontSubset7noEmbed', value)

  @fontEngine.SET
  def _setFontEngine(self, value: QFontEngine) -> None:
    """
    Writes Qt's data member 'QFontEngine * QFontSubset::fontEngine'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QFontEngine
    if not isinstance(value, (QFontEngine, NoneType)):
      raise TypeException('fontEngine', value, QFontEngine, NoneType)
    #  writes the data member QFontEngine * QFontSubset::fontEngine
    self.uglySide.call(
        'ritual_set_11QFontSubset10fontEngine', self._addressOf(value),
    )

  @glyph_indices.SET
  def _setGlyph_indices(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QFontSubset::glyph_indices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('glyph_indices', value, QList['quint32'])
    #  writes the data member QList<uint> QFontSubset::glyph_indices
    self.uglySide.call(
        'ritual_set_11QFontSubset13glyph_indices', self._valueOf(value),
    )

  @downloaded_glyphs.SET
  def _setDownloaded_glyphs(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFontSubset::downloaded_glyphs'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('downloaded_glyphs', value, int)
    #  writes the data member int QFontSubset::downloaded_glyphs
    self.uglySide.call('ritual_set_11QFontSubset17downloaded_glyphs', value)

  @standard_font.SET
  def _setStandard_font(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontSubset::standard_font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('standard_font', value, bool)
    #  writes the data member bool QFontSubset::standard_font
    self.uglySide.call('ritual_set_11QFontSubset13standard_font', value)

  @emSquare.SET
  def _setEmSquare(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFontSubset::emSquare'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('emSquare', value, QFixed)
    #  writes the data member QFixed QFontSubset::emSquare
    self.uglySide.call(
        'ritual_set_11QFontSubset8emSquare', self._valueOf(value),
    )

  @widths.SET
  def _setWidths(self, value: QList[QFixed]) -> None:
    """
    Writes Qt's data member 'QList<QFixed> QFontSubset::widths'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if isinstance(value, (list, tuple)):
      value = QList[QFixed](value)
    if not isinstance(value, QList[QFixed]):
      raise TypeException('widths', value, QList[QFixed])
    #  writes the data member QList<QFixed> QFontSubset::widths
    self.uglySide.call(
        'ritual_set_11QFontSubset6widths', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFontSubset:
    """
    Gives a new QFontSubset made by Qt's copy constructor: a C++ QFontSubset
    of its own, which Python owns, holding what this one holds.
    """
    return QFontSubset(self)

  def __deepcopy__(self, memo: dict) -> QFontSubset:
    """As '__copy__': C++ copies a QFontSubset whole."""
    return QFontSubset(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QFontEngine)
  @overload(NoneType)
  @overload(QFontEngine, int)
  @overload(NoneType, int)
  def __init__(self, fe: Optional[QFontEngine], obj_id: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QFontSubset::QFontSubset(QFontEngine *fe,
    uint obj_id)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontsubset.html#QFontSubset

    Parameters
    ----------

    fe : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    obj_id : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QFontSubset::QFontSubset(QFontEngine *fe, uint obj_id)
    self._noteCreation(QFontSubset, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontSubsetC1EP11QFontEnginej',
        self._addressOf(fe), obj_id,
    ))

  @overload(THIS)
  def __init__(self, other: QFontSubset) -> None:
    """
    Notes what was given, for Qt's 'QFontSubset::QFontSubset(const
    QFontSubset &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontsubset.html#QFontSubset

    Parameters
    ----------

    other : QFontSubset
      Passed on as a value: Qt reads the C++ QFontSubset, which stays
      Python's own.
    """
    #  QFontSubset::QFontSubset(const QFontSubset &other)
    self._noteCreation(QFontSubset, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontSubsetC1ERKS_', self._valueOf(other),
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

  @overload(int)
  def addGlyph(self, index: int) -> int:
    """
    Calls Qt's 'qsizetype QFontSubset::addGlyph(uint index)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontsubset.html#addGlyph

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  qsizetype QFontSubset::addGlyph(uint index)
    return self.uglySide.call('ritual_ZN11QFontSubset8addGlyphEj', index)

  @staticmethod
  def createToUnicodeMap(*__, **_) -> Never:
    """
    Qt's 'QByteArray QFontSubset::createToUnicodeMap() const': leans on
    'QPdf::ByteStream::operator<<(char const*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFontSubset.createToUnicodeMap' has no cute function yet. Qt's "
        "'QByteArray QFontSubset::createToUnicodeMap() const': leans on "
        "'QPdf::ByteStream::operator<<(char const*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def glyphName(*__, **_) -> Never:
    """
    Qt's 'QByteArray QFontSubset::glyphName(unsigned short unicode, bool
    symbol)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'AGLEntry'.
    """
    raise NotImplementedError(
        "'QFontSubset.glyphName' has no cute function yet. Qt's 'QByteArray "
        "QFontSubset::glyphName(unsigned short unicode, bool symbol)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'AGLEntry'.")

  @staticmethod
  def toTruetype(*__, **_) -> Never:
    """
    Qt's 'QByteArray QFontSubset::toTruetype() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: no member named 'ascender' in 'qttf_head_table'.
    """
    raise NotImplementedError(
        "'QFontSubset.toTruetype' has no cute function yet. Qt's "
        "'QByteArray QFontSubset::toTruetype() const': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: no member named 'ascender' in 'qttf_head_table'.")

  @staticmethod
  def widthArray(*__, **_) -> Never:
    """
    Qt's 'QByteArray QFontSubset::widthArray() const': leans on
    'QPdf::ByteStream::operator<<(char const*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QFontSubset.widthArray' has no cute function yet. Qt's "
        "'QByteArray QFontSubset::widthArray() const': leans on "
        "'QPdf::ByteStream::operator<<(char const*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")


#  Qt's 'QHash<QFontEngine::FaceId, QFontSubset *>', which
#  'QHash[QFontEngine.FaceId, QFontSubset]' gives. It is completed here, in
#  the file of the class whose rituals it has.
from . import QFontEngine
QHash.createSpecialization(
    QFontEngine.FaceId, QFontSubset, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    put='ritual_map_put_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    size='ritual_map_size_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    key='ritual_map_key_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    value='ritual_map_value_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    has='ritual_map_has_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    get='ritual_map_get_QHash_QFontEngine__FaceId_QFontSubset_ptr',
    drop='ritual_map_drop_QHash_QFontEngine__FaceId_QFontSubset_ptr',
)
