"""
QVulkanFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QVulkanFunctions in
#  'QtGui/qvulkanfunctions.h', which a tool of Qt's writes as Qt is built.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import MetaCute
from ._vulkan_calls import VulkanCalls

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None for no handle or text.
NoneType = type(None)


class QVulkanFunctions(VulkanCalls, metaclass=MetaCute):
  """
  The cute side of Qt's QVulkanFunctions: the functions of Vulkan that ask
  an instance and its graphics cards, and the one that makes a device.
  'QVulkanInstance.functions()' gives it once 'create' has succeeded:

    functions = instance.functions()
    count = ctypes.c_uint32()
    functions.vkEnumeratePhysicalDevices(instance.vkInstance(), count, None)
    cards = (ctypes.c_void_p * count.value)()
    functions.vkEnumeratePhysicalDevices(instance.vkInstance(), count, cards)

  An eldritch class: a program cannot make one, and Qt hands them out.

  What exists
  -----------

  All 26 functions Qt declares in it:

  - Vulkan 1.0, 14 functions. 'vkEnumeratePhysicalDevices',
    'vkGetDeviceProcAddr', 'vkGetPhysicalDeviceProperties',
    'vkGetPhysicalDeviceQueueFamilyProperties',
    'vkGetPhysicalDeviceMemoryProperties', 'vkGetPhysicalDeviceFeatures',
    'vkGetPhysicalDeviceFormatProperties',
    'vkGetPhysicalDeviceImageFormatProperties', 'vkCreateDevice',
    'vkEnumerateInstanceLayerProperties',
    'vkEnumerateInstanceExtensionProperties',
    'vkEnumerateDeviceLayerProperties',
    'vkEnumerateDeviceExtensionProperties',
    'vkGetPhysicalDeviceSparseImageFormatProperties'.
  - Vulkan 1.1, 11 functions. 'vkGetPhysicalDeviceFeatures2',
    'vkGetPhysicalDeviceProperties2', 'vkGetPhysicalDeviceFormatProperties2',
    'vkGetPhysicalDeviceImageFormatProperties2',
    'vkGetPhysicalDeviceQueueFamilyProperties2',
    'vkGetPhysicalDeviceMemoryProperties2',
    'vkGetPhysicalDeviceSparseImageFormatProperties2',
    'vkGetPhysicalDeviceExternalBufferProperties',
    'vkGetPhysicalDeviceExternalSemaphoreProperties',
    'vkGetPhysicalDeviceExternalFenceProperties',
    'vkEnumeratePhysicalDeviceGroups'.
  - Vulkan 1.3, 1 function. 'vkGetPhysicalDeviceToolProperties'.

  What to expect
  --------------

  - It goes with its QVulkanInstance, which it holds. After 'destroy' of
    that, or another 'create', every call raises 'RuntimeError', and
    'functions()' gives the one there is now.
  - A handle of Vulkan is its whole number, 0 for 'VK_NULL_HANDLE'. A
    VkResult is its number, 0 for 'VK_SUCCESS', and nothing is raised for one
    that tells of a failure.
  - A single handle or number that Vulkan gives through an address comes back
    beside the result: 'result, device = functions.vkCreateDevice(card, info,
    None)'.
  - cutienator has no class for a struct of Vulkan. One is memory: a
    structure of 'ctypes' a program declares as Vulkan does, or bytes, or an
    address as an int. A struct or an array Vulkan writes goes into memory
    the program hands over, as a structure of 'ctypes' or a bytearray.
  - What Vulkan does not look at is looked at first. 'ValueError' is raised
    for a handle of 0, for None in the place of memory that is wanted, and
    for a memory that is too short. What lies at an address given as an int,
    what a struct holds and whether a handle is still good cannot be known: a
    wrong one ends the program, as in C++.
  - A function the driver has not, as it came with a later version of Vulkan,
    raises 'NotImplementedError'. So does one the Qt of this machine was
    built without.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanFunctions'
  #  A program may use a QVulkanFunctions and may not make one: an instance
  #  has its own. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findVulkan(self, name: str) -> Optional[int]:
    """Gives the address of the function of a name, as
    'QVulkanInstance.getInstanceProcAddr' finds it, which is how Qt found
    each of these; None where there is none."""
    return self.__held_inside__.getInstanceProcAddr(name)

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

  @overload(int, object, object)
  def vkEnumeratePhysicalDevices(
      self,
      instance: int,
      pPhysicalDeviceCount: object,
      pPhysicalDevices: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkEnumeratePhysicalDevices(VkInstance instance,
    uint32_t *pPhysicalDeviceCount, VkPhysicalDevice *pPhysicalDevices)'.

    Vulkan's own words: the page 'vkEnumeratePhysicalDevices.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    instance : int
      The handle of a VkInstance, as its number.

    pPhysicalDeviceCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pPhysicalDevices' is given, Vulkan reads here first how many fit
      there.

    pPhysicalDevices : object
      Memory Vulkan writes: as many VkPhysicalDevice in a row as
      'pPhysicalDeviceCount' says, as an array of 'ctypes.c_void_p', or its
      address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEnumeratePhysicalDevices(VkInstance instance, uint32_t
    #      *pPhysicalDeviceCount, VkPhysicalDevice *pPhysicalDevices)
    self._checkCall('vkEnumeratePhysicalDevices', instance=instance)
    pPhysicalDeviceCount = self._writeTo(
        'pPhysicalDeviceCount', pPhysicalDeviceCount, ctypes.c_uint32)
    pPhysicalDevices = self._writeTo(
        'pPhysicalDevices', pPhysicalDevices, ctypes.c_void_p,
        self._countAt(pPhysicalDeviceCount, pPhysicalDevices), True)
    return self.uglySide.call(
        'ritual_cute_vkEnumeratePhysicalDevices',
        instance, pPhysicalDeviceCount[0], pPhysicalDevices[0],
    )

  @overload(int, str)
  def vkGetDeviceProcAddr(self, device: int, pName: str) -> Optional[int]:
    """
    Calls Qt's 'PFN_vkVoidFunction
    QVulkanFunctions::vkGetDeviceProcAddr(VkDevice device, const char
    *pName)'.

    Vulkan's own words: the page 'vkGetDeviceProcAddr.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pName : str
      The name, as 'vkCmdDraw'.

    Returns
    -------

    Optional[int]
      The address of the function; None where there is none.
    """
    #  PFN_vkVoidFunction vkGetDeviceProcAddr(VkDevice device, const char
    #      *pName)
    self._checkCall('vkGetDeviceProcAddr', device=device)
    pName = self._encodeName(pName)
    return self.uglySide.call(
        'ritual_cute_vkGetDeviceProcAddr',
        device, pName,
    )

  @overload(int, object)
  def vkGetPhysicalDeviceProperties(
      self,
      physicalDevice: int,
      pProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceProperties(VkPhysicalDevice
    physicalDevice, VkPhysicalDeviceProperties *pProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pProperties : object
      Memory Vulkan writes: a VkPhysicalDeviceProperties, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceProperties(VkPhysicalDevice physicalDevice,
    #      VkPhysicalDeviceProperties *pProperties)
    self._checkCall(
        'vkGetPhysicalDeviceProperties', physicalDevice=physicalDevice)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkPhysicalDeviceProperties')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceProperties',
        physicalDevice, pProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceQueueFamilyProperties(
      self,
      physicalDevice: int,
      pQueueFamilyPropertyCount: object,
      pQueueFamilyProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceQueueFamilyProperties(
    VkPhysicalDevice physicalDevice, uint32_t *pQueueFamilyPropertyCount,
    VkQueueFamilyProperties *pQueueFamilyProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceQueueFamilyProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pQueueFamilyPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pQueueFamilyProperties' is given, Vulkan reads here first how many fit
      there.

    pQueueFamilyProperties : object
      Memory Vulkan writes: as many VkQueueFamilyProperties in a row as
      'pQueueFamilyPropertyCount' says, as an array of 'ctypes' or a
      bytearray, or its address as an int. None asks only how many there are.
    """
    #  void vkGetPhysicalDeviceQueueFamilyProperties(VkPhysicalDevice
    #      physicalDevice, uint32_t *pQueueFamilyPropertyCount,
    #      VkQueueFamilyProperties *pQueueFamilyProperties)
    self._checkCall(
        'vkGetPhysicalDeviceQueueFamilyProperties',
        physicalDevice=physicalDevice)
    pQueueFamilyPropertyCount = self._writeTo(
        'pQueueFamilyPropertyCount', pQueueFamilyPropertyCount,
        ctypes.c_uint32)
    pQueueFamilyProperties = self._writeTo(
        'pQueueFamilyProperties', pQueueFamilyProperties,
        'VkQueueFamilyProperties',
        self._countAt(pQueueFamilyPropertyCount, pQueueFamilyProperties),
        True)
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceQueueFamilyProperties',
        physicalDevice, pQueueFamilyPropertyCount[0],
        pQueueFamilyProperties[0],
    )

  @overload(int, object)
  def vkGetPhysicalDeviceMemoryProperties(
      self,
      physicalDevice: int,
      pMemoryProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceMemoryProperties(VkPhysicalDevice
    physicalDevice, VkPhysicalDeviceMemoryProperties *pMemoryProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceMemoryProperties.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pMemoryProperties : object
      Memory Vulkan writes: a VkPhysicalDeviceMemoryProperties, as a
      structure of 'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceMemoryProperties(VkPhysicalDevice
    #      physicalDevice, VkPhysicalDeviceMemoryProperties
    #      *pMemoryProperties)
    self._checkCall(
        'vkGetPhysicalDeviceMemoryProperties', physicalDevice=physicalDevice)
    pMemoryProperties = self._writeTo(
        'pMemoryProperties', pMemoryProperties,
        'VkPhysicalDeviceMemoryProperties')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceMemoryProperties',
        physicalDevice, pMemoryProperties[0],
    )

  @overload(int, object)
  def vkGetPhysicalDeviceFeatures(
      self,
      physicalDevice: int,
      pFeatures: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceFeatures(VkPhysicalDevice
    physicalDevice, VkPhysicalDeviceFeatures *pFeatures)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceFeatures.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pFeatures : object
      Memory Vulkan writes: a VkPhysicalDeviceFeatures, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceFeatures(VkPhysicalDevice physicalDevice,
    #      VkPhysicalDeviceFeatures *pFeatures)
    self._checkCall(
        'vkGetPhysicalDeviceFeatures', physicalDevice=physicalDevice)
    pFeatures = self._writeTo(
        'pFeatures', pFeatures, 'VkPhysicalDeviceFeatures')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceFeatures',
        physicalDevice, pFeatures[0],
    )

  @overload(int, int, object)
  def vkGetPhysicalDeviceFormatProperties(
      self,
      physicalDevice: int,
      format: int,
      pFormatProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceFormatProperties(VkPhysicalDevice
    physicalDevice, VkFormat format, VkFormatProperties *pFormatProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceFormatProperties.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    format : int
      The number of a VkFormat of Vulkan.

    pFormatProperties : object
      Memory Vulkan writes: a VkFormatProperties, as a structure of 'ctypes'
      or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceFormatProperties(VkPhysicalDevice
    #      physicalDevice, VkFormat format, VkFormatProperties
    #      *pFormatProperties)
    self._checkCall(
        'vkGetPhysicalDeviceFormatProperties', physicalDevice=physicalDevice)
    pFormatProperties = self._writeTo(
        'pFormatProperties', pFormatProperties, 'VkFormatProperties')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceFormatProperties',
        physicalDevice, format, pFormatProperties[0],
    )

  @overload(int, int, int, int, int, int, object)
  def vkGetPhysicalDeviceImageFormatProperties(
      self,
      physicalDevice: int,
      format: int,
      type: int,
      tiling: int,
      usage: int,
      flags: int,
      pImageFormatProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkGetPhysicalDeviceImageFormatProperties(
    VkPhysicalDevice physicalDevice, VkFormat format, VkImageType type,
    VkImageTiling tiling, VkImageUsageFlags usage, VkImageCreateFlags flags,
    VkImageFormatProperties *pImageFormatProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceImageFormatProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    format : int
      The number of a VkFormat of Vulkan.

    type : int
      The number of a VkImageType of Vulkan.

    tiling : int
      The number of a VkImageTiling of Vulkan.

    usage : int
      The bits of VkImageUsageFlags, as one whole number.

    flags : int
      The bits of VkImageCreateFlags, as one whole number.

    pImageFormatProperties : object
      Memory Vulkan writes: a VkImageFormatProperties, as a structure of
      'ctypes' or a bytearray, or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetPhysicalDeviceImageFormatProperties(VkPhysicalDevice
    #      physicalDevice, VkFormat format, VkImageType type, VkImageTiling
    #      tiling, VkImageUsageFlags usage, VkImageCreateFlags flags,
    #      VkImageFormatProperties *pImageFormatProperties)
    self._checkCall(
        'vkGetPhysicalDeviceImageFormatProperties',
        physicalDevice=physicalDevice)
    pImageFormatProperties = self._writeTo(
        'pImageFormatProperties', pImageFormatProperties,
        'VkImageFormatProperties')
    return self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceImageFormatProperties',
        physicalDevice, format, type, tiling, usage, flags,
        pImageFormatProperties[0],
    )

  @overload(int, object, object)
  def vkCreateDevice(
      self,
      physicalDevice: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanFunctions::vkCreateDevice(VkPhysicalDevice
    physicalDevice, const VkDeviceCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkDevice *pDevice)'.

    Vulkan's own words: the page 'vkCreateDevice.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkDeviceCreateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkDevice, as
      its number, 0 where there is none.
    """
    #  VkResult vkCreateDevice(VkPhysicalDevice physicalDevice, const
    #      VkDeviceCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkDevice *pDevice)
    self._checkCall('vkCreateDevice', physicalDevice=physicalDevice)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkDeviceCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pDevice = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateDevice',
        physicalDevice, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pDevice),
    )
    return result, pDevice.value

  @overload(object, object)
  def vkEnumerateInstanceLayerProperties(
      self,
      pPropertyCount: object,
      pProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkEnumerateInstanceLayerProperties(uint32_t
    *pPropertyCount, VkLayerProperties *pProperties)'.

    Vulkan's own words: the page 'vkEnumerateInstanceLayerProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    pPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pProperties' is given, Vulkan reads here first how many fit there.

    pProperties : object
      Memory Vulkan writes: as many VkLayerProperties in a row as
      'pPropertyCount' says, as an array of 'ctypes' or a bytearray, or its
      address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEnumerateInstanceLayerProperties(uint32_t *pPropertyCount,
    #      VkLayerProperties *pProperties)
    self._checkCall('vkEnumerateInstanceLayerProperties')
    pPropertyCount = self._writeTo(
        'pPropertyCount', pPropertyCount, ctypes.c_uint32)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkLayerProperties',
        self._countAt(pPropertyCount, pProperties), True)
    return self.uglySide.call(
        'ritual_cute_vkEnumerateInstanceLayerProperties',
        pPropertyCount[0], pProperties[0],
    )

  @overload(str, object, object)
  @overload(NoneType, object, object)
  def vkEnumerateInstanceExtensionProperties(
      self,
      pLayerName: Optional[str],
      pPropertyCount: object,
      pProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkEnumerateInstanceExtensionProperties(const char
    *pLayerName, uint32_t *pPropertyCount, VkExtensionProperties
    *pProperties)'.

    Vulkan's own words: the page
    'vkEnumerateInstanceExtensionProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    pLayerName : Optional[str]
      The name; None for none.

    pPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pProperties' is given, Vulkan reads here first how many fit there.

    pProperties : object
      Memory Vulkan writes: as many VkExtensionProperties in a row as
      'pPropertyCount' says, as an array of 'ctypes' or a bytearray, or its
      address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEnumerateInstanceExtensionProperties(const char
    #      *pLayerName, uint32_t *pPropertyCount, VkExtensionProperties
    #      *pProperties)
    self._checkCall('vkEnumerateInstanceExtensionProperties')
    if pLayerName is not None:
      pLayerName = self._encodeName(pLayerName)
    pPropertyCount = self._writeTo(
        'pPropertyCount', pPropertyCount, ctypes.c_uint32)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkExtensionProperties',
        self._countAt(pPropertyCount, pProperties), True)
    return self.uglySide.call(
        'ritual_cute_vkEnumerateInstanceExtensionProperties',
        pLayerName, pPropertyCount[0], pProperties[0],
    )

  @overload(int, object, object)
  def vkEnumerateDeviceLayerProperties(
      self,
      physicalDevice: int,
      pPropertyCount: object,
      pProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkEnumerateDeviceLayerProperties(VkPhysicalDevice
    physicalDevice, uint32_t *pPropertyCount, VkLayerProperties
    *pProperties)'.

    Vulkan's own words: the page 'vkEnumerateDeviceLayerProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pProperties' is given, Vulkan reads here first how many fit there.

    pProperties : object
      Memory Vulkan writes: as many VkLayerProperties in a row as
      'pPropertyCount' says, as an array of 'ctypes' or a bytearray, or its
      address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEnumerateDeviceLayerProperties(VkPhysicalDevice
    #      physicalDevice, uint32_t *pPropertyCount, VkLayerProperties
    #      *pProperties)
    self._checkCall(
        'vkEnumerateDeviceLayerProperties', physicalDevice=physicalDevice)
    pPropertyCount = self._writeTo(
        'pPropertyCount', pPropertyCount, ctypes.c_uint32)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkLayerProperties',
        self._countAt(pPropertyCount, pProperties), True)
    return self.uglySide.call(
        'ritual_cute_vkEnumerateDeviceLayerProperties',
        physicalDevice, pPropertyCount[0], pProperties[0],
    )

  @overload(int, str, object, object)
  @overload(int, NoneType, object, object)
  def vkEnumerateDeviceExtensionProperties(
      self,
      physicalDevice: int,
      pLayerName: Optional[str],
      pPropertyCount: object,
      pProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkEnumerateDeviceExtensionProperties(VkPhysicalDevice
    physicalDevice, const char *pLayerName, uint32_t *pPropertyCount,
    VkExtensionProperties *pProperties)'.

    Vulkan's own words: the page 'vkEnumerateDeviceExtensionProperties.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pLayerName : Optional[str]
      The name; None for none.

    pPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pProperties' is given, Vulkan reads here first how many fit there.

    pProperties : object
      Memory Vulkan writes: as many VkExtensionProperties in a row as
      'pPropertyCount' says, as an array of 'ctypes' or a bytearray, or its
      address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEnumerateDeviceExtensionProperties(VkPhysicalDevice
    #      physicalDevice, const char *pLayerName, uint32_t *pPropertyCount,
    #      VkExtensionProperties *pProperties)
    self._checkCall(
        'vkEnumerateDeviceExtensionProperties',
        physicalDevice=physicalDevice)
    if pLayerName is not None:
      pLayerName = self._encodeName(pLayerName)
    pPropertyCount = self._writeTo(
        'pPropertyCount', pPropertyCount, ctypes.c_uint32)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkExtensionProperties',
        self._countAt(pPropertyCount, pProperties), True)
    return self.uglySide.call(
        'ritual_cute_vkEnumerateDeviceExtensionProperties',
        physicalDevice, pLayerName, pPropertyCount[0], pProperties[0],
    )

  @overload(int, int, int, int, int, int, object, object)
  def vkGetPhysicalDeviceSparseImageFormatProperties(
      self,
      physicalDevice: int,
      format: int,
      type: int,
      samples: int,
      usage: int,
      tiling: int,
      pPropertyCount: object,
      pProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceSparseImageFormatProperties(
    VkPhysicalDevice physicalDevice, VkFormat format, VkImageType type,
    VkSampleCountFlagBits samples, VkImageUsageFlags usage, VkImageTiling
    tiling, uint32_t *pPropertyCount, VkSparseImageFormatProperties
    *pProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceSparseImageFormatProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    format : int
      The number of a VkFormat of Vulkan.

    type : int
      The number of a VkImageType of Vulkan.

    samples : int
      The number of a VkSampleCountFlagBits of Vulkan.

    usage : int
      The bits of VkImageUsageFlags, as one whole number.

    tiling : int
      The number of a VkImageTiling of Vulkan.

    pPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pProperties' is given, Vulkan reads here first how many fit there.

    pProperties : object
      Memory Vulkan writes: as many VkSparseImageFormatProperties in a row as
      'pPropertyCount' says, as an array of 'ctypes' or a bytearray, or its
      address as an int. None asks only how many there are.
    """
    #  void vkGetPhysicalDeviceSparseImageFormatProperties(VkPhysicalDevice
    #      physicalDevice, VkFormat format, VkImageType type,
    #      VkSampleCountFlagBits samples, VkImageUsageFlags usage,
    #      VkImageTiling tiling, uint32_t *pPropertyCount,
    #      VkSparseImageFormatProperties *pProperties)
    self._checkCall(
        'vkGetPhysicalDeviceSparseImageFormatProperties',
        physicalDevice=physicalDevice)
    pPropertyCount = self._writeTo(
        'pPropertyCount', pPropertyCount, ctypes.c_uint32)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkSparseImageFormatProperties',
        self._countAt(pPropertyCount, pProperties), True)
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceSparseImageFormatProperties',
        physicalDevice, format, type, samples, usage, tiling,
        pPropertyCount[0], pProperties[0],
    )

  @overload(int, object)
  def vkGetPhysicalDeviceFeatures2(
      self,
      physicalDevice: int,
      pFeatures: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceFeatures2(VkPhysicalDevice
    physicalDevice, VkPhysicalDeviceFeatures2 *pFeatures)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceFeatures2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pFeatures : object
      Memory Vulkan writes: a VkPhysicalDeviceFeatures2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceFeatures2(VkPhysicalDevice physicalDevice,
    #      VkPhysicalDeviceFeatures2 *pFeatures)
    self._checkCall(
        'vkGetPhysicalDeviceFeatures2', physicalDevice=physicalDevice)
    pFeatures = self._writeTo(
        'pFeatures', pFeatures, 'VkPhysicalDeviceFeatures2')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceFeatures2',
        physicalDevice, pFeatures[0],
    )

  @overload(int, object)
  def vkGetPhysicalDeviceProperties2(
      self,
      physicalDevice: int,
      pProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceProperties2(VkPhysicalDevice
    physicalDevice, VkPhysicalDeviceProperties2 *pProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceProperties2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pProperties : object
      Memory Vulkan writes: a VkPhysicalDeviceProperties2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceProperties2(VkPhysicalDevice physicalDevice,
    #      VkPhysicalDeviceProperties2 *pProperties)
    self._checkCall(
        'vkGetPhysicalDeviceProperties2', physicalDevice=physicalDevice)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkPhysicalDeviceProperties2')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceProperties2',
        physicalDevice, pProperties[0],
    )

  @overload(int, int, object)
  def vkGetPhysicalDeviceFormatProperties2(
      self,
      physicalDevice: int,
      format: int,
      pFormatProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceFormatProperties2(VkPhysicalDevice
    physicalDevice, VkFormat format, VkFormatProperties2
    *pFormatProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceFormatProperties2.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    format : int
      The number of a VkFormat of Vulkan.

    pFormatProperties : object
      Memory Vulkan writes: a VkFormatProperties2, as a structure of 'ctypes'
      or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceFormatProperties2(VkPhysicalDevice
    #      physicalDevice, VkFormat format, VkFormatProperties2
    #      *pFormatProperties)
    self._checkCall(
        'vkGetPhysicalDeviceFormatProperties2',
        physicalDevice=physicalDevice)
    pFormatProperties = self._writeTo(
        'pFormatProperties', pFormatProperties, 'VkFormatProperties2')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceFormatProperties2',
        physicalDevice, format, pFormatProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceImageFormatProperties2(
      self,
      physicalDevice: int,
      pImageFormatInfo: object,
      pImageFormatProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkGetPhysicalDeviceImageFormatProperties2(
    VkPhysicalDevice physicalDevice, const VkPhysicalDeviceImageFormatInfo2
    *pImageFormatInfo, VkImageFormatProperties2 *pImageFormatProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceImageFormatProperties2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pImageFormatInfo : object
      Memory Vulkan reads: a VkPhysicalDeviceImageFormatInfo2, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pImageFormatProperties : object
      Memory Vulkan writes: a VkImageFormatProperties2, as a structure of
      'ctypes' or a bytearray, or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetPhysicalDeviceImageFormatProperties2(VkPhysicalDevice
    #      physicalDevice, const VkPhysicalDeviceImageFormatInfo2
    #      *pImageFormatInfo, VkImageFormatProperties2
    #      *pImageFormatProperties)
    self._checkCall(
        'vkGetPhysicalDeviceImageFormatProperties2',
        physicalDevice=physicalDevice)
    pImageFormatInfo = self._readFrom(
        'pImageFormatInfo', pImageFormatInfo,
        'VkPhysicalDeviceImageFormatInfo2')
    pImageFormatProperties = self._writeTo(
        'pImageFormatProperties', pImageFormatProperties,
        'VkImageFormatProperties2')
    return self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceImageFormatProperties2',
        physicalDevice, pImageFormatInfo[0], pImageFormatProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceQueueFamilyProperties2(
      self,
      physicalDevice: int,
      pQueueFamilyPropertyCount: object,
      pQueueFamilyProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceQueueFamilyProperties2(
    VkPhysicalDevice physicalDevice, uint32_t *pQueueFamilyPropertyCount,
    VkQueueFamilyProperties2 *pQueueFamilyProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceQueueFamilyProperties2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pQueueFamilyPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pQueueFamilyProperties' is given, Vulkan reads here first how many fit
      there.

    pQueueFamilyProperties : object
      Memory Vulkan writes: as many VkQueueFamilyProperties2 in a row as
      'pQueueFamilyPropertyCount' says, as an array of 'ctypes' or a
      bytearray, or its address as an int. None asks only how many there are.
    """
    #  void vkGetPhysicalDeviceQueueFamilyProperties2(VkPhysicalDevice
    #      physicalDevice, uint32_t *pQueueFamilyPropertyCount,
    #      VkQueueFamilyProperties2 *pQueueFamilyProperties)
    self._checkCall(
        'vkGetPhysicalDeviceQueueFamilyProperties2',
        physicalDevice=physicalDevice)
    pQueueFamilyPropertyCount = self._writeTo(
        'pQueueFamilyPropertyCount', pQueueFamilyPropertyCount,
        ctypes.c_uint32)
    pQueueFamilyProperties = self._writeTo(
        'pQueueFamilyProperties', pQueueFamilyProperties,
        'VkQueueFamilyProperties2',
        self._countAt(pQueueFamilyPropertyCount, pQueueFamilyProperties),
        True)
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceQueueFamilyProperties2',
        physicalDevice, pQueueFamilyPropertyCount[0],
        pQueueFamilyProperties[0],
    )

  @overload(int, object)
  def vkGetPhysicalDeviceMemoryProperties2(
      self,
      physicalDevice: int,
      pMemoryProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceMemoryProperties2(VkPhysicalDevice
    physicalDevice, VkPhysicalDeviceMemoryProperties2 *pMemoryProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceMemoryProperties2.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pMemoryProperties : object
      Memory Vulkan writes: a VkPhysicalDeviceMemoryProperties2, as a
      structure of 'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceMemoryProperties2(VkPhysicalDevice
    #      physicalDevice, VkPhysicalDeviceMemoryProperties2
    #      *pMemoryProperties)
    self._checkCall(
        'vkGetPhysicalDeviceMemoryProperties2',
        physicalDevice=physicalDevice)
    pMemoryProperties = self._writeTo(
        'pMemoryProperties', pMemoryProperties,
        'VkPhysicalDeviceMemoryProperties2')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceMemoryProperties2',
        physicalDevice, pMemoryProperties[0],
    )

  @overload(int, object, object, object)
  def vkGetPhysicalDeviceSparseImageFormatProperties2(
      self,
      physicalDevice: int,
      pFormatInfo: object,
      pPropertyCount: object,
      pProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceSparseImageFormatProperties2(
    VkPhysicalDevice physicalDevice, const
    VkPhysicalDeviceSparseImageFormatInfo2 *pFormatInfo, uint32_t
    *pPropertyCount, VkSparseImageFormatProperties2 *pProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceSparseImageFormatProperties2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pFormatInfo : object
      Memory Vulkan reads: a VkPhysicalDeviceSparseImageFormatInfo2, as bytes
      or a structure of 'ctypes'; or its address as an int.

    pPropertyCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pProperties' is given, Vulkan reads here first how many fit there.

    pProperties : object
      Memory Vulkan writes: as many VkSparseImageFormatProperties2 in a row
      as 'pPropertyCount' says, as an array of 'ctypes' or a bytearray, or
      its address as an int. None asks only how many there are.
    """
    #  void vkGetPhysicalDeviceSparseImageFormatProperties2(VkPhysicalDevice
    #      physicalDevice, const VkPhysicalDeviceSparseImageFormatInfo2
    #      *pFormatInfo, uint32_t *pPropertyCount,
    #      VkSparseImageFormatProperties2 *pProperties)
    self._checkCall(
        'vkGetPhysicalDeviceSparseImageFormatProperties2',
        physicalDevice=physicalDevice)
    pFormatInfo = self._readFrom(
        'pFormatInfo', pFormatInfo, 'VkPhysicalDeviceSparseImageFormatInfo2')
    pPropertyCount = self._writeTo(
        'pPropertyCount', pPropertyCount, ctypes.c_uint32)
    pProperties = self._writeTo(
        'pProperties', pProperties, 'VkSparseImageFormatProperties2',
        self._countAt(pPropertyCount, pProperties), True)
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceSparseImageFormatProperties2',
        physicalDevice, pFormatInfo[0], pPropertyCount[0], pProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceExternalBufferProperties(
      self,
      physicalDevice: int,
      pExternalBufferInfo: object,
      pExternalBufferProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceExternalBufferProperties(
    VkPhysicalDevice physicalDevice, const VkPhysicalDeviceExternalBufferInfo
    *pExternalBufferInfo, VkExternalBufferProperties
    *pExternalBufferProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceExternalBufferProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pExternalBufferInfo : object
      Memory Vulkan reads: a VkPhysicalDeviceExternalBufferInfo, as bytes or
      a structure of 'ctypes'; or its address as an int.

    pExternalBufferProperties : object
      Memory Vulkan writes: a VkExternalBufferProperties, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceExternalBufferProperties(VkPhysicalDevice
    #      physicalDevice, const VkPhysicalDeviceExternalBufferInfo
    #      *pExternalBufferInfo, VkExternalBufferProperties
    #      *pExternalBufferProperties)
    self._checkCall(
        'vkGetPhysicalDeviceExternalBufferProperties',
        physicalDevice=physicalDevice)
    pExternalBufferInfo = self._readFrom(
        'pExternalBufferInfo', pExternalBufferInfo,
        'VkPhysicalDeviceExternalBufferInfo')
    pExternalBufferProperties = self._writeTo(
        'pExternalBufferProperties', pExternalBufferProperties,
        'VkExternalBufferProperties')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceExternalBufferProperties',
        physicalDevice, pExternalBufferInfo[0], pExternalBufferProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceExternalSemaphoreProperties(
      self,
      physicalDevice: int,
      pExternalSemaphoreInfo: object,
      pExternalSemaphoreProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceExternalSemaphoreProperties(
    VkPhysicalDevice physicalDevice, const
    VkPhysicalDeviceExternalSemaphoreInfo *pExternalSemaphoreInfo,
    VkExternalSemaphoreProperties *pExternalSemaphoreProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceExternalSemaphoreProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pExternalSemaphoreInfo : object
      Memory Vulkan reads: a VkPhysicalDeviceExternalSemaphoreInfo, as bytes
      or a structure of 'ctypes'; or its address as an int.

    pExternalSemaphoreProperties : object
      Memory Vulkan writes: a VkExternalSemaphoreProperties, as a structure
      of 'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceExternalSemaphoreProperties(VkPhysicalDevice
    #      physicalDevice, const VkPhysicalDeviceExternalSemaphoreInfo
    #      *pExternalSemaphoreInfo, VkExternalSemaphoreProperties
    #      *pExternalSemaphoreProperties)
    self._checkCall(
        'vkGetPhysicalDeviceExternalSemaphoreProperties',
        physicalDevice=physicalDevice)
    pExternalSemaphoreInfo = self._readFrom(
        'pExternalSemaphoreInfo', pExternalSemaphoreInfo,
        'VkPhysicalDeviceExternalSemaphoreInfo')
    pExternalSemaphoreProperties = self._writeTo(
        'pExternalSemaphoreProperties', pExternalSemaphoreProperties,
        'VkExternalSemaphoreProperties')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceExternalSemaphoreProperties',
        physicalDevice, pExternalSemaphoreInfo[0],
        pExternalSemaphoreProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceExternalFenceProperties(
      self,
      physicalDevice: int,
      pExternalFenceInfo: object,
      pExternalFenceProperties: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanFunctions::vkGetPhysicalDeviceExternalFenceProperties(
    VkPhysicalDevice physicalDevice, const VkPhysicalDeviceExternalFenceInfo
    *pExternalFenceInfo, VkExternalFenceProperties
    *pExternalFenceProperties)'.

    Vulkan's own words: the page
    'vkGetPhysicalDeviceExternalFenceProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pExternalFenceInfo : object
      Memory Vulkan reads: a VkPhysicalDeviceExternalFenceInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pExternalFenceProperties : object
      Memory Vulkan writes: a VkExternalFenceProperties, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetPhysicalDeviceExternalFenceProperties(VkPhysicalDevice
    #      physicalDevice, const VkPhysicalDeviceExternalFenceInfo
    #      *pExternalFenceInfo, VkExternalFenceProperties
    #      *pExternalFenceProperties)
    self._checkCall(
        'vkGetPhysicalDeviceExternalFenceProperties',
        physicalDevice=physicalDevice)
    pExternalFenceInfo = self._readFrom(
        'pExternalFenceInfo', pExternalFenceInfo,
        'VkPhysicalDeviceExternalFenceInfo')
    pExternalFenceProperties = self._writeTo(
        'pExternalFenceProperties', pExternalFenceProperties,
        'VkExternalFenceProperties')
    self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceExternalFenceProperties',
        physicalDevice, pExternalFenceInfo[0], pExternalFenceProperties[0],
    )

  @overload(int, object, object)
  def vkEnumeratePhysicalDeviceGroups(
      self,
      instance: int,
      pPhysicalDeviceGroupCount: object,
      pPhysicalDeviceGroupProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkEnumeratePhysicalDeviceGroups(VkInstance instance,
    uint32_t *pPhysicalDeviceGroupCount, VkPhysicalDeviceGroupProperties
    *pPhysicalDeviceGroupProperties)'.

    Vulkan's own words: the page 'vkEnumeratePhysicalDeviceGroups.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    instance : int
      The handle of a VkInstance, as its number.

    pPhysicalDeviceGroupCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pPhysicalDeviceGroupProperties' is given, Vulkan reads here first how
      many fit there.

    pPhysicalDeviceGroupProperties : object
      Memory Vulkan writes: as many VkPhysicalDeviceGroupProperties in a row
      as 'pPhysicalDeviceGroupCount' says, as an array of 'ctypes' or a
      bytearray, or its address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEnumeratePhysicalDeviceGroups(VkInstance instance, uint32_t
    #      *pPhysicalDeviceGroupCount, VkPhysicalDeviceGroupProperties
    #      *pPhysicalDeviceGroupProperties)
    self._checkCall('vkEnumeratePhysicalDeviceGroups', instance=instance)
    pPhysicalDeviceGroupCount = self._writeTo(
        'pPhysicalDeviceGroupCount', pPhysicalDeviceGroupCount,
        ctypes.c_uint32)
    count = self._countAt(
        pPhysicalDeviceGroupCount, pPhysicalDeviceGroupProperties)
    pPhysicalDeviceGroupProperties = self._writeTo(
        'pPhysicalDeviceGroupProperties', pPhysicalDeviceGroupProperties,
        'VkPhysicalDeviceGroupProperties', count, True)
    return self.uglySide.call(
        'ritual_cute_vkEnumeratePhysicalDeviceGroups',
        instance, pPhysicalDeviceGroupCount[0],
        pPhysicalDeviceGroupProperties[0],
    )

  @overload(int, object, object)
  def vkGetPhysicalDeviceToolProperties(
      self,
      physicalDevice: int,
      pToolCount: object,
      pToolProperties: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanFunctions::vkGetPhysicalDeviceToolProperties(VkPhysicalDevice
    physicalDevice, uint32_t *pToolCount, VkPhysicalDeviceToolProperties
    *pToolProperties)'.

    Vulkan's own words: the page 'vkGetPhysicalDeviceToolProperties.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    physicalDevice : int
      The handle of a VkPhysicalDevice, as its number.

    pToolCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pToolProperties' is given, Vulkan reads here first how many fit there.

    pToolProperties : object
      Memory Vulkan writes: as many VkPhysicalDeviceToolProperties in a row
      as 'pToolCount' says, as an array of 'ctypes' or a bytearray, or its
      address as an int. None asks only how many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetPhysicalDeviceToolProperties(VkPhysicalDevice
    #      physicalDevice, uint32_t *pToolCount,
    #      VkPhysicalDeviceToolProperties *pToolProperties)
    self._checkCall(
        'vkGetPhysicalDeviceToolProperties', physicalDevice=physicalDevice)
    pToolCount = self._writeTo('pToolCount', pToolCount, ctypes.c_uint32)
    pToolProperties = self._writeTo(
        'pToolProperties', pToolProperties,
        'VkPhysicalDeviceToolProperties',
        self._countAt(pToolCount, pToolProperties), True)
    return self.uglySide.call(
        'ritual_cute_vkGetPhysicalDeviceToolProperties',
        physicalDevice, pToolCount[0], pToolProperties[0],
    )
