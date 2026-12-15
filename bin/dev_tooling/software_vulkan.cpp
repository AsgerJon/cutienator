//  Lets Qt's platform 'offscreen' make a QVulkanInstance, so that a trial
//  of cutienator draws by Vulkan on a machine with no display. Qt's own
//  'offscreen' has no Vulkan: QPlatformIntegration says no for it, in the
//  function written anew here. A window gets a surface of Vulkan that shows
//  nothing (VK_EXT_headless_surface), so a swap chain works too.
//
//  Built and loaded by 'bin/software_vulkan.py', for the program that script
//  starts and no other. It is no part of cutienator: no package and no
//  target file has it. It reads headers Qt keeps for its platforms, as
//  Qt's own platform 'xcb' does in 'qxcbvulkaninstance.cpp', its model.
#include <QtCore/qhash.h>
#include <QtCore/qobject.h>
#include <QtGui/private/qbasicvulkanplatforminstance_p.h>
#include <QtGui/qwindow.h>
#include <qpa/qplatformintegration.h>
#include <qpa/qplatformnativeinterface.h>

class SoftwareVulkan : public QBasicPlatformVulkanInstance {
public:
  explicit SoftwareVulkan(QVulkanInstance *instance) : m_instance(instance) {
    loadVulkanLibrary(QStringLiteral("vulkan"), 1);
  }

  ~SoftwareVulkan() override {
    for (const VkSurfaceKHR surface : std::as_const(m_surfaces))
      destroySurface(surface);
  }

  void createOrAdoptInstance() override {
    initInstance(m_instance, {QByteArrayLiteral("VK_EXT_headless_surface")});
  }

  //  Where the surface of a window is, made as it is first asked for, and
  //  gone with the window or with this, whichever goes first.
  VkSurfaceKHR *surfaceOf(QWindow *window) {
    const auto there = m_surfaces.find(window);
    if (there != m_surfaces.end())
      return &there.value();
    const auto create = reinterpret_cast<PFN_vkCreateHeadlessSurfaceEXT>(
        getInstanceProcAddr("vkCreateHeadlessSurfaceEXT"));
    VkHeadlessSurfaceCreateInfoEXT info = {};
    info.sType = VK_STRUCTURE_TYPE_HEADLESS_SURFACE_CREATE_INFO_EXT;
    VkSurfaceKHR surface = VK_NULL_HANDLE;
    if (!create
        || create(m_vkInst, &info, nullptr, &surface) != VK_SUCCESS) {
      qWarning("software_vulkan: no surface for a window");
      return nullptr;
    }
    QObject::connect(window, &QObject::destroyed, &m_watch, [this, window] {
      destroySurface(m_surfaces.take(window));
    });
    return &m_surfaces.insert(window, surface).value();
  }

private:
  QVulkanInstance *m_instance;
  QHash<QWindow *, VkSurfaceKHR> m_surfaces;
  QObject m_watch;
};

//  Asked by 'QVulkanInstance::create'.
QPlatformVulkanInstance *QPlatformIntegration::createPlatformVulkanInstance(
    QVulkanInstance *instance) const {
  return new SoftwareVulkan(instance);
}

//  Asked by 'QVulkanInstance::surfaceForWindow', for "vkSurface".
void *QPlatformNativeInterface::nativeResourceForWindow(
    const QByteArray &resource, QWindow *window) {
  if (resource != "vkSurface" || !window || !window->vulkanInstance())
    return nullptr;
  const auto vulkan = static_cast<SoftwareVulkan *>(
      window->vulkanInstance()->handle());
  return vulkan ? vulkan->surfaceOf(window) : nullptr;
}
