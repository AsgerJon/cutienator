"""
QSGMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgmaterial.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', written by hand on 2026-12-22, and '_isLike', written by
#  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals, SceneUgly
from . import QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGMaterialShader, QSGMaterialType


class QSGMaterial(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGMaterial: a plain Python object standing in front
  of one C++ QSGMaterial.

  What exists
  -----------

  Every function of Qt's QSGMaterial that has a ritual and that Python can
  call so far, 6 names in all: 'type', 'createShader', 'compare', 'flags',
  'setFlag', 'viewCount'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGMaterial::~QSGMaterial()': the destructor: Python never removes
    a C++ QSGMaterial.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSGMaterial is created at the first use, not by
    'QSGMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QSGMaterial.
  - Qt removes a material together with its node, where a flag of that says
    so. Every use of the cute object raises 'RuntimeError' from then on.
    Written by hand on 2026-12-22 (the ledger's P215); see 'SceneUgly'.
  """

  #  The enums Qt writes inside QSGMaterial, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QSGMaterial::Flag' of Qt, with the 9 names Qt gives in
    it. Qt names the type of its combinations 'QSGMaterial::Flags'.
    """

    Blending = 0x1
    RequiresDeterminant = 0x2
    RequiresFullMatrixExceptTranslate = 0x6
    RequiresFullMatrix = 0xe
    NoBatching = 0x10
    MultiView2 = 0x10000
    MultiView3 = 0x20000
    MultiView4 = 0x40000
    CustomCompileStep = 0x10

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGMaterial'

  #  Knows when Qt has removed the C++ object.
  __ugly_class__ = SceneUgly

  #  A C++ QSGMaterial Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGMaterial'

  #  The functions Qt calls itself that QSGMaterial is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'type': (
          ('_ZNK11QSGMaterial4typeEv',
           ('address', 'address', 'QtQuick:QSGMaterialType'),
           ()),
      ),
      'createShader': (
          ('_ZNK11QSGMaterial12createShaderEN20QSGRendererInterface10Render'
           'ModeE',
           ('address', 'address', 'QtQuick:QSGMaterialShader'),
           (
               ('int', 'enum', 'QtQuick:QSGRendererInterface.RenderMode'),
           )),
      ),
      'compare': (
          ('_ZNK11QSGMaterial7compareEPKS_',
           ('int', 'number', ''),
           (
               ('address', 'address', 'QtQuick:QSGMaterial'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def type(self) -> Optional[QSGMaterialType]:
    """
    Qt's 'QSGMaterialType *QSGMaterial::type() const', an abstract method: a
    class built on QSGMaterial writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#type

    Returns
    -------

    Optional[QSGMaterialType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGMaterial, as
      'super().type()': Qt has no 'type' of its own to run.
    """
    #  QSGMaterialType *QSGMaterial::type() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGMaterial has no 'type' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QSGMaterial4typeEv')
    from . import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @overload(QSGRendererInterface.RenderMode)
  @AbstractCute
  def createShader(
      self,
      renderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGMaterialShader]:
    """
    Qt's 'QSGMaterialShader
    *QSGMaterial::createShader(QSGRendererInterface::RenderMode renderMode)
    const', an abstract method: a class built on QSGMaterial writes it, and
    Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#createShader

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGMaterialShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGMaterial, as
      'super().createShader(renderMode)': Qt has no 'createShader' of its own
      to run.
    """
    #  QSGMaterialShader
    #      *QSGMaterial::createShader(QSGRendererInterface::RenderMode
    #      renderMode) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGMaterial has no 'createShader' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK11QSGMaterial12createShaderEN20QSGRendererInterface10Ren'
        'derModeE',
        renderMode.value,
    )
    from . import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  def _isLike(self, other: QSGMaterial, cls: type) -> bool:
    """
    Says whether another material is of the class of Qt whose function
    'compare' is about to read it as one: by its cute class, or, where Qt
    made it, by what 'type()' says of both. Written by hand on 2026-12-23
    (the ledger's P247).
    """
    if isinstance(other, cls):
      return True
    mine, its = self.type(), other.type()
    return None not in (mine, its) and \
        mine.uglySide.getAddress() == its.uglySide.getAddress()

  @overload(THIS)
  def compare(self, other: QSGMaterial) -> int:
    """
    Calls Qt's 'int QSGMaterial::compare(const QSGMaterial *other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#compare

    Parameters
    ----------

    other : QSGMaterial
      Passed on as the address of its C++ object.
    """
    #  int QSGMaterial::compare(const QSGMaterial *other) const
    ritual = 'ritual_ZNK11QSGMaterial7compareEPKS_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGMaterial7compareEPKS_'
    return self.uglySide.call(ritual, self._addressOf(other))

  def flags(self) -> Flags:
    """
    Calls Qt's 'QSGMaterial::Flags QSGMaterial::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  QSGMaterial::Flags QSGMaterial::flags() const
    return QSGMaterial.Flags(self.uglySide.call(
        'ritual_ZNK11QSGMaterial5flagsEv',
    ))

  def viewCount(self) -> int:
    """
    Calls Qt's 'int QSGMaterial::viewCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#viewCount
    """
    #  int QSGMaterial::viewCount() const
    return self.uglySide.call('ritual_ZNK11QSGMaterial9viewCountEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Flags)
  @overload(Flags, bool)
  def setFlag(self, flags: Flags, on: bool = True) -> None:
    """
    Calls Qt's 'void QSGMaterial::setFlag(Flags flags, bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#setFlag

    Parameters
    ----------

    flags : Flags
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSGMaterial::setFlag(Flags flags, bool on)
    self.uglySide.call(
        'ritual_ZN11QSGMaterial7setFlagE6QFlagsINS_4FlagEEb',
        flags.value, on,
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
    Notes what was given, for Qt's 'QSGMaterial::QSGMaterial()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterial.html#QSGMaterial
    """
    #  QSGMaterial::QSGMaterial()
    self._noteCreation(QSGMaterial, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGMaterialC1Ev',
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
