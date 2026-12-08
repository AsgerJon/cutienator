//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformvulkaninstance.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: everything after the global includes
//  stands also under '__has_include(<vulkan/vulkan.h>)', the check Qt's
//  'qvulkaninstance.h' makes, because without Vulkan's headers Qt
//  declares no 'QVulkanLayer', 'QVulkanExtension' or 'QVulkanInstance'.
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-06: ritual_cute_platform_vulkan_layer_at,
//  ritual_cute_platform_vulkan_extension_at,
//  ritual_cute_platform_vulkan_set_debug_filters and
//  ritual_cute_platform_vulkan_set_debug_utils_filters written by hand at
//  the end of the file, and the two blocks RitualGenerator added on
//  2026-12-02 put under '__has_include(<vulkan/vulkan.h>)' too, as the
//  rest of the file: they name QPlatformVulkanInstance, which Qt declares
//  only with Vulkan's headers. Kept by hand.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformvulkaninstance.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qversionnumber.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <functional>
#include <memory>

//  A QPlatformVulkanInstance that Python can take functions over in. Every QPlatformVulkanInstance
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef const QVersionNumber * (*CuteQPlatformVulkanInstanceCall0)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall1)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef bool (*CuteQPlatformVulkanInstanceCall2)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef const QList<QByteArray> * (*CuteQPlatformVulkanInstanceCall3)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef const QList<QByteArray> * (*CuteQPlatformVulkanInstanceCall4)(const void *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef bool (*CuteQPlatformVulkanInstanceCall5)(const void *, VkPhysicalDevice, uint32_t, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall6)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall7)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall8)(const void *, const QList<QVulkanInstance::DebugFilter> *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall9)(const void *, const QList<QVulkanInstance::DebugUtilsFilter> *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall10)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
typedef void (*CuteQPlatformVulkanInstanceCall11)(const void *, QWindow *, int *);
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
class CuteQPlatformVulkanInstance : public QPlatformVulkanInstance {
public:
  using QPlatformVulkanInstance::QPlatformVulkanInstance;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance19supportedApiVersionEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance21createOrAdoptInstanceEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance7isValidEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance13enabledLayersEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZNK23QPlatformVulkanInstance17enabledExtensionsEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance15supportsPresentEP18VkPhysicalDevice_TjP7QWindow")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP7QWindow")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance15setDebugFiltersERK5QListIPFbj26VkDebugReportObjectTypeEXTmmiPKcS3_EE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
    if (!std::strcmp(key, "_ZN23QPlatformVulkanInstance20setDebugUtilsFiltersERK5QListISt8functionIFb6QFlagsIN15QVulkanInstance24DebugMessageSeverityFlagEES2_INS3_20DebugMessageTypeFlagEEPKvEEE")) {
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
  //  QVersionNumber QPlatformVulkanInstance::supportedApiVersion() const
  QVersionNumber supportedApiVersion() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall0 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall0>(taken[0]);
      const QVersionNumber * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVersionNumber();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::createOrAdoptInstance()
  void createOrAdoptInstance() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall1 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  bool QPlatformVulkanInstance::isValid() const
  bool isValid() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall2 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  QByteArrayList QPlatformVulkanInstance::enabledLayers() const
  QByteArrayList enabledLayers() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall3 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall3>(taken[3]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QByteArrayList();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  QByteArrayList QPlatformVulkanInstance::enabledExtensions() const
  QByteArrayList enabledExtensions() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall4 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall4>(taken[4]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QByteArrayList();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  bool QPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
  //      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
  bool supportsPresent(
      VkPhysicalDevice physicalDevice,
      uint32_t queueFamilyIndex,
      QWindow *window) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall5 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, physicalDevice, queueFamilyIndex, window, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow *window)
  void presentAboutToBeQueued(QWindow *window) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall6 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall6>(taken[6]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::presentAboutToBeQueued(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::presentQueued(QWindow *window)
  void presentQueued(QWindow *window) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall7 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall7>(taken[7]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::presentQueued(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::setDebugFilters(const
  //      QList<QVulkanInstance::DebugFilter> &filters)
  void setDebugFilters(
      const QList<QVulkanInstance::DebugFilter> &filters) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall8 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall8>(taken[8]);
      cuteCall(this, &filters, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::setDebugFilters(filters);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::setDebugUtilsFilters(const
  //      QList<QVulkanInstance::DebugUtilsFilter> &filters)
  void setDebugUtilsFilters(
      const QList<QVulkanInstance::DebugUtilsFilter> &filters) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall9 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall9>(taken[9]);
      cuteCall(this, &filters, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::setDebugUtilsFilters(filters);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)

#if QT_CONFIG(vulkan) || defined(Q_QDOC)
  //  void QPlatformVulkanInstance::beginFrame(QWindow *window)
  void beginFrame(QWindow *window) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlatformVulkanInstanceCall10 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall10>(taken[10]);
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
      CuteQPlatformVulkanInstanceCall11 cuteCall = reinterpret_cast<CuteQPlatformVulkanInstanceCall11>(taken[11]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformVulkanInstance::endFrame(window);
  }
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
};

//  QPlatformVulkanInstance::~QPlatformVulkanInstance()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstanceD1Ev(QPlatformVulkanInstance *self) {
  delete self;
}

//  QVersionNumber QPlatformVulkanInstance::supportedApiVersion() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZNK23QPlatformVulkanInstance19supportedApiVersionEv(
    const QPlatformVulkanInstance *self) {
  return new QVersionNumber(self->supportedApiVersion());
}

//  void QPlatformVulkanInstance::createOrAdoptInstance()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance21createOrAdoptInstanceEv(
    QPlatformVulkanInstance *self) {
  self->createOrAdoptInstance();
}

//  bool QPlatformVulkanInstance::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QPlatformVulkanInstance7isValidEv(
    const QPlatformVulkanInstance *self) {
  return self->isValid();
}

//  QByteArrayList QPlatformVulkanInstance::enabledLayers() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK23QPlatformVulkanInstance13enabledLayersEv(
    const QPlatformVulkanInstance *self) {
  return new QList<QByteArray>(self->enabledLayers());
}

//  QByteArrayList QPlatformVulkanInstance::enabledExtensions() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK23QPlatformVulkanInstance17enabledExtensionsEv(
    const QPlatformVulkanInstance *self) {
  return new QList<QByteArray>(self->enabledExtensions());
}

//  void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->presentAboutToBeQueued(window);
}

//  void QPlatformVulkanInstance::presentQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->presentQueued(window);
}

//  void QPlatformVulkanInstance::beginFrame(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance10beginFrameEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->beginFrame(window);
}

//  void QPlatformVulkanInstance::endFrame(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance8endFrameEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->endFrame(window);
}

//  a Python function taken by a CuteQPlatformVulkanInstance, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformVulkanInstance(
    QPlatformVulkanInstance *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformVulkanInstance *>(self)->take(key, call);
}

//  void QPlatformVulkanInstance::presentAboutToBeQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPlatformVulkanInstance22presentAboutToBeQueuedEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->QPlatformVulkanInstance::presentAboutToBeQueued(window);
}

//  void QPlatformVulkanInstance::presentQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPlatformVulkanInstance13presentQueuedEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->QPlatformVulkanInstance::presentQueued(window);
}

//  void QPlatformVulkanInstance::beginFrame(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPlatformVulkanInstance10beginFrameEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->QPlatformVulkanInstance::beginFrame(window);
}

//  void QPlatformVulkanInstance::endFrame(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPlatformVulkanInstance8endFrameEP7QWindow(
    QPlatformVulkanInstance *self,
    QWindow *window) {
  self->QPlatformVulkanInstance::endFrame(window);
}

#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)

//  void QPlatformVulkanInstance::setDebugFilters(const
//      QList<QVulkanInstance::DebugFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPlatformVulkanInstance15setDebugFiltersERK5QListIPFbj26VkDebugReportObjectTypeEXTmmiPKcS3_EE(
    QPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugFilter> *filters) {
  self->QPlatformVulkanInstance::setDebugFilters(*filters);
}

//  void QPlatformVulkanInstance::setDebugUtilsFilters(const
//      QList<QVulkanInstance::DebugUtilsFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPlatformVulkanInstance20setDebugUtilsFiltersERK5QListISt8functionIFb6QFlagsIN15QVulkanInstance24DebugMessageSeverityFlagEES2_INS3_20DebugMessageTypeFlagEEPKvEEE(
    QPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugUtilsFilter> *filters) {
  self->QPlatformVulkanInstance::setDebugUtilsFilters(*filters);
}

#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)

//  QPlatformVulkanInstancePrivate *QPlatformVulkanInstance::d_func()
extern "C" Q_DECL_EXPORT
QPlatformVulkanInstancePrivate *ritual_ZN23QPlatformVulkanInstance6d_funcEv(
    QPlatformVulkanInstance *self) {
  return self->d_func();
}

//  const QPlatformVulkanInstancePrivate *QPlatformVulkanInstance::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QPlatformVulkanInstancePrivate *ritual_ZNK23QPlatformVulkanInstance6d_funcEv(
    const QPlatformVulkanInstance *self) {
  return self->d_func();
}

//  QVulkanInfoVector<QVulkanLayer>
//      QPlatformVulkanInstance::supportedLayers() const
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanLayer> *ritual_ZNK23QPlatformVulkanInstance15supportedLayersEv(
    const QPlatformVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanLayer>(self->supportedLayers());
}

//  QVulkanInfoVector<QVulkanExtension>
//      QPlatformVulkanInstance::supportedExtensions() const
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanExtension> *ritual_ZNK23QPlatformVulkanInstance19supportedExtensionsEv(
    const QPlatformVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanExtension>(
      self->supportedExtensions());
}

//  VkResult QPlatformVulkanInstance::errorCode() const
extern "C" Q_DECL_EXPORT
VkResult *ritual_ZNK23QPlatformVulkanInstance9errorCodeEv(
    const QPlatformVulkanInstance *self) {
  return new VkResult(self->errorCode());
}

//  VkInstance QPlatformVulkanInstance::vkInstance() const
extern "C" Q_DECL_EXPORT
VkInstance *ritual_ZNK23QPlatformVulkanInstance10vkInstanceEv(
    const QPlatformVulkanInstance *self) {
  return new VkInstance(self->vkInstance());
}

//  PFN_vkVoidFunction QPlatformVulkanInstance::getInstanceProcAddr(const
//      char *name)
extern "C" Q_DECL_EXPORT
PFN_vkVoidFunction *ritual_ZN23QPlatformVulkanInstance19getInstanceProcAddrEPKc(
    QPlatformVulkanInstance *self,
    const char *name) {
  return new PFN_vkVoidFunction(self->getInstanceProcAddr(name));
}

//  bool QPlatformVulkanInstance::supportsPresent(VkPhysicalDevice
//      physicalDevice, uint32_t queueFamilyIndex, QWindow *window)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QPlatformVulkanInstance15supportsPresentEP18VkPhysicalDevice_TjP7QWindow(
    QPlatformVulkanInstance *self,
    VkPhysicalDevice physicalDevice,
    uint32_t queueFamilyIndex,
    QWindow *window) {
  return self->supportsPresent(physicalDevice, queueFamilyIndex, window);
}

//  void QPlatformVulkanInstance::setDebugFilters(const
//      QList<QVulkanInstance::DebugFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance15setDebugFiltersERK5QListIPFbj26VkDebugReportObjectTypeEXTmmiPKcS3_EE(
    QPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugFilter> *filters) {
  self->setDebugFilters(*filters);
}

//  void QPlatformVulkanInstance::setDebugUtilsFilters(const
//      QList<QVulkanInstance::DebugUtilsFilter> &filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformVulkanInstance20setDebugUtilsFiltersERK5QListISt8functionIFb6QFlagsIN15QVulkanInstance24DebugMessageSeverityFlagEES2_INS3_20DebugMessageTypeFlagEEPKvEEE(
    QPlatformVulkanInstance *self,
    const QList<QVulkanInstance::DebugUtilsFilter> *filters) {
  self->setDebugUtilsFilters(*filters);
}

//  a QVulkanInfoVector<QVulkanLayer> a ritual of QPlatformVulkanInstance
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformVulkanInstance__QVulkanInfoVector_QVulkanLayer(
    QVulkanInfoVector<QVulkanLayer> *self) {
  delete self;
}

//  a QVulkanInfoVector<QVulkanExtension> a ritual of QPlatformVulkanInstance
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformVulkanInstance__QVulkanInfoVector_QVulkanExtension(
    QVulkanInfoVector<QVulkanExtension> *self) {
  delete self;
}

//  a VkResult a ritual of QPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformVulkanInstance__VkResult(VkResult *self) {
  delete self;
}

//  a VkInstance a ritual of QPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformVulkanInstance__VkInstance(VkInstance *self) {
  delete self;
}

//  a PFN_vkVoidFunction a ritual of QPlatformVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformVulkanInstance__PFN_vkVoidFunction(
    PFN_vkVoidFunction *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Written by hand on 2026-12-06, for the cute QPlatformVulkanInstance:
//  the rituals its functions 'supportedLayers', 'supportedExtensions',
//  'setDebugFilters' and 'setDebugUtilsFilters' stand on. Under Qt's
//  QT_CONFIG(vulkan) and '__has_include(<vulkan/vulkan.h>)', as the rest of
//  the file: without Vulkan's headers Qt declares no QVulkanInstance,
//  QVulkanLayer or QVulkanExtension.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  One layer of a 'QVulkanInfoVector<QVulkanLayer>', the vector the ritual
//  of 'QPlatformVulkanInstance::supportedLayers() const' gave, written by
//  hand on 2026-12-06: a new copy of the layer at 'index', for Python to
//  own, and nullptr past the last one. QVulkanInfoVector has no cute
//  class, so Python asks for one layer after the other from 0 and makes a
//  list of them; nullptr tells it the end without a second ritual.
extern "C" Q_DECL_EXPORT
QVulkanLayer *ritual_cute_platform_vulkan_layer_at(
    const QVulkanInfoVector<QVulkanLayer> *layers,
    long long index) {
  if (index < 0 || index >= layers->size())
    return nullptr;
  return new QVulkanLayer(layers->at(index));
}

//  One extension of a 'QVulkanInfoVector<QVulkanExtension>', the vector
//  the ritual of 'QPlatformVulkanInstance::supportedExtensions() const'
//  gave, written by hand on 2026-12-06, as
//  ritual_cute_platform_vulkan_layer_at for a layer.
extern "C" Q_DECL_EXPORT
QVulkanExtension *ritual_cute_platform_vulkan_extension_at(
    const QVulkanInfoVector<QVulkanExtension> *extensions,
    long long index) {
  if (index < 0 || index >= extensions->size())
    return nullptr;
  return new QVulkanExtension(extensions->at(index));
}

//  void QPlatformVulkanInstance::setDebugFilters(const
//      QList<QVulkanInstance::DebugFilter> &filters), written by hand on
//  2026-12-06: the list is made here of the 'count' functions of C at
//  'filters', each a function Python made around a function of Python
//  (by ctypes, as Qt's DebugFilter is a plain address of a function and
//  holds nothing else), and handed to the instance, which keeps a copy.
//  Python holds each function as long as the instance may call it.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_set_debug_filters(
    QPlatformVulkanInstance *self,
    const QVulkanInstance::DebugFilter *filters,
    long long count) {
  QList<QVulkanInstance::DebugFilter> list;
  list.reserve(qsizetype(count));
  for (long long i = 0; i < count; ++i)
    list.append(filters[i]);
  self->setDebugFilters(list);
}

//  void QPlatformVulkanInstance::setDebugUtilsFilters(const
//      QList<QVulkanInstance::DebugUtilsFilter> &filters), written by hand
//  on 2026-12-06: the list is made here of 'count' functors, one for each
//  of the 'count' keys at 'keys', and handed to the instance, which keeps
//  a copy. Qt calling a functor calls 'call' with its key, the two flags
//  as their numbers and the message, and gives Qt what 'call' gives.
//  Qt's DebugUtilsFilter is a std::function, which Qt copies as it sees
//  fit; the shared pointer each functor holds calls 'drop' with the key
//  when the last copy goes, so Python holds its function exactly as long
//  as Qt may call it, as ExecutableItem.withCancel of QtTaskTree does.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_vulkan_set_debug_utils_filters(
    QPlatformVulkanInstance *self,
    bool (*call)(void *, int, int, const void *),
    void (*drop)(void *),
    void *const *keys,
    long long count) {
  QList<QVulkanInstance::DebugUtilsFilter> list;
  list.reserve(qsizetype(count));
  for (long long i = 0; i < count; ++i) {
    std::shared_ptr<void> held(keys[i], drop);
    list.append(QVulkanInstance::DebugUtilsFilter(
        [call, held](QVulkanInstance::DebugMessageSeverityFlags severity,
                     QVulkanInstance::DebugMessageTypeFlags type,
                     const void *message) -> bool {
          return call(
              held.get(), int(severity.toInt()), int(type.toInt()),
              message);
        }));
  }
  self->setDebugUtilsFilters(list);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)

//  the QMetaType of QPlatformVulkanInstance, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformVulkanInstance() {
  return new QMetaType(QMetaType::fromType<QPlatformVulkanInstance>());
}

#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
