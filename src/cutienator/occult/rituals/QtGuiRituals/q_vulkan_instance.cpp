//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost, save
//  cuteVulkanHandleNumber, ritual_cute_vulkan_error_code,
//  ritual_cute_vulkan_vk_instance, ritual_cute_vulkan_surface_for_window,
//  ritual_cute_vulkan_instance_proc_addr, ritual_cute_vulkan_layer_count,
//  ritual_cute_vulkan_layer_at, ritual_cute_vulkan_extension_count and
//  ritual_cute_vulkan_extension_at, written by hand on 2026-12-06, and
//  ritual_cute_vulkan_handle and what stands after it up to the end of the
//  '#if', written by hand on 2026-12-15, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#include <QtGui/QtGui>
#include <QtGui/qvulkaninstance.h>
#include <QtCore/qversionnumber.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtGui/QVulkanInfoVector>
#include <QtGui/QVulkanLayer>
#include <QtGui/QVulkanExtension>
#include <QtGui/QVulkanInstance>

//  QVulkanInstance::QVulkanInstance()
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_ZN15QVulkanInstanceC1Ev() {
  return new QVulkanInstance();
}

//  QVulkanInstance::~QVulkanInstance()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstanceD1Ev(QVulkanInstance *self) {
  delete self;
}

//  QVulkanInfoVector<QVulkanLayer> QVulkanInstance::supportedLayers()
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanLayer> *ritual_ZN15QVulkanInstance15supportedLayersEv(
    QVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanLayer>(self->supportedLayers());
}

//  QVulkanInfoVector<QVulkanLayer> QVulkanInstance::supportedLayers() const
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanLayer> *ritual_ZNK15QVulkanInstance15supportedLayersEv(
    const QVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanLayer>(self->supportedLayers());
}

//  QVulkanInfoVector<QVulkanExtension>
//      QVulkanInstance::supportedExtensions()
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanExtension> *ritual_ZN15QVulkanInstance19supportedExtensionsEv(
    QVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanExtension>(
      self->supportedExtensions());
}

//  QVulkanInfoVector<QVulkanExtension>
//      QVulkanInstance::supportedExtensions() const
extern "C" Q_DECL_EXPORT
QVulkanInfoVector<QVulkanExtension> *ritual_ZNK15QVulkanInstance19supportedExtensionsEv(
    const QVulkanInstance *self) {
  return new QVulkanInfoVector<QVulkanExtension>(
      self->supportedExtensions());
}

//  QVersionNumber QVulkanInstance::supportedApiVersion() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZNK15QVulkanInstance19supportedApiVersionEv(
    const QVulkanInstance *self) {
  return new QVersionNumber(self->supportedApiVersion());
}

//  void QVulkanInstance::setVkInstance(VkInstance existingVkInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance13setVkInstanceEP12VkInstance_T(
    QVulkanInstance *self,
    VkInstance existingVkInstance) {
  self->setVkInstance(existingVkInstance);
}

//  void QVulkanInstance::setFlags(Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance8setFlagsE6QFlagsINS_4FlagEE(
    QVulkanInstance *self,
    int flags) {
  self->setFlags(QFlags<QVulkanInstance::Flag>::fromInt(flags));
}

//  void QVulkanInstance::setLayers(const QByteArrayList &layers)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance9setLayersERK5QListI10QByteArrayE(
    QVulkanInstance *self,
    const QList<QByteArray> *layers) {
  self->setLayers(*layers);
}

//  void QVulkanInstance::setExtensions(const QByteArrayList &extensions)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance13setExtensionsERK5QListI10QByteArrayE(
    QVulkanInstance *self,
    const QList<QByteArray> *extensions) {
  self->setExtensions(*extensions);
}

//  void QVulkanInstance::setApiVersion(const QVersionNumber &vulkanVersion)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance13setApiVersionERK14QVersionNumber(
    QVulkanInstance *self,
    const QVersionNumber *vulkanVersion) {
  self->setApiVersion(*vulkanVersion);
}

//  bool QVulkanInstance::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QVulkanInstance6createEv(QVulkanInstance *self) {
  return self->create();
}

//  void QVulkanInstance::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance7destroyEv(QVulkanInstance *self) {
  self->destroy();
}

//  bool QVulkanInstance::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QVulkanInstance7isValidEv(const QVulkanInstance *self) {
  return self->isValid();
}

//  VkResult QVulkanInstance::errorCode() const
extern "C" Q_DECL_EXPORT
VkResult *ritual_ZNK15QVulkanInstance9errorCodeEv(
    const QVulkanInstance *self) {
  return new VkResult(self->errorCode());
}

//  VkInstance QVulkanInstance::vkInstance() const
extern "C" Q_DECL_EXPORT
VkInstance *ritual_ZNK15QVulkanInstance10vkInstanceEv(
    const QVulkanInstance *self) {
  return new VkInstance(self->vkInstance());
}

//  Flags QVulkanInstance::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QVulkanInstance5flagsEv(const QVulkanInstance *self) {
  return static_cast<int>(self->flags().toInt());
}

//  QByteArrayList QVulkanInstance::layers() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK15QVulkanInstance6layersEv(
    const QVulkanInstance *self) {
  return new QList<QByteArray>(self->layers());
}

//  QByteArrayList QVulkanInstance::extensions() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK15QVulkanInstance10extensionsEv(
    const QVulkanInstance *self) {
  return new QList<QByteArray>(self->extensions());
}

//  QVersionNumber QVulkanInstance::apiVersion() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZNK15QVulkanInstance10apiVersionEv(
    const QVulkanInstance *self) {
  return new QVersionNumber(self->apiVersion());
}

//  PFN_vkVoidFunction QVulkanInstance::getInstanceProcAddr(const char *name)
extern "C" Q_DECL_EXPORT
PFN_vkVoidFunction *ritual_ZN15QVulkanInstance19getInstanceProcAddrEPKc(
    QVulkanInstance *self,
    const char *name) {
  return new PFN_vkVoidFunction(self->getInstanceProcAddr(name));
}


//  QVulkanFunctions *QVulkanInstance::functions() const
extern "C" Q_DECL_EXPORT
QVulkanFunctions *ritual_ZNK15QVulkanInstance9functionsEv(
    const QVulkanInstance *self) {
  return self->functions();
}

//  QVulkanDeviceFunctions *QVulkanInstance::deviceFunctions(VkDevice device)
extern "C" Q_DECL_EXPORT
QVulkanDeviceFunctions *ritual_ZN15QVulkanInstance15deviceFunctionsEP10VkDevice_T(
    QVulkanInstance *self,
    VkDevice device) {
  return self->deviceFunctions(device);
}

//  void QVulkanInstance::resetDeviceFunctions(VkDevice device)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance20resetDeviceFunctionsEP10VkDevice_T(
    QVulkanInstance *self,
    VkDevice device) {
  self->resetDeviceFunctions(device);
}

//  VkSurfaceKHR QVulkanInstance::surfaceForWindow(QWindow *window)
extern "C" Q_DECL_EXPORT
VkSurfaceKHR *ritual_ZN15QVulkanInstance16surfaceForWindowEP7QWindow(
    QWindow *window) {
  return new VkSurfaceKHR(QVulkanInstance::surfaceForWindow(window));
}

//  bool QVulkanInstance::supportsPresent(VkPhysicalDevice physicalDevice,
//      uint32_t queueFamilyIndex, QWindow *window)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QVulkanInstance15supportsPresentEP18VkPhysicalDevice_TjP7QWindow(
    QVulkanInstance *self,
    VkPhysicalDevice physicalDevice,
    uint32_t queueFamilyIndex,
    QWindow *window) {
  return self->supportsPresent(physicalDevice, queueFamilyIndex, window);
}

//  void QVulkanInstance::presentAboutToBeQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance22presentAboutToBeQueuedEP7QWindow(
    QVulkanInstance *self,
    QWindow *window) {
  self->presentAboutToBeQueued(window);
}

//  void QVulkanInstance::presentQueued(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance13presentQueuedEP7QWindow(
    QVulkanInstance *self,
    QWindow *window) {
  self->presentQueued(window);
}

//  void QVulkanInstance::installDebugOutputFilter(DebugFilter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance24installDebugOutputFilterEPFbj26VkDebugReportObjectTypeEXTmmiPKcS2_E(
    QVulkanInstance *self,
    void *filter) {
  self->installDebugOutputFilter(
      reinterpret_cast<QVulkanInstance::DebugFilter>(filter));
}

//  void QVulkanInstance::removeDebugOutputFilter(DebugFilter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance23removeDebugOutputFilterEPFbj26VkDebugReportObjectTypeEXTmmiPKcS2_E(
    QVulkanInstance *self,
    void *filter) {
  self->removeDebugOutputFilter(
      reinterpret_cast<QVulkanInstance::DebugFilter>(filter));
}

//  void QVulkanInstance::installDebugOutputFilter(DebugUtilsFilter filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance24installDebugOutputFilterESt8functionIFb6QFlagsINS_24DebugMessageSeverityFlagEES1_INS_20DebugMessageTypeFlagEEPKvEE(
    QVulkanInstance *self,
    const QVulkanInstance::DebugUtilsFilter *filter) {
  self->installDebugOutputFilter(*filter);
}

//  void QVulkanInstance::clearDebugOutputFilters()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QVulkanInstance23clearDebugOutputFiltersEv(
    QVulkanInstance *self) {
  self->clearDebugOutputFilters();
}

//  a QVulkanInfoVector<QVulkanLayer> a ritual of QVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVulkanInstance__QVulkanInfoVector_QVulkanLayer(
    QVulkanInfoVector<QVulkanLayer> *self) {
  delete self;
}

//  a QVulkanInfoVector<QVulkanExtension> a ritual of QVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVulkanInstance__QVulkanInfoVector_QVulkanExtension(
    QVulkanInfoVector<QVulkanExtension> *self) {
  delete self;
}

//  a VkResult a ritual of QVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVulkanInstance__VkResult(VkResult *self) {
  delete self;
}

//  a VkInstance a ritual of QVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVulkanInstance__VkInstance(VkInstance *self) {
  delete self;
}

//  a PFN_vkVoidFunction a ritual of QVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVulkanInstance__PFN_vkVoidFunction(
    PFN_vkVoidFunction *self) {
  delete self;
}

//  a VkSurfaceKHR a ritual of QVulkanInstance gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVulkanInstance__VkSurfaceKHR(VkSurfaceKHR *self) {
  delete self;
}

//  Written by hand on 2026-12-06, as are the rituals below it: a handle of
//  Vulkan crosses to Python as its whole number. A dispatchable handle, as
//  VkInstance, is a pointer on every system; a non-dispatchable one, as
//  VkSurfaceKHR, is a pointer where addresses have 64 bits and a uint64_t
//  where they have 32. The first form gives the number of a pointer, the
//  second that of a uint64_t; the compiler picks the one the system has.
//  VK_NULL_HANDLE is 0 either way.
template <typename T>
static unsigned long long cuteVulkanHandleNumber(T *handle) {
  return static_cast<unsigned long long>(
      reinterpret_cast<quintptr>(handle));
}

static unsigned long long cuteVulkanHandleNumber(uint64_t handle) {
  return static_cast<unsigned long long>(handle);
}

//  VkResult QVulkanInstance::errorCode() const, written by hand on
//  2026-12-06: VkResult is an enum of Vulkan, and crosses as its number
//  (VK_SUCCESS is 0, an error is below 0), where the ritual written for it
//  above gives the address of a copy Python has no way to read.
extern "C" Q_DECL_EXPORT
int ritual_cute_vulkan_error_code(const QVulkanInstance *self) {
  return static_cast<int>(self->errorCode());
}

//  VkInstance QVulkanInstance::vkInstance() const, written by hand on
//  2026-12-06: the handle crosses as its whole number, 0 for no instance.
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_vulkan_vk_instance(
    const QVulkanInstance *self) {
  return cuteVulkanHandleNumber(self->vkInstance());
}

//  VkSurfaceKHR QVulkanInstance::surfaceForWindow(QWindow *window), static,
//  written by hand on 2026-12-06: the handle crosses as its whole number,
//  0 where the window has no Vulkan surface.
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_vulkan_surface_for_window(QWindow *window) {
  return cuteVulkanHandleNumber(QVulkanInstance::surfaceForWindow(window));
}

//  PFN_vkVoidFunction QVulkanInstance::getInstanceProcAddr(const char
//  *name), written by hand on 2026-12-06: the function Qt finds crosses as
//  its address, as QOpenGLContext::getProcAddress does, where the ritual
//  written for it above gives the address of a copy of the pointer. Edited
//  on 2026-12-15: where Qt found no library of Vulkan, as the version null
//  says, Qt would call the function it did not find.
extern "C" Q_DECL_EXPORT
void *ritual_cute_vulkan_instance_proc_addr(
    QVulkanInstance *self,
    const char *name) {
  if (self->handle() && self->supportedApiVersion().isNull()) {
    return nullptr;
  }
  return reinterpret_cast<void *>(self->getInstanceProcAddr(name));
}

//  How many layers a QVulkanInfoVector<QVulkanLayer> holds, written by hand
//  on 2026-12-06: Python reads the list QVulkanInstance::supportedLayers()
//  gave, by its ritual above, into a list of Python, element by element.
extern "C" Q_DECL_EXPORT
long long ritual_cute_vulkan_layer_count(
    const QVulkanInfoVector<QVulkanLayer> *layers) {
  return static_cast<long long>(layers->size());
}

//  A copy of one layer of a QVulkanInfoVector<QVulkanLayer>, made for
//  Python, written by hand on 2026-12-06; see the ritual above. Python
//  owns the copy, and removes it by the destructor's ritual of QVulkanLayer.
extern "C" Q_DECL_EXPORT
QVulkanLayer *ritual_cute_vulkan_layer_at(
    const QVulkanInfoVector<QVulkanLayer> *layers,
    long long index) {
  return new QVulkanLayer(layers->at(static_cast<qsizetype>(index)));
}

//  How many extensions a QVulkanInfoVector<QVulkanExtension> holds, written
//  by hand on 2026-12-06: Python reads the list
//  QVulkanInstance::supportedExtensions() gave, by its ritual above, into a
//  list of Python, element by element.
extern "C" Q_DECL_EXPORT
long long ritual_cute_vulkan_extension_count(
    const QVulkanInfoVector<QVulkanExtension> *extensions) {
  return static_cast<long long>(extensions->size());
}

//  A copy of one extension of a QVulkanInfoVector<QVulkanExtension>, made
//  for Python, written by hand on 2026-12-06; see the ritual above. Python
//  owns the copy, and removes it by the destructor's ritual of
//  QVulkanExtension.
extern "C" Q_DECL_EXPORT
QVulkanExtension *ritual_cute_vulkan_extension_at(
    const QVulkanInfoVector<QVulkanExtension> *extensions,
    long long index) {
  return new QVulkanExtension(
      extensions->at(static_cast<qsizetype>(index)));
}

//  QPlatformVulkanInstance *QVulkanInstance::handle() const, written by hand
//  on 2026-12-15: what Qt's platform has behind the instance, or nothing.
extern "C" Q_DECL_EXPORT
QPlatformVulkanInstance *ritual_cute_vulkan_handle(
    const QVulkanInstance *self) {
  return self->handle();
}

//  Written by hand on 2026-12-15, as are the rituals below it: filters of
//  the messages of Vulkan that are functions of Python. Each is a number
//  Python knows its function by. C++ asks the one function of Python for
//  that, and tells another once Qt has removed the last copy of a filter.
//  Qt may do either after Python is gone, so it is handed the two functions
//  of C++ here, which call Python's only while there is one.
#include <atomic>
#include <memory>

typedef bool (*CuteFilterAsk)(void *, int, int, const void *);
typedef void (*CuteFilterDrop)(void *);
static std::atomic<CuteFilterAsk> cuteFilterAsk{nullptr};
static std::atomic<CuteFilterDrop> cuteFilterDrop{nullptr};

static bool cuteAskFilter(
    void *held, int severity, int type, const void *message) {
  const CuteFilterAsk ask = cuteFilterAsk.load();
  return ask ? ask(held, severity, type, message) : false;
}

static void cuteDropFilter(void *held) {
  if (const CuteFilterDrop drop = cuteFilterDrop.load()) {
    drop(held);
  }
}

//  takes the two functions of Python, or nothing as Python ends
extern "C" Q_DECL_EXPORT
void ritual_cute_vulkan_set_filter_functions(void *ask, void *drop) {
  cuteFilterAsk.store(reinterpret_cast<CuteFilterAsk>(ask));
  cuteFilterDrop.store(reinterpret_cast<CuteFilterDrop>(drop));
}

//  gives the address of the function of C++ a filter is asked by
extern "C" Q_DECL_EXPORT
void *ritual_cute_vulkan_filter_ask() {
  return reinterpret_cast<void *>(&cuteAskFilter);
}

//  gives the address of the function of C++ that lets go of a filter
extern "C" Q_DECL_EXPORT
void *ritual_cute_vulkan_filter_drop() {
  return reinterpret_cast<void *>(&cuteDropFilter);
}

//  void QVulkanInstance::installDebugOutputFilter(DebugUtilsFilter filter),
//  for the filter of a number
extern "C" Q_DECL_EXPORT
void ritual_cute_vulkan_install_filter(QVulkanInstance *self, void *held) {
  const std::shared_ptr<void> kept(held, cuteDropFilter);
  self->installDebugOutputFilter(QVulkanInstance::DebugUtilsFilter([kept](
      QVulkanInstance::DebugMessageSeverityFlags severity,
      QVulkanInstance::DebugMessageTypeFlags type,
      const void *message) {
    return cuteAskFilter(
        kept.get(), severity.toInt(), type.toInt(), message);
  }));
}

//  Reads what Qt hands a filter of the older form out of a message of
//  Vulkan: gives its text, and writes the first object it is about, 0 for
//  none, and its code.
extern "C" Q_DECL_EXPORT
const char *ritual_cute_vulkan_read_message(
    const void *message,
    unsigned long long *object,
    int *code) {
  const auto told =
      static_cast<const VkDebugUtilsMessengerCallbackDataEXT *>(message);
  *object = told->objectCount > 0 ? static_cast<unsigned long long>(
      told->pObjects[0].objectHandle) : 0;
  *code = static_cast<int>(told->messageIdNumber);
  return told->pMessage;
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)

//  the QMetaType of QVulkanInstance, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanInstance() {
  return new QMetaType(QMetaType::fromType<QVulkanInstance>());
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
