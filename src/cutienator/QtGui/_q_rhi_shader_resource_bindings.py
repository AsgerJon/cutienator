"""
QRhiShaderResourceBindings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiShaderResourceBindings in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags
from . import QRhiResource, QRhiShaderResourceBinding

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List

  from ..QtCore import QList


class QRhiShaderResourceBindings(QRhiResource):
  """
  The cute side of Qt's QRhiShaderResourceBindings: all that the
  shaders of a pipeline read or write, as a list of
  QRhiShaderResourceBinding, one for each binding point. A pipeline is
  made with one, and 'QRhiCommandBuffer.setShaderResources' says which
  one a draw uses.

  It is built on the cute 'QRhiResource', as Qt's
  QRhiShaderResourceBindings is built on Qt's QRhiResource, and has
  everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newShaderResourceBindings()'. Python never
  removes the C++ object by itself; see 'QRhiResource'.

  What exists
  -----------

  'setBindings', 'bindingAt', 'bindingCount', 'isLayoutCompatible',
  'serializedLayoutDescription', 'create' and 'updateResources', and
  the enum 'UpdateFlag'.

  What to expect
  --------------

  - 'setBindings' takes a list of Python, where C++ takes a list in
    braces or two iterators. The object keeps a copy of each element,
    and has them on the graphics card after its 'create()'.
  - 'bindingAt' gives a copy, where C++ gives the address of the
    element inside the object.

  What is left out, and why
  -------------------------

  - Qt's 'cbeginBindings' and 'cendBindings': iterators of C++; the
    count and 'bindingAt' stand for them.
  """

  class UpdateFlag(CuteFlags):
    """
    The flags enum 'QRhiShaderResourceBindings::UpdateFlag' of Qt, with
    the 1 name Qt gives in it. Qt names the type of its combinations
    'QRhiShaderResourceBindings::UpdateFlags'.
    """

    BindingsAreSorted = 0x1

  UpdateFlags = UpdateFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiShaderResourceBindings'

  #  A program may use a QRhiShaderResourceBindings and may not make
  #  one: Qt's QRhi alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def bindingCount(self) -> int:
    """Calls Qt's 'qsizetype QRhiShaderResourceBindings::bindingCount()
    const'."""
    #  qsizetype QRhiShaderResourceBindings::bindingCount() const
    return self.uglySide.call('ritual_cute_rhi_bindings_binding_count')

  def serializedLayoutDescription(self) -> QList['quint32']:
    """
    Calls Qt's 'QVector<quint32>
    QRhiShaderResourceBindings::serializedLayoutDescription() const':
    numbers that are the same for two objects exactly when their layouts
    are compatible, to tell them apart by without the objects. They are
    there after 'create()'.

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<quint32>
    #      QRhiShaderResourceBindings::serializedLayoutDescription() const
    address = self.uglySide.call(
        'ritual_cute_rhi_bindings_serialized_layout_description')
    from ..QtCore import QList
    return QList['quint32']._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(list)
  def setBindings(self, list: List[QRhiShaderResourceBinding]) -> None:
    """
    Calls Qt's 'void QRhiShaderResourceBindings::setBindings(
    InputIterator first, InputIterator last)': the bindings given take
    the place of those the object had.

    Parameters
    ----------

    list : List[QRhiShaderResourceBinding]
      A list of Python. The object keeps a copy of each element, which
      stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiShaderResourceBinding. Nothing reaches C++
      then.
    """
    #  template<typename InputIterator> void
    #      QRhiShaderResourceBindings::setBindings(InputIterator first,
    #      InputIterator last)
    addresses = []
    for item in list:
      if not isinstance(item, QRhiShaderResourceBinding):
        raise TypeException('binding', item, QRhiShaderResourceBinding)
      addresses.append(self._valueOf(item, 'QRhiShaderResourceBinding'))
    #  Held by a name until the ritual has run.
    held = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_bindings_set_bindings',
        ctypes.addressof(held), len(held))
    self._noteHanded(bindings=(*(item.__handed_in__ for item in list),))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def bindingAt(self, index: int) -> QRhiShaderResourceBinding:
    """
    Calls Qt's 'const QRhiShaderResourceBinding
    *QRhiShaderResourceBindings::bindingAt(qsizetype index) const'.

    Returns
    -------

    QRhiShaderResourceBinding
      A new cute QRhiShaderResourceBinding around a copy of the binding
      at 'index'. Python owns it; changing it changes nothing in this
      object.

    Raises
    ------

    IndexError
      The object has no binding at 'index'.
    """
    #  const QRhiShaderResourceBinding
    #      *QRhiShaderResourceBindings::bindingAt(qsizetype index) const
    if not 0 <= index < self.bindingCount():
      infoSpec = """QRhiShaderResourceBindings.bindingAt: no binding at
      %d, the object has %d."""
      info = infoSpec % (index, self.bindingCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_bindings_binding_at', index)
    binding = QRhiShaderResourceBinding._cuteOwning(address)
    handed = (self.__handed_in__ or {}).get('bindings', None)
    binding.__handed_in__ = None if handed is None else handed[index]
    return binding

  @overload(THIS)
  def isLayoutCompatible(self, other: QRhiShaderResourceBindings) -> bool:
    """
    Calls Qt's 'bool QRhiShaderResourceBindings::isLayoutCompatible(const
    QRhiShaderResourceBindings *other) const': whether a pipeline made
    with one of the two draws with the other.

    Parameters
    ----------

    other : QRhiShaderResourceBindings
      Passed on as the address of its C++ object.
    """
    #  bool QRhiShaderResourceBindings::isLayoutCompatible(const
    #      QRhiShaderResourceBindings *other) const
    return self.uglySide.call(
        'ritual_cute_rhi_bindings_is_layout_compatible',
        self._addressOf(other))

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiShaderResourceBindings::create()': makes what
    the object has on the graphics card, of the bindings it has now.

    Returns
    -------

    bool
      Whether Qt made it.

    Raises
    ------

    RuntimeError
      A buffer, a texture or a sampler that is bound was removed: Qt goes on
      reading it by its address.
    """
    self._lookAtHanded()
    #  bool QRhiShaderResourceBindings::create()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_bindings_create'))

  @overload()
  @overload(UpdateFlags)
  def updateResources(self, flags: UpdateFlags = UpdateFlags()) -> None:
    """
    Calls Qt's 'void QRhiShaderResourceBindings::updateResources(
    UpdateFlags flags)': has the object take up bindings set anew that
    name other buffers, textures or samplers and leave the layout as it
    was, which costs less than 'create()'.

    Parameters
    ----------

    flags : UpdateFlags
      Passed on as its number. May be left out, as in Qt: it is then
      UpdateFlags().

    Raises
    ------

    RuntimeError
      As of 'create()'.
    """
    self._lookAtHanded()
    #  void QRhiShaderResourceBindings::updateResources(UpdateFlags flags)
    self.uglySide.call(
        'ritual_cute_rhi_bindings_update_resources',
        self._namedNumber('flags', flags))
