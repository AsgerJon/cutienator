"""
QRhiVertexInputLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVertexInputLayout in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiVertexInputAttribute, QRhiVertexInputBinding

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class QRhiVertexInputLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiVertexInputLayout: how the buffers of
  corners of a pipeline are laid out: a QRhiVertexInputBinding for each
  buffer, and a QRhiVertexInputAttribute for each input of the vertex
  shader. 'QRhiGraphicsPipeline.setVertexInputLayout' takes one.

  A program makes one, as in C++, and fills it: 'layout =
  QRhiVertexInputLayout()', 'layout.setBindings([...])',
  'layout.setAttributes([...])'. C++ hands one around as a copy, so
  every C++ object behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  'setBindings', 'bindingAt', 'bindingCount', 'setAttributes',
  'attributeAt', 'attributeCount', '__eq__' and '__ne__'. It can be made
  from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'setBindings' and 'setAttributes' take a list of Python, where C++
    takes a list in braces or two iterators. The layout keeps a copy of
    each element.
  - 'bindingAt' and 'attributeAt' give a copy, where C++ gives the
    address of the element inside the layout.

  What is left out, and why
  -------------------------

  - Qt's 'cbeginBindings', 'cendBindings', 'cbeginAttributes' and
    'cendAttributes': iterators of C++; the count and 'bindingAt' or
    'attributeAt' stand for them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _arrayOf(name: str, items: List[Any], cls: type) -> Any:
    """Gives an array of 'ctypes' of the addresses of the C++ objects
    behind a list of cute objects of one class, which the caller keeps
    by a name until its ritual has run. Raises TypeException for an
    element of another class."""
    addresses = []
    for item in items:
      if not isinstance(item, cls):
        raise TypeException(name, item, cls)
      addresses.append(CuteMixin._valueOf(item, cls.__qt_class__))
    return (ctypes.c_void_p * len(addresses))(*addresses)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVertexInputLayout'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vertex_layout_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def bindingCount(self) -> int:
    """Calls Qt's 'qsizetype QRhiVertexInputLayout::bindingCount()
    const'."""
    #  qsizetype QRhiVertexInputLayout::bindingCount() const
    return self.uglySide.call('ritual_cute_rhi_vertex_layout_binding_count')

  def attributeCount(self) -> int:
    """Calls Qt's 'qsizetype QRhiVertexInputLayout::attributeCount()
    const'."""
    #  qsizetype QRhiVertexInputLayout::attributeCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_vertex_layout_attribute_count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(list)
  def setBindings(self, list: List[QRhiVertexInputBinding]) -> None:
    """
    Calls Qt's 'void QRhiVertexInputLayout::setBindings(InputIterator
    first, InputIterator last)': the bindings given take the place of
    those the layout had, one for each buffer of corners.

    Parameters
    ----------

    list : List[QRhiVertexInputBinding]
      A list of Python. The layout keeps a copy of each element, which
      stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiVertexInputBinding. Nothing reaches C++ then.
    """
    #  template<typename InputIterator> void
    #      QRhiVertexInputLayout::setBindings(InputIterator first,
    #      InputIterator last)
    held = self._arrayOf('binding', list, QRhiVertexInputBinding)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_layout_set_bindings',
        ctypes.addressof(held), len(held))

  @overload(list)
  def setAttributes(self, list: List[QRhiVertexInputAttribute]) -> None:
    """
    Calls Qt's 'void QRhiVertexInputLayout::setAttributes(InputIterator
    first, InputIterator last)': the attributes given take the place of
    those the layout had, one for each input of the vertex shader.

    Parameters
    ----------

    list : List[QRhiVertexInputAttribute]
      A list of Python. The layout keeps a copy of each element, which
      stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiVertexInputAttribute. Nothing reaches C++
      then.
    """
    #  template<typename InputIterator> void
    #      QRhiVertexInputLayout::setAttributes(InputIterator first,
    #      InputIterator last)
    held = self._arrayOf('attribute', list, QRhiVertexInputAttribute)
    self.uglySide.call(
        'ritual_cute_rhi_vertex_layout_set_attributes',
        ctypes.addressof(held), len(held))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVertexInputLayout:
    """
    Gives a new QRhiVertexInputLayout made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiVertexInputLayout(self)

  def __deepcopy__(self, memo: dict) -> QRhiVertexInputLayout:
    """As '__copy__': C++ copies a QRhiVertexInputLayout whole."""
    return QRhiVertexInputLayout(self)

  @overload(THIS)
  def __eq__(self, rhs: QRhiVertexInputLayout) -> bool:
    """
    Calls Qt's 'bool operator==(const QRhiVertexInputLayout &a, const
    QRhiVertexInputLayout &b)': whether the bindings and the attributes are
    the same.
    """
    #  bool operator==(const QRhiVertexInputLayout &a, const
    #      QRhiVertexInputLayout &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_layout_equal',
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
  def __ne__(self, rhs: QRhiVertexInputLayout) -> bool:
    """
    Calls Qt's 'bool operator!=(const QRhiVertexInputLayout &a, const
    QRhiVertexInputLayout &b)', which is Qt's '==' turned round.
    """
    #  bool operator!=(const QRhiVertexInputLayout &a, const
    #      QRhiVertexInputLayout &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_layout_equal',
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
    'QRhiVertexInputLayout::QRhiVertexInputLayout()', which is called at
    the first use: no bindings and no attributes.
    """
    #  QRhiVertexInputLayout::QRhiVertexInputLayout()
    self._noteCreation(QRhiVertexInputLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_layout_new',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiVertexInputLayout) -> None:
    """
    Calls C++'s copy constructor of QRhiVertexInputLayout at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiVertexInputLayout
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QRhiVertexInputLayout::QRhiVertexInputLayout(const
    #      QRhiVertexInputLayout &other)
    self._noteCreation(QRhiVertexInputLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_vertex_layout_copy',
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

  @overload(int)
  def bindingAt(self, index: int) -> QRhiVertexInputBinding:
    """
    Calls Qt's 'const QRhiVertexInputBinding
    *QRhiVertexInputLayout::bindingAt(qsizetype index) const'.

    Returns
    -------

    QRhiVertexInputBinding
      A new cute QRhiVertexInputBinding around a copy of the binding at
      'index'. Python owns it; changing it changes nothing in the
      layout.

    Raises
    ------

    IndexError
      The layout has no binding at 'index'.
    """
    #  const QRhiVertexInputBinding *QRhiVertexInputLayout::bindingAt(
    #      qsizetype index) const
    if not 0 <= index < self.bindingCount():
      infoSpec = """QRhiVertexInputLayout.bindingAt: no binding at %d, the
      layout has %d."""
      info = infoSpec % (index, self.bindingCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_vertex_layout_binding_at', index)
    return QRhiVertexInputBinding._cuteOwning(address)

  @overload(int)
  def attributeAt(self, index: int) -> QRhiVertexInputAttribute:
    """
    Calls Qt's 'const QRhiVertexInputAttribute
    *QRhiVertexInputLayout::attributeAt(qsizetype index) const'.

    Returns
    -------

    QRhiVertexInputAttribute
      A new cute QRhiVertexInputAttribute around a copy of the attribute
      at 'index'. Python owns it; changing it changes nothing in the
      layout.

    Raises
    ------

    IndexError
      The layout has no attribute at 'index'.
    """
    #  const QRhiVertexInputAttribute *QRhiVertexInputLayout::attributeAt(
    #      qsizetype index) const
    if not 0 <= index < self.attributeCount():
      infoSpec = """QRhiVertexInputLayout.attributeAt: no attribute at %d,
      the layout has %d."""
      info = infoSpec % (index, self.attributeCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_vertex_layout_attribute_at', index)
    return QRhiVertexInputAttribute._cuteOwning(address)
