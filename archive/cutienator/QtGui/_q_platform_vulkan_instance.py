"""
QPlatformVulkanInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformvulkaninstance.h, Qt 6.12.0. Changes made
#  here are lost, save '_takeVulkanFilters', 'errorCode',
#  'getInstanceProcAddr', 'setDebugFilters', 'setDebugUtilsFilters',
#  'supportedExtensions', 'supportedLayers', 'vkInstance', written by hand
#  on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterable, Never, Optional

  from ..QtCore import QByteArray, QVersionNumber
  from . import QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformVulkanInstance(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformVulkanInstance: a plain Python object
  standing in front of one C++ QPlatformVulkanInstance.

  What exists
  -----------

  Every function of Qt's QPlatformVulkanInstance that has a ritual and that
  Python can call so far, 18 names in all: 'd_func', 'supportedApiVersion',
  'createOrAdoptInstance', 'isValid', 'enabledLayers', 'enabledExtensions',
  'supportsPresent', 'presentAboutToBeQueued', 'presentQueued', 'beginFrame',
  'endFrame', 'errorCode', 'getInstanceProcAddr', 'setDebugFilters',
  'setDebugUtilsFilters', 'supportedExtensions', 'supportedLayers',
  'vkInstance'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPlatformVulkanInstancePrivate
    *QPlatformVulkanInstance::d_func() const': takes in Python what
    'QPlatformVulkanInstancePrivate *QPlatformVulkanInstance::d_func()'
    takes.
  - Qt's 'QPlatformVulkanInstance::~QPlatformVulkanInstance()': the
    destructor: Python never removes a C++ QPlatformVulkanInstance.

  What has no ritual
  ------------------

  3 of the 23 functions Qt declares: 2 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QPlatformVulkanInstance is created at the first use, not by
    'QPlatformVulkanInstance(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformVulkanInstance.
  - Qt's functions giving Vulkan's own types, 'errorCode',
    'getInstanceProcAddr', 'supportedExtensions', 'supportedLayers',
    'vkInstance', are written by hand: a VkResult is its number, a VkInstance
    and the address of a function are whole numbers (None for none), and
    Qt's QVulkanInfoVector is a list of cute QVulkanLayer or QVulkanExtension
    objects, each Python's own.
  - Qt's functions taking lists of debug filters, 'setDebugFilters' and
    'setDebugUtilsFilters', are written by hand: each takes an iterable of
    functions of Python, as 'setDebugUtilsFilters([myFilter])', which Python
    holds as long as Qt may call them; what one raises is raised where
    Python was, by 'Rituals.keepException'.
  - Each name of Qt's QPlatformVulkanInstance that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformVulkanInstance'

  #  A C++ QPlatformVulkanInstance Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformVulkanInstance'

  #  The functions Qt calls itself that QPlatformVulkanInstance is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'supportedLayers': (
          'QVulkanInfoVector<QVulkanLayer> '
          'QPlatformVulkanInstance::supportedLayers() const',
      ),
      'supportedExtensions': (
          'QVulkanInfoVector<QVulkanExtension> '
          'QPlatformVulkanInstance::supportedExtensions() const',
      ),
      'errorCode': (
          'VkResult QPlatformVulkanInstance::errorCode() const',
      ),
      'vkInstance': (
          'VkInstance QPlatformVulkanInstance::vkInstance() const',
      ),
      'getInstanceProcAddr': (
          'PFN_vkVoidFunction '
          'QPlatformVulkanInstance::getInstanceProcAddr(const char *)',
      ),
      'setDebugFilters': (
          'void QPlatformVulkanInstance::setDebugFilters(const '
          'QList<QVulkanInstance::DebugFilter> &)',
      ),
      'setDebugUtilsFilters': (
          'void QPlatformVulkanInstance::setDebugUtilsFilters(const '
          'QList<QVulkanInstance::DebugUtilsFilter> &)',
      ),
  }

  #  The functions Qt calls itself that QPlatformVulkanInstance is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'supportedApiVersion': (
          ('_ZNK23QPlatformVulkanInstance19supportedApiVersionEv',
           ('address', 'value', 'QtCore:QVersionNumber'),
           ()),
      ),
      'createOrAdoptInstance': (
          ('_ZN23QPlatformVulkanInstance21createOrAdoptInstanceEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isValid': (
          ('_ZNK23QPlatformVulkanInstance7isValidEv',
           ('bool', 'number', ''),
           ()),
      ),
      'enabledLayers': (
          ('_ZNK23QPlatformVulkanInstance13enabledLayersEv',
           ('address', 'list', 'QList|QtCore:QByteArray'),
           ()),
      ),
      'enabledExtensions': (
          ('_ZNK23QPlatformVulkanInstance17enabledExtensionsEv',
           ('address', 'list', 'QList|QtCore:QByteArray'),
           ()),
      ),
      'supportsPresent': (
          ('_ZN23QPlatformVulkanInstance15supportsPresentEP18VkPhysicalDevi'
           'ce_TjP7QWindow',
           ('bool', 'number', ''),
           (
               ('address', 'memory', ''),
               ('unsigned int', 'number', ''),
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'presentAboutToBeQueued': (
          ('_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP7QWindow',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'presentQueued': (
          ('_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'beginFrame': (
          ('_ZN23QPlatformVulkanInstance10beginFrameEP7QWindow',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'endFrame': (
          ('_ZN23QPlatformVulkanInstance8endFrameEP7QWindow',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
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

  @abstract
  def supportedApiVersion(self) -> QVersionNumber:
    """
    Qt's 'QVersionNumber QPlatformVulkanInstance::supportedApiVersion()
    const', an abstract method: a class built on QPlatformVulkanInstance
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#supportedApiVersion

    Returns
    -------

    QVersionNumber
      A new cute QVersionNumber around the copy Qt gave back. Python owns it.
    """

  @abstract
  def isValid(self) -> bool:
    """
    Qt's 'bool QPlatformVulkanInstance::isValid() const', an abstract method:
    a class built on QPlatformVulkanInstance writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#isValid
    """

  @abstract
  def enabledLayers(self) -> QList[QByteArray]:
    """
    Qt's 'QByteArrayList QPlatformVulkanInstance::enabledLayers() const', an
    abstract method: a class built on QPlatformVulkanInstance writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#enabledLayers

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def enabledExtensions(self) -> QList[QByteArray]:
    """
    Qt's 'QByteArrayList QPlatformVulkanInstance::enabledExtensions() const',
    an abstract method: a class built on QPlatformVulkanInstance writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#enabledExtensions

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @staticmethod
  def _takeVulkanFilters(filters: Any, given: int, role: str) -> list:
    """
    Gives the functions of an iterable of Python as a list, for
    'setDebugFilters' and 'setDebugUtilsFilters', each checked to be
    callable with the 'given' arguments Qt calls such a filter with: the C++
    compiler refuses a filter of another shape, and so Python refuses it
    before C++. A function Python cannot read the parameters of is taken.
    Written by hand.

    Parameters
    ----------

    filters : Any
      What the cute function was given.

    given : int
      How many arguments Qt calls each filter with.

    role : str
      What a filter is called in the errors.

    Raises
    ------

    TypeException
      'filters' is no iterable, or holds something that cannot be called.

    TypeError
      A function does not take the 'given' arguments.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    from collections.abc import Callable, Iterable
    from worktoy.waitaminute import TypeException
    try:
      iterator = iter(filters)
    except TypeError as typeError:
      raise TypeException('filters', filters, Iterable) from typeError
    functions = [*iterator]
    for index, function in enumerate(functions):
      if not callable(function):
        raise TypeException('filters[%d]' % index, function, Callable)
      try:
        signature = inspect.signature(function)
      except (TypeError, ValueError):
        continue
      try:
        signature.bind(*range(given))
      except TypeError as typeError:
        infoSpec = """Qt calls a %s with %d arguments, and filters[%d]
        does not take them: %s."""
        info = infoSpec % (role, given, index, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    return functions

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QPlatformVulkanInstance::QPlatformVulkanInstance()': the class is
    abstract, so C++ cannot make one, and the Cute++ class does not fill in
    every function it leaves open.
    """
    raise NotImplementedError(
        "'QPlatformVulkanInstance.__init__' has no cute function yet. Qt's "
        "'QPlatformVulkanInstance::QPlatformVulkanInstance()': the class is "
        "abstract, so C++ cannot make one, and the Cute++ class does not "
        "fill in every function it leaves open.")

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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QPlatformVulkanInstancePrivate
    *QPlatformVulkanInstance::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QPlatformVulkanInstancePrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QPlatformVulkanInstancePrivate *QPlatformVulkanInstance::d_func()
    return self.uglySide.call('ritual_ZN23QPlatformVulkanInstance6d_funcEv')

  @abstract
  def createOrAdoptInstance(self) -> None:
    """
    Qt's 'void QPlatformVulkanInstance::createOrAdoptInstance()', an abstract
    method: a class built on QPlatformVulkanInstance writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#createOrAdoptInstance
    """

  @overload(int, int, QWindow)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QWindow)
  @overload(NoneType, int, NoneType)
  def supportsPresent(
      self,
      physicalDevice: Optional[int],
      queueFamilyIndex: int,
      window: Optional[QWindow],
  ) -> bool:
    """
    Calls Qt's 'bool
    QPlatformVulkanInstance::supportsPresent(VkPhysicalDevice physicalDevice,
    uint32_t queueFamilyIndex, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#supportsPresent

    In Qt it is an abstract method: a class built on QPlatformVulkanInstance
    writes it, and Qt calls what it wrote, in the shape of this function. It
    is no worktoy '@abstract': 'QBasicPlatformVulkanInstance', built on
    QPlatformVulkanInstance, writes it anew taking other signatures, or none,
    which that would leave abstract. So a class of a program leaving it
    unwritten is made, and its C++ object answers Qt with what the type of
    the answer is made of from nothing.

    Parameters
    ----------

    physicalDevice : Optional[int]
      The address of a 'struct VkPhysicalDevice_T', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    queueFamilyIndex : int
      Passed on as it is.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QPlatformVulkanInstance, as 'super().supportsPresent(physicalDevice,
      queueFamilyIndex, window)': Qt has no 'supportsPresent' of its own to
      run.
    """
    #  bool QPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
    #      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QPlatformVulkanInstance has no 'supportsPresent'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN23QPlatformVulkanInstance15supportsPresentEP18VkPhysicalD'
        'evice_TjP7QWindow',
        physicalDevice, queueFamilyIndex, self._addressOf(window),
    )

  @overload(QWindow)
  @overload(NoneType)
  def presentAboutToBeQueued(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow *window)
    ritual = (
        'ritual_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP7QWind'
        'ow')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP'
          '7QWindow')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QWindow)
  @overload(NoneType)
  def presentQueued(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::presentQueued(QWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#presentQueued

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlatformVulkanInstance::presentQueued(QWindow *window)
    ritual = 'ritual_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow')
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QWindow)
  @overload(NoneType)
  def beginFrame(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::beginFrame(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#beginFrame

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlatformVulkanInstance::beginFrame(QWindow *window)
    ritual = 'ritual_ZN23QPlatformVulkanInstance10beginFrameEP7QWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QPlatformVulkanInstance10beginFrameEP7QWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  @overload(QWindow)
  @overload(NoneType)
  def endFrame(self, window: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::endFrame(QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#endFrame

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlatformVulkanInstance::endFrame(QWindow *window)
    ritual = 'ritual_ZN23QPlatformVulkanInstance8endFrameEP7QWindow'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QPlatformVulkanInstance8endFrameEP7QWindow'
    self.uglySide.call(ritual, self._addressOf(window))

  def errorCode(self) -> int:
    """
    Calls Qt's 'VkResult QPlatformVulkanInstance::errorCode() const': the
    number of Vulkan's VkResult, as 'VK_SUCCESS' is 0 and
    'VK_ERROR_INITIALIZATION_FAILED' is -3. Written by hand, on the ritual
    of the function, which gives a copy of the VkResult that Python reads
    and then removes.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'errorCode' anew: Qt would never
    call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#errorCode

    Returns
    -------

    int
      The VkResult Qt gave back, as its number.
    """
    import ctypes
    from ..occult import Rituals
    #  VkResult QPlatformVulkanInstance::errorCode() const
    address = self.uglySide.call(
        'ritual_ZNK23QPlatformVulkanInstance9errorCodeEv')
    try:
      #  VkResult is an enum of C whose numbers all fit C's 'int', and as
      #  wide as one on Linux, macOS and Windows.
      return ctypes.c_int.from_address(address).value
    finally:
      Rituals.callFrom(
          'QtGui', 'ritual_drop_QPlatformVulkanInstance__VkResult', address)

  @overload(str)
  @overload(NoneType)
  def getInstanceProcAddr(self, name: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'PFN_vkVoidFunction
    QPlatformVulkanInstance::getInstanceProcAddr(const char *name)': the
    address of the function of Vulkan of that name, as a whole number.
    Written by hand, on the ritual of the function, which gives a copy of
    the address that Python reads and then removes.

    A function of C at an address is called from Python by 'ctypes', with
    its parameters as Vulkan declares them, as
    'ctypes.CFUNCTYPE(ctypes.c_int, ...)(address)'.

    An instance 'QVulkanInstance.handle' gives has its library of Vulkan
    loaded. A QBasicPlatformVulkanInstance Python makes itself has it only
    after 'loadVulkanLibrary' found one: before that, Qt's function calls
    through no address and the program ends, as in C++.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'getInstanceProcAddr' anew: Qt
    would never call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#getInstanceProcAddr

    Parameters
    ----------

    name : Optional[str]
      The name of the Vulkan function, as 'vkCreateDevice', passed on as
      the bytes of the text. None is passed on as no text, for which Qt's
      own instances find nothing.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'PFN_vkVoidFunction', as a number; None
      when Qt gave back no address.

    Raises
    ------

    ValueError
      'name' holds the letter of code 0, where C would end the text.
    """
    import ctypes
    from ..occult import Rituals
    #  PFN_vkVoidFunction QPlatformVulkanInstance::getInstanceProcAddr(const
    #      char *name)
    if name is not None and '\0' in name:
      raise ValueError(
          "QPlatformVulkanInstance.getInstanceProcAddr takes a name without "
          "the letter of code 0, where C would end the text: %r" % name)
    address = self.uglySide.call(
        'ritual_ZN23QPlatformVulkanInstance19getInstanceProcAddrEPKc',
        self._bytesOf(name),
    )
    try:
      #  PFN_vkVoidFunction is the address of a function of C, as wide as
      #  'void *' on all three systems.
      return ctypes.c_void_p.from_address(address).value
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QPlatformVulkanInstance__PFN_vkVoidFunction',
          address)

  def setDebugFilters(self, filters: Iterable[Callable]) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::setDebugFilters(const
    QList<QVulkanInstance::DebugFilter> &filters)': the list of Qt is one
    iterable of functions of Python, as 'setDebugFilters([myFilter])'.
    Written by hand: each function is made a function of C by 'ctypes',
    since Qt's DebugFilter is the bare address of one, and the hand ritual
    'ritual_cute_platform_vulkan_set_debug_filters' makes Qt's list of
    them and hands it to the instance.

    Qt calls a filter, of a message of Vulkan's debug output, with 7
    arguments: 'flags', 'objectType', 'object', 'location' and
    'messageCode', each an int (Vulkan's flags and enum as their numbers,
    the handle of the object as a whole number), then 'pLayerPrefix' and
    'pMessage', each a str (None for no text). It gives True where the
    message is filtered, and Qt then shows it no more, or False. What it
    raises is raised where Python was, by 'Rituals.keepException', and so
    is 'TypeError' where it gives anything but True or False; Qt is then
    told False. While such an exception waits to be raised, no filter is
    called, and Qt is told False.

    Python holds the functions until the next 'setDebugFilters' of the
    same C++ QPlatformVulkanInstance, which is when Qt lets go of them: the
    instances of Qt's platforms keep the list until then. Qt says nothing
    as a QPlatformVulkanInstance goes, which is no QObject, so Python holds
    them on, as long as Qt may still call them. One moment is not covered:
    Qt's own instances call the filters of a copy of their list, made under
    a lock and called after it; a message Vulkan reports on another thread
    while 'setDebugFilters' gives the instance a new list may still reach a
    function Python has just let go, and the program ends. Set the filters
    while no other thread calls Vulkan.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'setDebugFilters' anew: Qt would
    never call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#setDebugFilters

    Parameters
    ----------

    filters : Iterable[Callable]
      A list, a tuple, a generator or any other iterable of Python, holding
      functions and nothing else. An empty one leaves the instance without
      filters.

    Raises
    ------

    TypeException
      'filters' is no iterable, or holds something that cannot be called.
      Nothing reaches C++ then.

    TypeError
      A function does not take the 7 arguments, as the C++ compiler refuses
      a filter of another shape. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from ..occult import Rituals
    functions = QPlatformVulkanInstance._takeVulkanFilters(
        filters, 7, 'debug filter')
    #  QVulkanInstance::DebugFilter as Vulkan's headers declare its
    #  parameters: VkDebugReportFlagsEXT is 'uint32_t', and
    #  VkDebugReportObjectTypeEXT an enum as wide as C's 'int'.
    shape = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint64,
        ctypes.c_size_t, ctypes.c_int32, ctypes.c_char_p, ctypes.c_char_p)

    def wrap(function: Callable) -> Any:
      """Gives the function of C Qt calls for one function of Python."""

      def filterForQt(*handed: Any) -> bool:
        """Calls the function of Python for Qt."""
        if Rituals.hasKeptException():
          return False
        try:
          given = [*handed[:5]] + [
              None if text is None else text.decode()
              for text in handed[5:]]
          answer = function(*given)
          if answer is True or answer is False:
            return answer
          infoSpec = """The debug filter Qt called gave %r, and Qt has to
          be told True, for filtered, or False."""
          raise TypeError(' '.join((infoSpec % (answer,)).split()))
        except BaseException as exception:
          Rituals.keepException(exception)
          return False

      return shape(filterForQt)

    made = [wrap(function) for function in functions]
    array = (ctypes.c_void_p * len(made))(
        *[ctypes.cast(call, ctypes.c_void_p).value for call in made])
    #  void QPlatformVulkanInstance::setDebugFilters(const
    #      QList<QVulkanInstance::DebugFilter> &filters)
    self.uglySide.call(
        'ritual_cute_platform_vulkan_set_debug_filters',
        ctypes.addressof(array), len(made),
    )
    #  Held by the module, under the address of the C++ object, as Qt
    #  holds them for the C++ object and not for this cute one. Those held
    #  before are let go now, as Qt let go of them.
    held = globals().setdefault('__vulkan_debug_filters__', dict())
    held[self.uglySide.getAddress()] = made

  def setDebugUtilsFilters(self, filters: Iterable[Callable]) -> None:
    """
    Calls Qt's 'void QPlatformVulkanInstance::setDebugUtilsFilters(const
    QList<QVulkanInstance::DebugUtilsFilter> &filters)': the list of Qt is
    one iterable of functions of Python, as
    'setDebugUtilsFilters([myFilter])'. Written by hand: the hand ritual
    'ritual_cute_platform_vulkan_set_debug_utils_filters' makes Qt's list,
    one functor of C++ for each function, and hands it to the instance.

    Qt calls a filter, of a message of Vulkan's debug output, with 3
    arguments: the severity, a 'QVulkanInstance.DebugMessageSeverityFlags',
    the type, a 'QVulkanInstance.DebugMessageTypeFlags', and the message, a
    'ctypes.c_void_p' at Vulkan's 'VkDebugUtilsMessengerCallbackDataEXT',
    good while the filter runs. It gives True where the message is
    filtered, and Qt then shows it no more, or False. What it raises is
    raised where Python was, by 'Rituals.keepException', and so is
    'TypeError' where it gives anything but True or False; Qt is then told
    False. While such an exception waits to be raised, no filter is called,
    and Qt is told False.

    Qt keeps the functors and copies them as it sees fit. Python holds each
    function exactly as long as a copy of its functor lives, and lets go of
    it when the last one goes: at the next 'setDebugUtilsFilters' of the
    instance, as it goes, or at once where the instance keeps no filters,
    as Qt's own QPlatformVulkanInstance.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'setDebugUtilsFilters' anew: Qt
    would never call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#setDebugUtilsFilters

    Parameters
    ----------

    filters : Iterable[Callable]
      A list, a tuple, a generator or any other iterable of Python, holding
      functions and nothing else. An empty one leaves the instance without
      filters.

    Raises
    ------

    TypeException
      'filters' is no iterable, or holds something that cannot be called.
      Nothing reaches C++ then.

    TypeError
      A function does not take the 3 arguments, as the C++ compiler refuses
      a filter of another shape. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import itertools
    from ..occult import Rituals
    functions = QPlatformVulkanInstance._takeVulkanFilters(
        filters, 3, 'debug utils filter')
    state = globals().get('__vulkan_debug_utils_filters__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only keys: each
      #  function by its key; the function of C every functor calls; the
      #  function of C every functor lets go by; and the next key.
      waiting = dict()

      def call(key: int, severity: int, kind: int, message: Any) -> bool:
        """Calls the function kept under a key, for Qt."""
        from . import QVulkanInstance
        if Rituals.hasKeptException():
          return False
        try:
          answer = waiting[key](
              QVulkanInstance.DebugMessageSeverityFlags(severity),
              QVulkanInstance.DebugMessageTypeFlags(kind),
              ctypes.c_void_p(message))
          if answer is True or answer is False:
            return answer
          infoSpec = """The debug utils filter Qt called gave %r, and Qt
          has to be told True, for filtered, or False."""
          raise TypeError(' '.join((infoSpec % (answer,)).split()))
        except BaseException as exception:
          Rituals.keepException(exception)
          return False

      def drop(key: int) -> None:
        """Lets go of the function kept under a key, for Qt."""
        waiting.pop(key, None)

      state = (
          waiting,
          ctypes.CFUNCTYPE(
              ctypes.c_bool, ctypes.c_void_p, ctypes.c_int, ctypes.c_int,
              ctypes.c_void_p)(call),
          ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__vulkan_debug_utils_filters__', state)
    waiting, call, drop, keys = state
    taken = [next(keys) for _ in functions]
    for key, function in zip(taken, functions):
      waiting[key] = function
    array = (ctypes.c_void_p * len(taken))(*taken)
    try:
      #  void QPlatformVulkanInstance::setDebugUtilsFilters(const
      #      QList<QVulkanInstance::DebugUtilsFilter> &filters)
      self.uglySide.call(
          'ritual_cute_platform_vulkan_set_debug_utils_filters',
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value,
          ctypes.addressof(array), len(taken),
      )
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      for key in taken:
        waiting.pop(key, None)
      raise

  def supportedExtensions(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanExtension>
    QPlatformVulkanInstance::supportedExtensions() const': Qt's
    QVulkanInfoVector, which has no cute class, is a list of Python of cute
    QVulkanExtension objects, each a copy Python owns, with its 'name' and
    'version'. Written by hand, on the ritual of the function and the hand
    ritual 'ritual_cute_platform_vulkan_extension_at', which copies one
    extension after the other out of the vector; the vector is removed
    after.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'supportedExtensions' anew: Qt
    would never call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#supportedExtensions

    Returns
    -------

    list
      The extensions, in Qt's order, each a new cute QVulkanExtension.
    """
    from ..occult import Rituals
    from . import QVulkanExtension
    #  QVulkanInfoVector<QVulkanExtension>
    #      QPlatformVulkanInstance::supportedExtensions() const
    vector = self.uglySide.call(
        'ritual_ZNK23QPlatformVulkanInstance19supportedExtensionsEv')
    extensions = []
    try:
      while True:
        address = Rituals.callFrom(
            'QtGui', 'ritual_cute_platform_vulkan_extension_at', vector,
            len(extensions))
        if address is None:
          return extensions
        extensions.append(QVulkanExtension._cuteOwning(address))
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QPlatformVulkanInstance__QVulkanInfoVector_QVulkanEx'
          'tension',
          vector)

  def supportedLayers(self) -> list:
    """
    Calls Qt's 'QVulkanInfoVector<QVulkanLayer>
    QPlatformVulkanInstance::supportedLayers() const': Qt's
    QVulkanInfoVector, which has no cute class, is a list of Python of cute
    QVulkanLayer objects, each a copy Python owns, with its 'name',
    'version', 'specVersion' and 'description'. Written by hand, on the
    ritual of the function and the hand ritual
    'ritual_cute_platform_vulkan_layer_at', which copies one layer after
    the other out of the vector; the vector is removed after.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'supportedLayers' anew: Qt would
    never call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#supportedLayers

    Returns
    -------

    list
      The layers, in Qt's order, each a new cute QVulkanLayer.
    """
    from ..occult import Rituals
    from . import QVulkanLayer
    #  QVulkanInfoVector<QVulkanLayer>
    #      QPlatformVulkanInstance::supportedLayers() const
    vector = self.uglySide.call(
        'ritual_ZNK23QPlatformVulkanInstance15supportedLayersEv')
    layers = []
    try:
      while True:
        address = Rituals.callFrom(
            'QtGui', 'ritual_cute_platform_vulkan_layer_at', vector,
            len(layers))
        if address is None:
          return layers
        layers.append(QVulkanLayer._cuteOwning(address))
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QPlatformVulkanInstance__QVulkanInfoVector_QVulkanLa'
          'yer',
          vector)

  def vkInstance(self) -> Optional[int]:
    """
    Calls Qt's 'VkInstance QPlatformVulkanInstance::vkInstance() const':
    Vulkan's handle of the instance, as a whole number, as the cute
    'QVulkanInstance.setVkInstance' takes it. Written by hand, on the
    ritual of the function, which gives a copy of the handle that Python
    reads and then removes.

    Qt runs the function of the C++ object. A class of Python built on
    QPlatformVulkanInstance cannot write 'vkInstance' anew: Qt would never
    call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformvulkaninstance.html#vkInstance

    Returns
    -------

    Optional[int]
      The handle Qt gave back, the address of a 'struct VkInstance_T', as a
      number; None for VK_NULL_HANDLE, no instance.
    """
    import ctypes
    from ..occult import Rituals
    #  VkInstance QPlatformVulkanInstance::vkInstance() const
    address = self.uglySide.call(
        'ritual_ZNK23QPlatformVulkanInstance10vkInstanceEv')
    try:
      #  VkInstance is a dispatchable handle of Vulkan, the address of a
      #  'struct VkInstance_T', as wide as 'void *' on all three systems.
      return ctypes.c_void_p.from_address(address).value
    finally:
      Rituals.callFrom(
          'QtGui', 'ritual_drop_QPlatformVulkanInstance__VkInstance',
          address)
