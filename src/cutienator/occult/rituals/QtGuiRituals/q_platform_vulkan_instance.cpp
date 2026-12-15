//  Apache-2.0 license
//  Copyright (c) 2026 Asger Jon Vistisen
//  Written by hand on 2026-12-15, whole: the rituals of
//  QPlatformVulkanInstance, what Qt's platform has behind a QVulkanInstance.
//  An eldritch class: a program cannot make one, and
//  'QVulkanInstance.handle()' gives one. See bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(vulkan)
#if __has_include(<vulkan/vulkan.h>)
#include <QtGui/qpa/qplatformvulkaninstance.h>
#include <QtGui/qvulkaninstance.h>
#include <QtGui/qwindow.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qversionnumber.h>
#include <memory>

//  QVulkanInfoVector<QVulkanLayer> supportedLayers() const, a copy Python
//      reads and removes
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanLayer> *ritual_cute_platform_vulkan_layers(
    const QPlatformVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanLayer>(self->supportedLayers());
}

//  how many layers are in such a copy
extern "C" Q_DECL_EXPORT
long long ritual_cute_platform_vulkan_layer_count(
    const QVulkanInfoVector<QVulkanLayer> *layers) {
  return static_cast<long long>(layers->size());
}

//  a copy of one of them, for Python
extern "C" Q_DECL_EXPORT
QVulkanLayer *ritual_cute_platform_vulkan_layer_at(
    const QVulkanInfoVector<QVulkanLayer> *layers,
    long long index) {
  return new QVulkanLayer(layers->at(static_cast<qsizetype>(index)));
}

//  removes such a copy
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_drop_layers(
    QVulkanInfoVector<QVulkanLayer> *layers) {
  delete layers;
}

//  QVulkanInfoVector<QVulkanExtension> supportedExtensions() const, a copy
//      Python reads and removes
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanExtension> *ritual_cute_platform_vulkan_extensions(
    const QPlatformVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanExtension>(
      self->supportedExtensions());
}

//  how many extensions are in such a copy
extern "C" Q_DECL_EXPORT
long long ritual_cute_platform_vulkan_extension_count(
    const QVulkanInfoVector<QVulkanExtension> *extensions) {
  return static_cast<long long>(extensions->size());
}

//  a copy of one of them, for Python
extern "C" Q_DECL_EXPORT
QVulkanExtension *ritual_cute_platform_vulkan_extension_at(
    const QVulkanInfoVector<QVulkanExtension> *extensions,
    long long index) {
  return new QVulkanExtension(
      extensions->at(static_cast<qsizetype>(index)));
}

//  removes such a copy
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_drop_extensions(
    QVulkanInfoVector<QVulkanExtension> *extensions) {
  delete extensions;
}

//  QVersionNumber supportedApiVersion() const, a copy for Python
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_cute_platform_vulkan_supported_api_version(
    const QPlatformVulkanInstance *self) {
  return new QVersionNumber(self->supportedApiVersion());
}

//  void createOrAdoptInstance()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_create_or_adopt(
    QPlatformVulkanInstance *self) {
  self->createOrAdoptInstance();
}

//  bool isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_vulkan_is_valid(
    const QPlatformVulkanInstance *self) {
  return self->isValid();
}

//  VkResult errorCode() const, as its number
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_vulkan_error_code(
    const QPlatformVulkanInstance *self) {
  return static_cast<int>(self->errorCode());
}

//  VkInstance vkInstance() const, as its whole number
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_platform_vulkan_vk_instance(
    const QPlatformVulkanInstance *self) {
  return static_cast<unsigned long long>(
      reinterpret_cast<quintptr>(self->vkInstance()));
}

//  QByteArrayList enabledLayers() const, a copy for Python
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_cute_platform_vulkan_enabled_layers(
    const QPlatformVulkanInstance *self) {
  return new QList<QByteArray>(self->enabledLayers());
}

//  QByteArrayList enabledExtensions() const, a copy for Python
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_cute_platform_vulkan_enabled_extensions(
    const QPlatformVulkanInstance *self) {
  return new QList<QByteArray>(self->enabledExtensions());
}

//  PFN_vkVoidFunction getInstanceProcAddr(const char *name), the address of
//      the function; nothing where Qt found no library of Vulkan, as the
//      version null says: Qt would call the function it did not find
extern "C" Q_DECL_EXPORT
void *ritual_cute_platform_vulkan_proc_addr(
    QPlatformVulkanInstance *self,
    const char *name) {
  if (self->supportedApiVersion().isNull()) {
    return nullptr;
  }
  return reinterpret_cast<void *>(self->getInstanceProcAddr(name));
}

//  bool supportsPresent(VkPhysicalDevice physicalDevice, uint32_t
//      queueFamilyIndex, QWindow *window)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_vulkan_supports_present(
    QPlatformVulkanInstance *self,
    unsigned long long physicalDevice,
    unsigned int queueFamilyIndex,
    QWindow *window) {
  return self->supportsPresent(
      reinterpret_cast<VkPhysicalDevice>(
          static_cast<quintptr>(physicalDevice)),
      queueFamilyIndex,
      window);
}

//  void presentAboutToBeQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_present_about_to_be_queued(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->presentAboutToBeQueued(window);
}

//  void presentQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_present_queued(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->presentQueued(window);
}

//  void beginFrame(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_begin_frame(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->beginFrame(window);
}

//  void endFrame(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_end_frame(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->endFrame(window);
}

//  void setDebugFilters(const QList<QVulkanInstance::DebugFilter>
//      &filters), from the addresses of functions of C
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_set_debug_filters(
    QPlatformVulkanInstance *self,
    void *const *filters,
    long long count) {
  QList<QVulkanInstance::DebugFilter> taken;
  for (long long index = 0; index < count; ++index) {
    taken.append(reinterpret_cast<QVulkanInstance::DebugFilter>(
        filters[index]));
  }
  self->setDebugFilters(taken);
}

//  void setDebugUtilsFilters(const QList<QVulkanInstance::DebugUtilsFilter>
//      &filters): each a number Python knows its function by, called by the
//      one function of C and let go of by the other, once Qt has removed
//      the last copy
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_set_debug_utils_filters(
    QPlatformVulkanInstance *self,
    void *const *helds,
    long long count,
    bool (*call)(void *, int, int, const void *),
    void (*drop)(void *)) {
  QList<QVulkanInstance::DebugUtilsFilter> taken;
  for (long long index = 0; index < count; ++index) {
    const std::shared_ptr<void> kept(helds[index], drop);
    taken.append([kept, call](
        QVulkanInstance::DebugMessageSeverityFlags severity,
        QVulkanInstance::DebugMessageTypeFlags type,
        const void *message) {
      return call(
          kept.get(), severity.toInt(), type.toInt(), message);
    });
  }
  self->setDebugUtilsFilters(taken);
}

#endif  // __has_include(<vulkan/vulkan.h>)
#endif  // QT_CONFIG(vulkan)
