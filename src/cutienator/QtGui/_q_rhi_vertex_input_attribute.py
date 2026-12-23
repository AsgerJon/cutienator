"""
QRhiVertexInputAttribute binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVertexInputAttribute in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QRhiVertexInputAttribute(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiVertexInputAttribute: where one input of
  the vertex shader lies in a buffer of corners: which buffer (the
  binding), which input (the location), of what numbers it is made (the
  format), and how many bytes into a corner it begins (the offset).
  'QRhiVertexInputLayout.setAttributes' takes a list of them.

  A program makes one, as in C++: 'QRhiVertexInputAttribute(binding,
  location, format, offset)'. C++ hands one around as a copy, so every
  C++ object behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'binding', 'setBinding', 'location', 'setLocation', 'format',
  'setFormat', 'offset', 'setOffset', 'matrixSlice', 'setMatrixSlice',
  '__eq__' and '__ne__', and the enum 'Format'. It can be made from
  Python, in 4 ways; see '__init__'.

  What to expect
  --------------

  - '==' does not look at the matrix slice, as in Qt.
  """

  class Format(CuteNum):
    """
    The enum 'QRhiVertexInputAttribute::Format' of Qt, with the 27 names
    Qt gives in it.
    """

    Float4 = Kee[int](0)
    Float3 = Kee[int](1)
    Float2 = Kee[int](2)
    Float = Kee[int](3)
    UNormByte4 = Kee[int](4)
    UNormByte2 = Kee[int](5)
    UNormByte = Kee[int](6)
    UInt4 = Kee[int](7)
    UInt3 = Kee[int](8)
    UInt2 = Kee[int](9)
    UInt = Kee[int](10)
    SInt4 = Kee[int](11)
    SInt3 = Kee[int](12)
    SInt2 = Kee[int](13)
    SInt = Kee[int](14)
    Half4 = Kee[int](15)
    Half3 = Kee[int](16)
    Half2 = Kee[int](17)
    Half = Kee[int](18)
    UShort4 = Kee[int](19)
    UShort3 = Kee[int](20)
    UShort2 = Kee[int](21)
    UShort = Kee[int](22)
    SShort4 = Kee[int](23)
    SShort3 = Kee[int](24)
    SShort2 = Kee[int](25)
    SShort = Kee[int](26)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVertexInputAttribute'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vertex_attribute_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def binding(self) -> int:
    """Calls Qt's 'int QRhiVertexInputAttribute::binding() const'."""
    #  int QRhiVertexInputAttribute::binding() const
    return self.uglySide.call('ritual_cute_rhi_vertex_attribute_binding')

  def location(self) -> int:
    """Calls Qt's 'int QRhiVertexInputAttribute::location() const'."""
    #  int QRhiVertexInputAttribute::location() const
    return self.uglySide.call('ritual_cute_rhi_vertex_attribute_location')

  def format(self) -> Format:
    """Calls Qt's 'Format QRhiVertexInputAttribute::format() const'."""
    #  Format QRhiVertexInputAttribute::format() const
    return QRhiVertexInputAttribute.Format(self.uglySide.call(
        'ritual_cute_rhi_vertex_attribute_format',
    ))

  def offset(self) -> int:
    """Calls Qt's 'quint32 QRhiVertexInputAttribute::offset() const'."""
    #  quint32 QRhiVertexInputAttribute::offset() const
    return self.uglySide.call('ritual_cute_rhi_vertex_attribute_offset')

  def matrixSlice(self) -> int:
    """Calls Qt's 'int QRhiVertexInputAttribute::matrixSlice() const'."""
    #  int QRhiVertexInputAttribute::matrixSlice() const
    return self.uglySide.call(
        'ritual_cute_rhi_vertex_attribute_matrix_slice')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setBinding(self, b: int) -> None:
    """Calls Qt's 'void QRhiVertexInputAttribute::setBinding(int b)'."""
    #  void QRhiVertexInputAttribute::setBinding(int b)
    self.uglySide.call('ritual_cute_rhi_vertex_attribute_set_binding', b)

  @overload(int)
  def setLocation(self, loc: int) -> None:
    """Calls Qt's 'void QRhiVertexInputAttribute::setLocation(int
    loc)'."""
    #  void QRhiVertexInputAttribute::setLocation(int loc)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_attribute_set_location', loc)

  @overload(Format)
  def setFormat(self, f: Format) -> None:
    """Calls Qt's 'void QRhiVertexInputAttribute::setFormat(Format f)'."""
    #  void QRhiVertexInputAttribute::setFormat(Format f)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_attribute_set_format',
        self._namedNumber('f', f))

  @overload(int)
  def setOffset(self, ofs: int) -> None:
    """Calls Qt's 'void QRhiVertexInputAttribute::setOffset(quint32
    ofs)'."""
    #  void QRhiVertexInputAttribute::setOffset(quint32 ofs)
    self.uglySide.call('ritual_cute_rhi_vertex_attribute_set_offset', ofs)

  @overload(int)
  def setMatrixSlice(self, slice: int) -> None:
    """Calls Qt's 'void QRhiVertexInputAttribute::setMatrixSlice(int
    slice)'."""
    #  void QRhiVertexInputAttribute::setMatrixSlice(int slice)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_attribute_set_matrix_slice', slice)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVertexInputAttribute:
    """
    Gives a new QRhiVertexInputAttribute made by C++'s copy constructor: a
    C++ object of its own, which Python owns, holding what this one holds.
    """
    return QRhiVertexInputAttribute(self)

  def __deepcopy__(self, memo: dict) -> QRhiVertexInputAttribute:
    """As '__copy__': C++ copies a QRhiVertexInputAttribute whole."""
    return QRhiVertexInputAttribute(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiVertexInputAttribute) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiVertexInputAttribute &a, const
    QRhiVertexInputAttribute &b)': whether the binding, the location, the
    format and the offset are the same.
    """
    #  bool operator==(const QRhiVertexInputAttribute &a, const
    #      QRhiVertexInputAttribute &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_attribute_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QRhiVertexInputAttribute) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiVertexInputAttribute &a, const
    QRhiVertexInputAttribute &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiVertexInputAttribute &a, const
    #      QRhiVertexInputAttribute &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_attribute_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputAttribute::QRhiVertexInputAttribute()', which is
    called at the first use: binding 0, location 0, 'Format.Float4',
    offset 0.
    """
    #  QRhiVertexInputAttribute::QRhiVertexInputAttribute()
    self._noteCreation(QRhiVertexInputAttribute, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_attribute_new',
    ))

  @overload(int, int, Format, int)
  @overload(int, int, Format, int, int)
  def __init__(
      self,
      binding: int,
      location: int,
      format: Format,
      offset: int,
      matrixSlice: int = -1,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRhiVertexInputAttribute::QRhiVertexInputAttribute(int binding, int
    location, Format format, quint32 offset, int matrixSlice)', which is
    called at the first use.

    Parameters
    ----------

    binding : int
      Which buffer, counted as 'QRhiVertexInputLayout.setBindings' lists
      them, passed on as it is.

    location : int
      Which input of the vertex shader, passed on as it is.

    format : Format
      Passed on as its number.

    offset : int
      The bytes into a corner at which the input begins, passed on as it
      is.

    matrixSlice : int
      May be left out, as in Qt: it is then -1, for an input that is no
      column of a matrix.
    """
    #  QRhiVertexInputAttribute::QRhiVertexInputAttribute(int binding, int
    #      location, Format format, quint32 offset, int matrixSlice)
    number = self._namedNumber('format', format)
    self._noteCreation(QRhiVertexInputAttribute, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_attribute_new_of', binding,
        location, number, offset, matrixSlice,
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVertexInputAttribute) -> None:
    """
    Calls C++'s copy constructor of QRhiVertexInputAttribute at once, as
    C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiVertexInputAttribute
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiVertexInputAttribute::QRhiVertexInputAttribute(const
    #      QRhiVertexInputAttribute &other)
    self._noteCreation(QRhiVertexInputAttribute, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_attribute_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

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
