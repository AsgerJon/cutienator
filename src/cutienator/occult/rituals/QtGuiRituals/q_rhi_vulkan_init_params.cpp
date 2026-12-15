//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiVulkanInitParams, a struct: what a program makes a QRhi with that
//  draws by Vulkan. Qt declares it in 'rhi/qrhi_platform.h', which
//  'rhi/qrhi.h' brings in, and takes its objects in 'QRhi::create'. Each
//  data member is read and written by rituals of its own. It has two static
//  functions. The dev tooling writes no ritual file for a class of that
//  folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtCore/qbytearraylist.h>
#include <QtGui/qvulkaninstance.h>
#include <QtGui/qwindow.h>

//  QRhiVulkanInitParams::QRhiVulkanInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanInitParams *ritual_cute_rhi_vulkan_init_params_new() {
  return new QRhiVulkanInitParams();
}

//  QRhiVulkanInitParams::QRhiVulkanInitParams(const QRhiVulkanInitParams
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanInitParams *ritual_cute_rhi_vulkan_init_params_copy(
    const QRhiVulkanInitParams *other) {
  return new QRhiVulkanInitParams(*other);
}

//  QRhiVulkanInitParams::~QRhiVulkanInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_init_params_drop(QRhiVulkanInitParams *self) {
  delete self;
}

//  reads the data member QVulkanInstance *QRhiVulkanInitParams::inst
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_cute_rhi_vulkan_init_params_inst(
    const QRhiVulkanInitParams *self) {
  return self->inst;
}

//  writes the data member QVulkanInstance *QRhiVulkanInitParams::inst
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_init_params_set_inst(
    QRhiVulkanInitParams *self,
    QVulkanInstance *value) {
  self->inst = value;
}

//  reads the data member QWindow *QRhiVulkanInitParams::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_rhi_vulkan_init_params_window(
    const QRhiVulkanInitParams *self) {
  return self->window;
}

//  writes the data member QWindow *QRhiVulkanInitParams::window
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_init_params_set_window(
    QRhiVulkanInitParams *self,
    QWindow *value) {
  self->window = value;
}

//  gives where the data member QByteArrayList
//      QRhiVulkanInitParams::deviceExtensions is
extern "C" Q_DECL_EXPORT
QByteArrayList *ritual_cute_rhi_vulkan_init_params_device_extensions(
    QRhiVulkanInitParams *self) {
  return &self->deviceExtensions;
}

//  writes the data member QByteArrayList
//      QRhiVulkanInitParams::deviceExtensions
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_init_params_set_device_extensions(
    QRhiVulkanInitParams *self,
    const QByteArrayList *value) {
  self->deviceExtensions = *value;
}

//  static QByteArrayList QRhiVulkanInitParams::preferredInstanceExtensions()
extern "C" Q_DECL_EXPORT
QByteArrayList *
ritual_cute_rhi_vulkan_init_params_preferred_instance_extensions() {
  return new QByteArrayList(
      QRhiVulkanInitParams::preferredInstanceExtensions());
}

//  static QByteArrayList
//      QRhiVulkanInitParams::preferredExtensionsForImportedDevice()
extern "C" Q_DECL_EXPORT
QByteArrayList *
ritual_cute_rhi_vulkan_init_params_preferred_imported_extensions() {
  return new QByteArrayList(
      QRhiVulkanInitParams::preferredExtensionsForImportedDevice());
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
