//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbasicvulkanplatforminstance_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: everything after the global includes
//  stands also under '__has_include(<vulkan/vulkan.h>)', the check Qt's
//  'qvulkaninstance.h' makes, because without Vulkan's headers Qt
//  declares no 'QVulkanLayer', 'QVulkanExtension' or 'QVulkanInstance'.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbasicvulkanplatforminstance_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qversionnumber.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QBasicPlatformVulkanInstance that Python can take functions over in. Every QBasicPlatformVulkanInstance
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef const QVersionNumber * (*CuteQBasicPlatformVulkanInstanceCall0)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef bool (*CuteQBasicPlatformVulkanInstanceCall1)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef const QList<QByteArray> * (*CuteQBasicPlatformVulkanInstanceCall2)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef const QList<QByteArray> * (*CuteQBasicPlatformVulkanInstanceCall3)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef bool (*CuteQBasicPlatformVulkanInstanceCall4)(const void *, VkPhysicalDevice, uint32_t, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall5)(const void *, const QList<QVulkanInstance::DebugFilter> *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall6)(const void *, const QList<QVulkanInstance::DebugUtilsFilter> *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall7)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall8)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall9)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall10)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQBasicPlatformVulkanInstanceCall11)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
class CuteQBasicPlatformVulkanInstance : public QBasicPlatformVulkanInstance {
public:
  using QBasicPlatformVulkanInstance::QBasicPlatformVulkanInstance;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance19supportedApiVersionEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance7isValidEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance13enabledLayersEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance17enabledExtensionsEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance15supportsPresentEP18VkPhysicalDevice_TjP7QWindow")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance15setDebugFiltersERK5QListIPFbj26VkDebugReportObjectTypeEXTmmiPKcS3_EE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance20setDebugUtilsFiltersERK5QListISt8functionIFb6QFlagsIN15QVulkanInstance24DebugMessageSeverityFlagEES2_INS3_20DebugMessageTypeFlagEEPKvEEE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance21createOrAdoptInstanceEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP7QWindow")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance10beginFrameEP7QWindow")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance8endFrameEP7QWindow")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
    return false;
  }

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  QVersionNumber QBasicPlatformVulkanInstance::supportedApiVersion()
  //      const
  QVersionNumber supportedApiVersion() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall0 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall0>(taken[0]);
      const QVersionNumber * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QBasicPlatformVulkanInstance::supportedApiVersion();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  bool QBasicPlatformVulkanInstance::isValid() const
  bool isValid() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall1 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBasicPlatformVulkanInstance::isValid();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  QByteArrayList QBasicPlatformVulkanInstance::enabledLayers() const
  QByteArrayList enabledLayers() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall2 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall2>(taken[2]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QBasicPlatformVulkanInstance::enabledLayers();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  QByteArrayList QBasicPlatformVulkanInstance::enabledExtensions()
  //      const
  QByteArrayList enabledExtensions() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall3 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall3>(taken[3]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QBasicPlatformVulkanInstance::enabledExtensions();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  bool QBasicPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
  //      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
  bool supportsPresent(
      VkPhysicalDevice physicalDevice,
      uint32_t queueFamilyIndex,
      QWindow *window) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall4 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, physicalDevice, queueFamilyIndex, window, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QBasicPlatformVulkanInstance::supportsPresent(physicalDevice, queueFamilyIndex, window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QBasicPlatformVulkanInstance::setDebugFilters(const
  //      QList<QVulkanInstance::DebugFilter> &filters)
  void setDebugFilters(
      const QList<QVulkanInstance::DebugFilter> &filters) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall5 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall5>(taken[5]);
      cuteCall(this, &filters, &cuteHandled);
      if (cuteHandled) return;
    }
    QBasicPlatformVulkanInstance::setDebugFilters(filters);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QBasicPlatformVulkanInstance::setDebugUtilsFilters(const
  //      QList<QVulkanInstance::DebugUtilsFilter> &filters)
  void setDebugUtilsFilters(
      const QList<QVulkanInstance::DebugUtilsFilter> &filters) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall6 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall6>(taken[6]);
      cuteCall(this, &filters, &cuteHandled);
      if (cuteHandled) return;
    }
    QBasicPlatformVulkanInstance::setDebugUtilsFilters(filters);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::createOrAdoptInstance()
  void createOrAdoptInstance() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall7 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow *window)
  void presentAboutToBeQueued(QWindow *window) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall8 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall8>(taken[8]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::presentAboutToBeQueued(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::presentQueued(QWindow *window)
  void presentQueued(QWindow *window) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall9 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall9>(taken[9]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::presentQueued(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::beginFrame(QWindow *window)
  void beginFrame(QWindow *window) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall10 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall10>(taken[10]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::beginFrame(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::endFrame(QWindow *window)
  void endFrame(QWindow *window) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQBasicPlatformVulkanInstanceCall11 cuteCall = reinterpret_cast<CuteQBasicPlatformVulkanInstanceCall11>(taken[11]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::endFrame(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
};

//  QBasicPlatformVulkanInstance::~QBasicPlatformVulkanInstance()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstanceD1Ev(
    QBasicPlatformVulkanInstance *self) {
  delete self;
}

//  QVersionNumber QBasicPlatformVulkanInstance::supportedApiVersion() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZNK28QBasicPlatformVulkanInstance19supportedApiVersionEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QVersionNumber(self->supportedApiVersion());
}

//  bool QBasicPlatformVulkanInstance::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QBasicPlatformVulkanInstance7isValidEv(
    const QBasicPlatformVulkanInstance *self) {
  return self->isValid();
}

//  QByteArrayList QBasicPlatformVulkanInstance::enabledLayers() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK28QBasicPlatformVulkanInstance13enabledLayersEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QList<QByteArray>(self->enabledLayers());
}

//  QByteArrayList QBasicPlatformVulkanInstance::enabledExtensions() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK28QBasicPlatformVulkanInstance17enabledExtensionsEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QList<QByteArray>(self->enabledExtensions());
}

//  void QBasicPlatformVulkanInstance::loadVulkanLibrary(const QString
//      &defaultLibraryName, int defaultLibraryVersion)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstance17loadVulkanLibraryERK7QStringi(
    QBasicPlatformVulkanInstance *self,
    const QString *defaultLibraryName,
    int defaultLibraryVersion) {
  self->loadVulkanLibrary(*defaultLibraryName, defaultLibraryVersion);
}

//  void QBasicPlatformVulkanInstance::init(QLibrary *lib)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstance4initEP8QLibrary(
    QBasicPlatformVulkanInstance *self,
    QLibrary *lib) {
  self->init(lib);
}

//  void QBasicPlatformVulkanInstance::initInstance(QVulkanInstance
//      *instance, const QByteArrayList &extraExts)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstance12initInstanceEP15QVulkanInstanceRK5QListI10QByteArrayE(
    QBasicPlatformVulkanInstance *self,
    QVulkanInstance *instance,
    const QList<QByteArray> *extraExts) {
  self->initInstance(instance, *extraExts);
}

//  void QBasicPlatformVulkanInstance::setupDebugOutput()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstance16setupDebugOutputEv(
    QBasicPlatformVulkanInstance *self) {
  self->setupDebugOutput();
}

//  a Python function taken by a CuteQBasicPlatformVulkanInstance, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBasicPlatformVulkanInstance(
    QBasicPlatformVulkanInstance *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBasicPlatformVulkanInstance *>(self)->take(key, call);
}

//  QVersionNumber QBasicPlatformVulkanInstance::supportedApiVersion() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_own_ZNK28QBasicPlatformVulkanInstance19supportedApiVersionEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QVersionNumber(
      self->QBasicPlatformVulkanInstance::supportedApiVersion());
}

//  bool QBasicPlatformVulkanInstance::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK28QBasicPlatformVulkanInstance7isValidEv(
    const QBasicPlatformVulkanInstance *self) {
  return self->QBasicPlatformVulkanInstance::isValid();
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  reads the data member VkInstance QBasicPlatformVulkanInstance::m_vkInst
extern "C" Q_DECL_EXPORT
VkInstance ritual_get_28QBasicPlatformVulkanInstance8m_vkInst(
    QBasicPlatformVulkanInstance *self) {
  return self->m_vkInst;
}

//  writes the data member VkInstance QBasicPlatformVulkanInstance::m_vkInst
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance8m_vkInst(
    QBasicPlatformVulkanInstance *self,
    VkInstance value) {
  self->m_vkInst = value;
}

//  reads the data member PFN_vkGetInstanceProcAddr
//      QBasicPlatformVulkanInstance::m_vkGetInstanceProcAddr
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance23m_vkGetInstanceProcAddr(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_vkGetInstanceProcAddr);
}

//  writes the data member PFN_vkGetInstanceProcAddr
//      QBasicPlatformVulkanInstance::m_vkGetInstanceProcAddr
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance23m_vkGetInstanceProcAddr(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_vkGetInstanceProcAddr = reinterpret_cast<PFN_vkGetInstanceProcAddr>(value);
}

//  reads the data member PFN_vkGetPhysicalDeviceSurfaceSupportKHR
//      QBasicPlatformVulkanInstance::m_getPhysDevSurfaceSupport
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance26m_getPhysDevSurfaceSupport(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_getPhysDevSurfaceSupport);
}

//  writes the data member PFN_vkGetPhysicalDeviceSurfaceSupportKHR
//      QBasicPlatformVulkanInstance::m_getPhysDevSurfaceSupport
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance26m_getPhysDevSurfaceSupport(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_getPhysDevSurfaceSupport = reinterpret_cast<PFN_vkGetPhysicalDeviceSurfaceSupportKHR>(value);
}

//  reads the data member PFN_vkDestroySurfaceKHR
//      QBasicPlatformVulkanInstance::m_destroySurface
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance16m_destroySurface(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_destroySurface);
}

//  writes the data member PFN_vkDestroySurfaceKHR
//      QBasicPlatformVulkanInstance::m_destroySurface
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance16m_destroySurface(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_destroySurface = reinterpret_cast<PFN_vkDestroySurfaceKHR>(value);
}

//  reads the data member bool QBasicPlatformVulkanInstance::m_ownsVkInst
extern "C" Q_DECL_EXPORT
bool ritual_get_28QBasicPlatformVulkanInstance12m_ownsVkInst(
    QBasicPlatformVulkanInstance *self) {
  return self->m_ownsVkInst;
}

//  writes the data member bool QBasicPlatformVulkanInstance::m_ownsVkInst
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance12m_ownsVkInst(
    QBasicPlatformVulkanInstance *self,
    bool value) {
  self->m_ownsVkInst = value;
}

//  reads the data member QVersionNumber
//      QBasicPlatformVulkanInstance::m_supportedApiVersion
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_get_28QBasicPlatformVulkanInstance21m_supportedApiVersion(
    QBasicPlatformVulkanInstance *self) {
  return &self->m_supportedApiVersion;
}

//  writes the data member QVersionNumber
//      QBasicPlatformVulkanInstance::m_supportedApiVersion
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance21m_supportedApiVersion(
    QBasicPlatformVulkanInstance *self,
    const QVersionNumber *value) {
  self->m_supportedApiVersion = *value;
}

//  reads the data member QByteArrayList
//      QBasicPlatformVulkanInstance::m_enabledLayers
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_28QBasicPlatformVulkanInstance15m_enabledLayers(
    QBasicPlatformVulkanInstance *self) {
  return &self->m_enabledLayers;
}

//  writes the data member QByteArrayList
//      QBasicPlatformVulkanInstance::m_enabledLayers
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance15m_enabledLayers(
    QBasicPlatformVulkanInstance *self,
    const QList<QByteArray> *value) {
  self->m_enabledLayers = *value;
}

//  reads the data member QByteArrayList
//      QBasicPlatformVulkanInstance::m_enabledExtensions
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_28QBasicPlatformVulkanInstance19m_enabledExtensions(
    QBasicPlatformVulkanInstance *self) {
  return &self->m_enabledExtensions;
}

//  writes the data member QByteArrayList
//      QBasicPlatformVulkanInstance::m_enabledExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance19m_enabledExtensions(
    QBasicPlatformVulkanInstance *self,
    const QList<QByteArray> *value) {
  self->m_enabledExtensions = *value;
}

//  reads the data member PFN_vkCreateInstance
//      QBasicPlatformVulkanInstance::m_vkCreateInstance
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance18m_vkCreateInstance(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_vkCreateInstance);
}

//  writes the data member PFN_vkCreateInstance
//      QBasicPlatformVulkanInstance::m_vkCreateInstance
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance18m_vkCreateInstance(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_vkCreateInstance = reinterpret_cast<PFN_vkCreateInstance>(value);
}

//  reads the data member PFN_vkEnumerateInstanceLayerProperties
//      QBasicPlatformVulkanInstance::m_vkEnumerateInstanceLayerProperties
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance36m_vkEnumerateInstanceLayerProperties(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_vkEnumerateInstanceLayerProperties);
}

//  writes the data member PFN_vkEnumerateInstanceLayerProperties
//      QBasicPlatformVulkanInstance::m_vkEnumerateInstanceLayerProperties
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance36m_vkEnumerateInstanceLayerProperties(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_vkEnumerateInstanceLayerProperties = reinterpret_cast<PFN_vkEnumerateInstanceLayerProperties>(value);
}

//  reads the data member PFN_vkEnumerateInstanceExtensionProperties
//      QBasicPlatformVulkanInstance::m_vkEnumerateInstanceExtensionPropertie
//      s
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance40m_vkEnumerateInstanceExtensionProperties(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_vkEnumerateInstanceExtensionProperties);
}

//  writes the data member PFN_vkEnumerateInstanceExtensionProperties
//      QBasicPlatformVulkanInstance::m_vkEnumerateInstanceExtensionPropertie
//      s
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance40m_vkEnumerateInstanceExtensionProperties(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_vkEnumerateInstanceExtensionProperties = reinterpret_cast<PFN_vkEnumerateInstanceExtensionProperties>(value);
}

//  reads the data member PFN_vkDestroyInstance
//      QBasicPlatformVulkanInstance::m_vkDestroyInstance
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance19m_vkDestroyInstance(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_vkDestroyInstance);
}

//  writes the data member PFN_vkDestroyInstance
//      QBasicPlatformVulkanInstance::m_vkDestroyInstance
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance19m_vkDestroyInstance(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_vkDestroyInstance = reinterpret_cast<PFN_vkDestroyInstance>(value);
}

#if defined(VK_EXT_debug_utils)
//  reads the data member VkDebugUtilsMessengerEXT
//      QBasicPlatformVulkanInstance::m_debugMessenger
extern "C" Q_DECL_EXPORT
VkDebugUtilsMessengerEXT ritual_get_28QBasicPlatformVulkanInstance16m_debugMessenger(
    QBasicPlatformVulkanInstance *self) {
  return self->m_debugMessenger;
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  writes the data member VkDebugUtilsMessengerEXT
//      QBasicPlatformVulkanInstance::m_debugMessenger
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance16m_debugMessenger(
    QBasicPlatformVulkanInstance *self,
    VkDebugUtilsMessengerEXT value) {
  self->m_debugMessenger = value;
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  reads the data member PFN_vkDestroyDebugUtilsMessengerEXT
//      QBasicPlatformVulkanInstance::m_vkDestroyDebugUtilsMessengerEXT
extern "C" Q_DECL_EXPORT
void *ritual_get_28QBasicPlatformVulkanInstance33m_vkDestroyDebugUtilsMessengerEXT(
    QBasicPlatformVulkanInstance *self) {
  return reinterpret_cast<void *>(self->m_vkDestroyDebugUtilsMessengerEXT);
}
#endif  // defined(VK_EXT_debug_utils)

#if defined(VK_EXT_debug_utils)
//  writes the data member PFN_vkDestroyDebugUtilsMessengerEXT
//      QBasicPlatformVulkanInstance::m_vkDestroyDebugUtilsMessengerEXT
extern "C" Q_DECL_EXPORT
void ritual_set_28QBasicPlatformVulkanInstance33m_vkDestroyDebugUtilsMessengerEXT(
    QBasicPlatformVulkanInstance *self,
    void *value) {
  self->m_vkDestroyDebugUtilsMessengerEXT = reinterpret_cast<PFN_vkDestroyDebugUtilsMessengerEXT>(value);
}
#endif  // defined(VK_EXT_debug_utils)

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan)

//  QBasicPlatformVulkanInstance::QBasicPlatformVulkanInstance()
extern "C" Q_DECL_EXPORT
QBasicPlatformVulkanInstance *ritual_ZN28QBasicPlatformVulkanInstanceC1Ev() {
  return new CuteQBasicPlatformVulkanInstance();
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  bool QBasicPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
//      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QBasicPlatformVulkanInstance15supportsPresentEP18VkPhysicalDevice_TjP7QWindow(
    QBasicPlatformVulkanInstance *self,
    VkPhysicalDevice physicalDevice,
    uint32_t queueFamilyIndex,
    QWindow *window) {
  return self->QBasicPlatformVulkanInstance::supportsPresent(
      physicalDevice,
      queueFamilyIndex,
      window);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  void QBasicPlatformVulkanInstance::setDebugFilters(const
//      QList<QVulkanInstance::DebugFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QBasicPlatformVulkanInstance15setDebugFiltersERK5QListIPFbj26VkDebugReportObjectTypeEXTmmiPKcS3_EE(
    QBasicPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugFilter> *filters) {
  self->QBasicPlatformVulkanInstance::setDebugFilters(*filters);
}

//  void QBasicPlatformVulkanInstance::setDebugUtilsFilters(const
//      QList<QVulkanInstance::DebugUtilsFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QBasicPlatformVulkanInstance20setDebugUtilsFiltersERK5QListISt8functionIFb6QFlagsIN15QVulkanInstance24DebugMessageSeverityFlagEES2_INS3_20DebugMessageTypeFlagEEPKvEEE(
    QBasicPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugUtilsFilter> *filters) {
  self->QBasicPlatformVulkanInstance::setDebugUtilsFilters(*filters);
}

#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  QByteArrayList QBasicPlatformVulkanInstance::enabledLayers() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK28QBasicPlatformVulkanInstance13enabledLayersEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QList<QByteArray>(
      self->QBasicPlatformVulkanInstance::enabledLayers());
}

//  QByteArrayList QBasicPlatformVulkanInstance::enabledExtensions() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK28QBasicPlatformVulkanInstance17enabledExtensionsEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QList<QByteArray>(
      self->QBasicPlatformVulkanInstance::enabledExtensions());
}

#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan)

//  QVulkanInfoVector<QVulkanLayer>
//      QBasicPlatformVulkanInstance::supportedLayers() const
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanLayer> *ritual_ZNK28QBasicPlatformVulkanInstance15supportedLayersEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanLayer>(self->supportedLayers());
}

//  QVulkanInfoVector<QVulkanExtension>
//      QBasicPlatformVulkanInstance::supportedExtensions() const
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanExtension> *ritual_ZNK28QBasicPlatformVulkanInstance19supportedExtensionsEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanExtension>(
      self->supportedExtensions());
}

//  VkResult QBasicPlatformVulkanInstance::errorCode() const
extern "C" Q_DECL_EXPORT
VkResult *ritual_ZNK28QBasicPlatformVulkanInstance9errorCodeEv(
    const QBasicPlatformVulkanInstance *self) {
  return new VkResult(self->errorCode());
}

//  VkInstance QBasicPlatformVulkanInstance::vkInstance() const
extern "C" Q_DECL_EXPORT
VkInstance *ritual_ZNK28QBasicPlatformVulkanInstance10vkInstanceEv(
    const QBasicPlatformVulkanInstance *self) {
  return new VkInstance(self->vkInstance());
}

//  PFN_vkVoidFunction
//      QBasicPlatformVulkanInstance::getInstanceProcAddr(const char *name)
extern "C" Q_DECL_EXPORT
PFN_vkVoidFunction *ritual_ZN28QBasicPlatformVulkanInstance19getInstanceProcAddrEPKc(
    QBasicPlatformVulkanInstance *self,
    const char *name) {
  return new PFN_vkVoidFunction(self->getInstanceProcAddr(name));
}

//  bool QBasicPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
//      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QBasicPlatformVulkanInstance15supportsPresentEP18VkPhysicalDevice_TjP7QWindow(
    QBasicPlatformVulkanInstance *self,
    VkPhysicalDevice physicalDevice,
    uint32_t queueFamilyIndex,
    QWindow *window) {
  return self->supportsPresent(physicalDevice, queueFamilyIndex, window);
}

//  void QBasicPlatformVulkanInstance::setDebugFilters(const
//      QList<QVulkanInstance::DebugFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstance15setDebugFiltersERK5QListIPFbj26VkDebugReportObjectTypeEXTmmiPKcS3_EE(
    QBasicPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugFilter> *filters) {
  self->setDebugFilters(*filters);
}

//  void QBasicPlatformVulkanInstance::setDebugUtilsFilters(const
//      QList<QVulkanInstance::DebugUtilsFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QBasicPlatformVulkanInstance20setDebugUtilsFiltersERK5QListISt8functionIFb6QFlagsIN15QVulkanInstance24DebugMessageSeverityFlagEES2_INS3_20DebugMessageTypeFlagEEPKvEEE(
    QBasicPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugUtilsFilter> *filters) {
  self->setDebugUtilsFilters(*filters);
}

//  void QBasicPlatformVulkanInstance::destroySurface(VkSurfaceKHR surface)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK28QBasicPlatformVulkanInstance14destroySurfaceEP14VkSurfaceKHR_T(
    const QBasicPlatformVulkanInstance *self,
    VkSurfaceKHR surface) {
  self->destroySurface(surface);
}

//  QList<QVulkanInstance::DebugFilter>
//      QBasicPlatformVulkanInstance::debugFilters() const
extern "C" Q_DECL_EXPORT
QList<QVulkanInstance::DebugFilter> *ritual_ZNK28QBasicPlatformVulkanInstance12debugFiltersEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QList<QVulkanInstance::DebugFilter>(self->debugFilters());
}

//  QList<QVulkanInstance::DebugUtilsFilter>
//      QBasicPlatformVulkanInstance::debugUtilsFilters() const
extern "C" Q_DECL_EXPORT
QList<QVulkanInstance::DebugUtilsFilter> *ritual_ZNK28QBasicPlatformVulkanInstance17debugUtilsFiltersEv(
    const QBasicPlatformVulkanInstance *self) {
  return new QList<QVulkanInstance::DebugUtilsFilter>(
      self->debugUtilsFilters());
}

//  a QVulkanInfoVector<QVulkanLayer> a ritual of
//      QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__QVulkanInfoVector_QVulkanLayer(
    QVulkanInfoVector<QVulkanLayer> *self) {
  delete self;
}

//  a QVulkanInfoVector<QVulkanExtension> a ritual of
//      QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__QVulkanInfoVector_QVulkanExtension(
    QVulkanInfoVector<QVulkanExtension> *self) {
  delete self;
}

//  a VkResult a ritual of QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__VkResult(VkResult *self) {
  delete self;
}

//  a VkInstance a ritual of QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__VkInstance(VkInstance *self) {
  delete self;
}

//  a PFN_vkVoidFunction a ritual of QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__PFN_vkVoidFunction(
    PFN_vkVoidFunction *self) {
  delete self;
}

//  a QList<QVulkanInstance::DebugFilter> a ritual of
//      QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__QList_QVulkanInstance_DebugFilter(
    QList<QVulkanInstance::DebugFilter> *self) {
  delete self;
}

//  a QList<QVulkanInstance::DebugUtilsFilter> a ritual of
//      QBasicPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBasicPlatformVulkanInstance__QList_QVulkanInstance_DebugUtilsFilter(
    QList<QVulkanInstance::DebugUtilsFilter> *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QBasicPlatformVulkanInstance, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBasicPlatformVulkanInstance() {
  return new QMetaType(QMetaType::fromType<QBasicPlatformVulkanInstance>());
}

#endif  // QT_CONFIG(vulkan)
