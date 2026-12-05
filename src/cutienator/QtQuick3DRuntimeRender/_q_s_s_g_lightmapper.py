"""
QSSGLightmapper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapper_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLightmapper to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSSGLightmapper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapper: a plain Python object standing in
  front of one C++ QSSGLightmapper.

  What exists
  -----------

  No function of Qt's QSSGLightmapper yet. It can be made from Python, in 1
  way; see '__init__'.

  What has no ritual
  ------------------

  13 of the 14 functions Qt declares: 13 cannot be called and cannot be
  called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSSGLightmapper is created at the first use, not by
    'QSSGLightmapper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGLightmapper.
  - Each name of Qt's QSSGLightmapper that has no cute function yet, 'add',
    'bake', 'denoise', 'reset', 'run', 'setDenoiseOnly', 'setOptions',
    'setOutputCallback', 'setRhiBackend', 'setupLights', 'waitForInit', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGLightmapper, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class BakingStatus(CuteNum, scoped=True):
    """
    The enum 'QSSGLightmapper::BakingStatus' of Qt, with the 7 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    Info = Kee[int](1)
    Warning = Kee[int](2)
    Error = Kee[int](3)
    Cancelled = Kee[int](4)
    Failed = Kee[int](5)
    Complete = Kee[int](6)

  #  The classes Qt writes inside QSSGLightmapper, each a class in here as in
  #  C++.

  class BakingControl(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGLightmapper::BakingControl: a plain Python
    object standing in front of one C++ QSSGLightmapper::BakingControl.

    C++ hands a QSSGLightmapper::BakingControl around as a copy, so every C++
    QSSGLightmapper::BakingControl behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGLightmapper::BakingControl yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGLightmapper::BakingControl that Python can read are attributes, 1 in
    all: 'cancelled'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGLightmapper::BakingControl::~BakingControl()': the
      destructor: Python removes its C++ QSSGLightmapper::BakingControl by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGLightmapper::BakingControl is created at the first use, not
      by 'QSSGLightmapper::BakingControl(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGLightmapper::BakingControl back gives a copy
      the ritual made for Python, in a new cute
      QSSGLightmapper::BakingControl.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGLightmapper::BakingControl'

    #  Qt's '~QSSGLightmapper::BakingControl()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGLightmapper::BakingControl behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QSSGLightmapper13BakingControlD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGLightmapper::BakingControl, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    cancelled = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cancelled.GET
    def _getCancelled(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGLightmapper::BakingControl::cancelled'.
      """
      #  reads the data member bool QSSGLightmapper::BakingControl::cancelled
      return self.uglySide.call(
          'ritual_get_15QSSGLightmapper13BakingControl9cancelled',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cancelled.SET
    def _setCancelled(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGLightmapper::BakingControl::cancelled'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('cancelled', value, bool)
      #  writes the data member bool
      #      QSSGLightmapper::BakingControl::cancelled
      self.uglySide.call(
          'ritual_set_15QSSGLightmapper13BakingControl9cancelled', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BakingControl:
      """
      Gives a new QSSGLightmapper::BakingControl made by Qt's copy
      constructor: a C++ QSSGLightmapper::BakingControl of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGLightmapper.BakingControl(self)

    def __deepcopy__(self, memo: dict) -> BakingControl:
      """As '__copy__': C++ copies a QSSGLightmapper::BakingControl whole."""
      return QSSGLightmapper.BakingControl(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLightmapper::BakingControl::BakingControl()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglightmapper-bakingcontrol.html#BakingControl
      """
      #  QSSGLightmapper::BakingControl::BakingControl()
      self._noteCreation(
          QSSGLightmapper.BakingControl, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN15QSSGLightmapper13BakingControlC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGLightmapper.BakingControl) -> None:
      """
      Notes what was given, for Qt's
      'QSSGLightmapper::BakingControl::BakingControl(const
      QSSGLightmapper::BakingControl &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssglightmapper-bakingcontrol.html#BakingControl

      Parameters
      ----------

      other : QSSGLightmapper.BakingControl
        Passed on as a value: Qt reads the C++
        QSSGLightmapper::BakingControl, which stays Python's own.
      """
      #  QSSGLightmapper::BakingControl::BakingControl(const
      #      QSSGLightmapper::BakingControl &other)
      self._noteCreation(
          QSSGLightmapper.BakingControl, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN15QSSGLightmapper13BakingControlC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGLightmapper) -> None:
    """
    Notes what was given, for Qt's 'QSSGLightmapper::QSSGLightmapper(const
    QSSGLightmapper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapper.html#QSSGLightmapper

    Parameters
    ----------

    other : QSSGLightmapper
      Passed on as a value: Qt reads the C++ QSSGLightmapper, which stays
      Python's own.
    """
    #  QSSGLightmapper::QSSGLightmapper(const QSSGLightmapper &other)
    self._noteCreation(QSSGLightmapper, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGLightmapperC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def add(*__, **_) -> Never:
    """
    Qt's 'qsizetype QSSGLightmapper::add(const QSSGBakedLightingModel
    &model)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.add' has no cute function yet. Qt's 'qsizetype "
        "QSSGLightmapper::add(const QSSGBakedLightingModel &model)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def bake(*__, **_) -> Never:
    """
    Qt's 'bool QSSGLightmapper::bake()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.bake' has no cute function yet. Qt's 'bool "
        "QSSGLightmapper::bake()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def denoise(*__, **_) -> Never:
    """
    Qt's 'bool QSSGLightmapper::denoise()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.denoise' has no cute function yet. Qt's 'bool "
        "QSSGLightmapper::denoise()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def reset(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::reset()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.reset' has no cute function yet. Qt's 'void "
        "QSSGLightmapper::reset()': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def run(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::run(QOffscreenSurface *fallbackSurface)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.run' has no cute function yet. Qt's 'void "
        "QSSGLightmapper::run(QOffscreenSurface *fallbackSurface)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setDenoiseOnly(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::setDenoiseOnly(bool value)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.setDenoiseOnly' has no cute function yet. Qt's "
        "'void QSSGLightmapper::setDenoiseOnly(bool value)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setOptions(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::setOptions(const QSSGLightmapperOptions
    &options)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.setOptions' has no cute function yet. Qt's 'void "
        "QSSGLightmapper::setOptions(const QSSGLightmapperOptions "
        "&options)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setOutputCallback(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::setOutputCallback(Callback callback)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.setOutputCallback' has no cute function yet. Qt's "
        "'void QSSGLightmapper::setOutputCallback(Callback callback)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def setRhiBackend(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::setRhiBackend(QRhi::Implementation backend)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.setRhiBackend' has no cute function yet. Qt's "
        "'void QSSGLightmapper::setRhiBackend(QRhi::Implementation "
        "backend)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setupLights(*__, **_) -> Never:
    """
    Qt's 'bool QSSGLightmapper::setupLights(const QSSGRenderer &renderer)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.setupLights' has no cute function yet. Qt's 'bool "
        "QSSGLightmapper::setupLights(const QSSGRenderer &renderer)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def waitForInit(*__, **_) -> Never:
    """
    Qt's 'void QSSGLightmapper::waitForInit()': cannot be called and cannot
    be called through the meta-object and cannot be copied: no header file
    has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGLightmapper.waitForInit' has no cute function yet. Qt's 'void "
        "QSSGLightmapper::waitForInit()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
