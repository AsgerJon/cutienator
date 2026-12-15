"""
QRhiVulkanInitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiVulkanInitParams in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QByteArray, QList
from . import QRhiInitParams, QVulkanInstance, QWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class QRhiVulkanInitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiVulkanInitParams: what a program makes a QRhi
  with that draws by Vulkan:

    instance = QVulkanInstance()
    instance.setExtensions(
        QRhiVulkanInitParams.preferredInstanceExtensions())
    if instance.create():
      params = QRhiVulkanInitParams()
      params.inst = instance
      rhi = QRhi.create(QRhi.Implementation.Vulkan, params)

  'instance.create()' is False where the computer has no Vulkan, and 'rhi'
  is None where no graphics card will do. It is built on the cute
  'QRhiInitParams', as Qt's is on Qt's.

  A struct of C++ with data members, which a program makes. C++ hands one
  around as a copy, so every C++ object behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 3 in all, named here with
  what each holds in one just made: 'inst' (None), 'window' (None) and
  'deviceExtensions' (an empty list); see the section 'NAMESPACE'. The two
  static functions 'preferredInstanceExtensions' and
  'preferredExtensionsForImportedDevice' are here too. It can be made from
  Python, in 2 ways; see '__init__'.

  What each is for
  ----------------

  - 'inst' has to be there: the QVulkanInstance of the program, after its
    'create()' gave True. 'QRhi.create' raises ValueError without it.
  - 'window' is the window the QRhi will draw into, where there is one. Qt
    recommends naming it: it then picks a queue of the graphics card that
    can show what it draws. Its surface type has to be
    'QSurface.SurfaceType.VulkanSurface'.
  - 'deviceExtensions' names extensions of Vulkan the QRhi asks of the
    graphics card beside its own, for a program with commands of its own.
    One the graphics card does not have is left out, with a warning.

  What to expect
  --------------

  - The objects set here are held by this object, and by a QRhi made with
    it until that QRhi is gone, so the program need not hold them.
  - Qt reads the parameters as the QRhi is made and never again: they may
    change or go after that.
  - 'deviceExtensions' stands for the member itself: a change made through
    it changes this object. Anything but what a member holds is refused
    with 'TypeException', and never reaches C++.
  - Qt for macOS comes without Vulkan: making one raises
    'NotImplementedError' there.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def preferredInstanceExtensions() -> QList[QByteArray]:
    """
    Calls Qt's 'static QByteArrayList
    QRhiVulkanInitParams::preferredInstanceExtensions()': the extensions a
    QRhi would like the QVulkanInstance to have. 'setExtensions' of the
    instance takes the list as it is, before its 'create()': what the
    computer does not have is left out. Without them a QRhi can do less.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  static QByteArrayList
    #      QRhiVulkanInitParams::preferredInstanceExtensions()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_cute_rhi_vulkan_init_params_preferred_instance_extensions')
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def preferredExtensionsForImportedDevice() -> QList[QByteArray]:
    """
    Calls Qt's 'static QByteArrayList
    QRhiVulkanInitParams::preferredExtensionsForImportedDevice()': the
    extensions a QRhi would like a device of Vulkan to have that the program
    makes itself and hands over, see 'QRhiVulkanNativeHandles'. Without them
    a QRhi can do less.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  static QByteArrayList
    #      QRhiVulkanInitParams::preferredExtensionsForImportedDevice()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_cute_rhi_vulkan_init_params_preferred_imported_extensions')
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiVulkanInitParams'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_vulkan_init_params_drop'

  #  Fallback Variables

  #  Private Variables
  #  The cute objects whose addresses the C++ object holds. Nothing but the
  #  setters below writes those, so each is what its member names.
  __kept_instance__: Optional[QVulkanInstance] = None
  __kept_window__: Optional[QWindow] = None

  #  Public Variables
  #  The data members of the struct, each read and written where the C++
  #  object is.
  inst = Field()
  window = Field()
  deviceExtensions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inst.GET
  def _getInst(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance *QRhiVulkanInitParams::inst':
    the instance of Vulkan. Gives the cute object that was set, or None.
    """
    #  reads the data member QVulkanInstance *QRhiVulkanInitParams::inst
    address = self.uglySide.call('ritual_cute_rhi_vulkan_init_params_inst')
    return None if address is None else self.__kept_instance__

  @window.GET
  def _getWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow *QRhiVulkanInitParams::window': the
    window the QRhi will draw into. Gives the cute object that was set, or
    None.
    """
    #  reads the data member QWindow *QRhiVulkanInitParams::window
    address = self.uglySide.call(
        'ritual_cute_rhi_vulkan_init_params_window')
    return None if address is None else self.__kept_window__

  @deviceExtensions.GET
  def _getDeviceExtensions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QRhiVulkanInitParams::deviceExtensions' in place: the names of the
    extensions. What it gives stands for the member itself, and a change
    made through it changes this object. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArrayList
    #      QRhiVulkanInitParams::deviceExtensions
    address = self.uglySide.call(
        'ritual_cute_rhi_vulkan_init_params_device_extensions')
    return QList[QByteArray]._cuteInside(address, self)

  def _keptForRhi(self) -> Tuple[Any, ...]:
    """
    Gives the cute objects a QRhi made with these parameters goes on using,
    which 'QRhi.create' holds until the QRhi is gone: the instance and the
    window that are set.

    Raises
    ------

    ValueError
      'inst' is None: Qt takes it for granted, and the program would end
      where Qt cannot make an instance itself.

    RuntimeError
      Qt has removed the window.
    """
    if self.inst is None:
      infoSpec = """'QRhi.create' was handed a '%s' with no 'inst': Vulkan
      needs the 'QVulkanInstance' of the program, after its 'create()' gave
      True."""
      name = type(self).__name__
      raise ValueError(' '.join((infoSpec % name).split()))
    kept = (*(
        one for one in (self.inst, self.window) if one is not None),)
    for one in kept:
      #  Raises where Qt has removed the C++ object.
      one.uglySide.getAddress()
    return kept

  def _checkForAdapters(self) -> None:
    """
    Looks whether 'QRhi.enumerateAdapters' can be asked with these
    parameters.

    Raises
    ------

    ValueError
      'inst' is None, or its 'create()' did not give True: Qt asks it for
      the functions of Vulkan without looking, and the program would end.
    """
    if self.inst is None or not self.inst.isValid():
      infoSpec = """'QRhi.enumerateAdapters' was handed a '%s' with no
      'inst' that is there: Vulkan needs the 'QVulkanInstance' of the
      program, after its 'create()' gave True."""
      name = type(self).__name__
      raise ValueError(' '.join((infoSpec % name).split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inst.SET
  def _setInst(self, value: Optional[QVulkanInstance]) -> None:
    """
    Writes Qt's data member 'QVulkanInstance *QRhiVulkanInitParams::inst',
    and holds the cute object. Anything but a QVulkanInstance or None is
    refused with 'TypeException'.
    """
    if value is not None and not isinstance(value, QVulkanInstance):
      raise TypeException('inst', value, QVulkanInstance, type(None))
    #  writes the data member QVulkanInstance *QRhiVulkanInitParams::inst
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_init_params_set_inst',
        self._lentAddressOf(value),
    )
    self.__kept_instance__ = value

  @window.SET
  def _setWindow(self, value: Optional[QWindow]) -> None:
    """
    Writes Qt's data member 'QWindow *QRhiVulkanInitParams::window', and
    holds the cute object. Anything but a QWindow or None is refused with
    'TypeException'.
    """
    if value is not None and not isinstance(value, QWindow):
      raise TypeException('window', value, QWindow, type(None))
    #  writes the data member QWindow *QRhiVulkanInitParams::window
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_init_params_set_window',
        self._lentAddressOf(value),
    )
    self.__kept_window__ = value

  @deviceExtensions.SET
  def _setDeviceExtensions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QRhiVulkanInitParams::deviceExtensions'. A list or tuple of Python is
    made a list of Qt first, and refused with 'TypeError' where an element
    is no QByteArray. Anything but a list is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('deviceExtensions', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QRhiVulkanInitParams::deviceExtensions
    self.uglySide.call(
        'ritual_cute_rhi_vulkan_init_params_set_device_extensions',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiVulkanInitParams:
    """
    Gives a new QRhiVulkanInitParams made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiVulkanInitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiVulkanInitParams:
    """As '__copy__': C++ copies a QRhiVulkanInitParams whole."""
    return QRhiVulkanInitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's 'QRhiVulkanInitParams::QRhiVulkanInitParams()' at once: no
    instance, no window and no extensions.

    Raises
    ------

    NotImplementedError
      This Qt knows nothing of Vulkan, as Qt for macOS, or the computer had
      no headers of Vulkan when cutienator was summoned.
    """
    #  QRhiVulkanInitParams::QRhiVulkanInitParams()
    self._noteCreation(
        QRhiVulkanInitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_init_params_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiVulkanInitParams) -> None:
    """
    Calls C++'s copy constructor of QRhiVulkanInitParams at once, as C++
    does: it reads what it is handed as it is now. The copy names the same
    instance and window, and holds them too.

    Parameters
    ----------

    other : QRhiVulkanInitParams
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiVulkanInitParams::QRhiVulkanInitParams(const
    #      QRhiVulkanInitParams &other)
    self._noteCreation(
        QRhiVulkanInitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_vulkan_init_params_copy',
            self._valueOf(other),
        ))
    self._getUglySide()
    self.__kept_instance__ = other.__kept_instance__
    self.__kept_window__ = other.__kept_window__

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
