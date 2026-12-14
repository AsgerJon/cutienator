"""
QRhiTextureUploadEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiTextureUploadEntry in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiTextureSubresourceUploadDescription


class QRhiTextureUploadEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureUploadEntry: one layer and one level
  of a texture, with the pixels that go there. The layer is the face of
  a cube map, the slice of a 3D texture or the element of a texture
  array; the level is the mip level, 0 the largest. A
  QRhiTextureUploadDescription takes a list of them.

  A program makes one, as in C++: 'QRhiTextureUploadEntry(layer, level,
  desc)'. C++ hands one around as a copy, so every C++ object behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'layer', 'setLayer', 'level', 'setLevel', 'description' and
  'setDescription'. It can be made from Python, in 3 ways; see
  '__init__'. Every function Qt's class has is here.

  What to expect
  --------------

  - 'description' gives a copy: changing it changes nothing in the
    entry until 'setDescription' hands it back.
  - Qt has no '==' for the class: two cute objects are equal when they
    are the same object.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureUploadEntry'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_upload_entry_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def layer(self) -> int:
    """Calls Qt's 'int QRhiTextureUploadEntry::layer() const': the layer the
    pixels go to; 0 at first."""
    #  int QRhiTextureUploadEntry::layer() const
    return self.uglySide.call('ritual_cute_rhi_upload_entry_layer')

  def level(self) -> int:
    """Calls Qt's 'int QRhiTextureUploadEntry::level() const': the mip level
    the pixels go to; 0, the largest, at first."""
    #  int QRhiTextureUploadEntry::level() const
    return self.uglySide.call('ritual_cute_rhi_upload_entry_level')

  def description(self) -> QRhiTextureSubresourceUploadDescription:
    """
    Calls Qt's 'QRhiTextureSubresourceUploadDescription
    QRhiTextureUploadEntry::description() const': the pixels and where they
    go.

    Returns
    -------

    QRhiTextureSubresourceUploadDescription
      A new cute QRhiTextureSubresourceUploadDescription around the copy Qt
      gave back. Python owns it; changing it changes nothing here.
    """
    #  QRhiTextureSubresourceUploadDescription
    #      QRhiTextureUploadEntry::description() const
    address = self.uglySide.call('ritual_cute_rhi_upload_entry_description')
    return QRhiTextureSubresourceUploadDescription._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setLayer(self, layer: int) -> None:
    """Calls Qt's 'void QRhiTextureUploadEntry::setLayer(int layer)'."""
    #  void QRhiTextureUploadEntry::setLayer(int layer)
    self.uglySide.call('ritual_cute_rhi_upload_entry_set_layer', layer)

  @overload(int)
  def setLevel(self, level: int) -> None:
    """Calls Qt's 'void QRhiTextureUploadEntry::setLevel(int level)'."""
    #  void QRhiTextureUploadEntry::setLevel(int level)
    self.uglySide.call('ritual_cute_rhi_upload_entry_set_level', level)

  @overload(QRhiTextureSubresourceUploadDescription)
  def setDescription(
      self,
      desc: QRhiTextureSubresourceUploadDescription,
  ) -> None:
    """
    Calls Qt's 'void QRhiTextureUploadEntry::setDescription(const
    QRhiTextureSubresourceUploadDescription &desc)'.

    Parameters
    ----------

    desc : QRhiTextureSubresourceUploadDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureSubresourceUploadDescription, which stays Python's own.
    """
    #  void QRhiTextureUploadEntry::setDescription(const
    #      QRhiTextureSubresourceUploadDescription &desc)
    self.uglySide.call(
        'ritual_cute_rhi_upload_entry_set_description', self._valueOf(desc))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureUploadEntry:
    """
    Gives a new QRhiTextureUploadEntry made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiTextureUploadEntry(self)

  def __deepcopy__(self, memo: dict) -> QRhiTextureUploadEntry:
    """As '__copy__': C++ copies a QRhiTextureUploadEntry whole."""
    return QRhiTextureUploadEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureUploadEntry::QRhiTextureUploadEntry()', which is called
    at the first use: layer 0 and level 0, and no pixels yet.
    """
    #  QRhiTextureUploadEntry::QRhiTextureUploadEntry()
    self._noteCreation(QRhiTextureUploadEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_upload_entry_new',
    ))

  @overload(int, int, QRhiTextureSubresourceUploadDescription)
  def __init__(
      self,
      layer: int,
      level: int,
      desc: QRhiTextureSubresourceUploadDescription,
  ) -> None:
    """
    Calls Qt's 'QRhiTextureUploadEntry::QRhiTextureUploadEntry(int
    layer, int level, const QRhiTextureSubresourceUploadDescription
    &desc)' at once.

    Parameters
    ----------

    layer : int
      The layer the pixels go to, passed on as it is.

    level : int
      The mip level the pixels go to, passed on as it is.

    desc : QRhiTextureSubresourceUploadDescription
      Passed on as a value: Qt copies the C++ object, which stays
      Python's own.
    """
    #  QRhiTextureUploadEntry::QRhiTextureUploadEntry(int layer, int
    #      level, const QRhiTextureSubresourceUploadDescription &desc)
    self._noteCreation(QRhiTextureUploadEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_upload_entry_new_of', layer, level,
        self._valueOf(desc),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiTextureUploadEntry) -> None:
    """
    Calls C++'s copy constructor of QRhiTextureUploadEntry at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiTextureUploadEntry
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiTextureUploadEntry::QRhiTextureUploadEntry(const
    #      QRhiTextureUploadEntry &other)
    self._noteCreation(QRhiTextureUploadEntry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_upload_entry_copy', self._valueOf(other),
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
