"""
QGles2Sampler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2Sampler to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QRhiSampler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGles2Sampler(QRhiSampler):
  """
  The cute side of Qt's QGles2Sampler: a plain Python object standing in
  front of one C++ QGles2Sampler.

  It is built on the cute 'QRhiSampler', as Qt's QGles2Sampler is built on
  Qt's QRhiSampler, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2Sampler that has a ritual and that Python can
  call so far, 2 names in all: 'destroy', 'create'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QGles2Sampler
  that Python can read are attributes, 2 in all: 'd', 'generation'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2Sampler::~QGles2Sampler()': the destructor: Python never
    removes a C++ QGles2Sampler.

  What to expect
  --------------

  - The C++ QGles2Sampler is created at the first use, not by
    'QGles2Sampler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2Sampler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2Sampler'

  #  A C++ QGles2Sampler Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2Sampler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2Sampler, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> QGles2SamplerData:
    """
    Reads Qt's data member 'QGles2SamplerData QGles2Sampler::d' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGles2Sampler. It keeps this object alive while it is held.
    """
    #  reads the data member QGles2SamplerData QGles2Sampler::d
    address = self.uglySide.call('ritual_get_13QGles2Sampler1d')
    from . import QGles2SamplerData
    return QGles2SamplerData._cuteInside(address, self)

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QGles2Sampler::generation'.
    """
    #  reads the data member uint QGles2Sampler::generation
    return self.uglySide.call('ritual_get_13QGles2Sampler10generation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QGles2SamplerData) -> None:
    """
    Writes Qt's data member 'QGles2SamplerData QGles2Sampler::d'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGles2SamplerData
    if not isinstance(value, QGles2SamplerData):
      raise TypeException('d', value, QGles2SamplerData)
    #  writes the data member QGles2SamplerData QGles2Sampler::d
    self.uglySide.call('ritual_set_13QGles2Sampler1d', self._valueOf(value))

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QGles2Sampler::generation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QGles2Sampler::generation
    self.uglySide.call('ritual_set_13QGles2Sampler10generation', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      QRhiImplementation, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.Filter, QRhiSampler.AddressMode, QRhiSampler.AddressMode,
      QRhiSampler.AddressMode,
  )
  @overload(
      NoneType, QRhiSampler.Filter, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.AddressMode, QRhiSampler.AddressMode,
      QRhiSampler.AddressMode,
  )
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      magFilter: QRhiSampler.Filter,
      minFilter: QRhiSampler.Filter,
      mipmapMode: QRhiSampler.Filter,
      u: QRhiSampler.AddressMode,
      v: QRhiSampler.AddressMode,
      w: QRhiSampler.AddressMode,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGles2Sampler::QGles2Sampler(QRhiImplementation *rhi, Filter magFilter,
    Filter minFilter, Filter mipmapMode, AddressMode u, AddressMode v,
    AddressMode w)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgles2sampler.html#QGles2Sampler

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    magFilter : QRhiSampler.Filter
      Passed on as its number.

    minFilter : QRhiSampler.Filter
      Passed on as its number.

    mipmapMode : QRhiSampler.Filter
      Passed on as its number.

    u : QRhiSampler.AddressMode
      Passed on as its number.

    v : QRhiSampler.AddressMode
      Passed on as its number.

    w : QRhiSampler.AddressMode
      Passed on as its number.
    """
    #  QGles2Sampler::QGles2Sampler(QRhiImplementation *rhi, Filter
    #      magFilter, Filter minFilter, Filter mipmapMode, AddressMode u,
    #      AddressMode v, AddressMode w)
    self._noteCreation(QGles2Sampler, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN13QGles2SamplerC1EP18QRhiImplementationN11QRhiSampler6Fil'
        'terES3_S3_NS2_11AddressModeES4_S4_',
        self._addressOf(rhi), magFilter.value, minFilter.value,
        mipmapMode.value, u.value, v.value, w.value,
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QGles2Sampler::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2sampler.html#destroy
    """
    #  void QGles2Sampler::destroy()
    ritual = 'ritual_ZN13QGles2Sampler7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QGles2Sampler7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QGles2Sampler::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2sampler.html#create
    """
    #  bool QGles2Sampler::create()
    ritual = 'ritual_ZN13QGles2Sampler6createEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QGles2Sampler6createEv'
    return self.uglySide.call(ritual)
