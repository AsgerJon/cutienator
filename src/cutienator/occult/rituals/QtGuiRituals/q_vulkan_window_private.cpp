//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qvulkanwindow_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan)
#include <QtGui/QtGui>
#include <QtGui/qvulkanwindow.h>
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qvulkanwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtGui/qpalette.h>
#include <QtCore/qrect.h>
#include <cstring>

//  A QVulkanWindowPrivate that Python can take functions over in. Every QVulkanWindowPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQVulkanWindowPrivateCall0)(const void *, int *);
typedef const QPalette * (*CuteQVulkanWindowPrivateCall1)(const void *, int *);
typedef void (*CuteQVulkanWindowPrivateCall2)(const void *, bool, int *);
typedef void (*CuteQVulkanWindowPrivateCall3)(const void *, int *);
typedef void (*CuteQVulkanWindowPrivateCall4)(const void *, int, int, int *);
typedef const QRectF * (*CuteQVulkanWindowPrivateCall5)(const void *, const QRectF *, int *);
typedef bool (*CuteQVulkanWindowPrivateCall6)(const void *, int *);
typedef bool (*CuteQVulkanWindowPrivateCall7)(const void *, int *);
typedef void (*CuteQVulkanWindowPrivateCall8)(const void *, QMouseEvent *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQVulkanWindowPrivateCall9)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQVulkanWindowPrivate : public QVulkanWindowPrivate {
public:
  using QVulkanWindowPrivate::QVulkanWindowPrivate;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QWindowPrivate13eventReceiverEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate13windowPaletteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate10setVisibleEb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16clearFocusObjectEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate30participatesInLastWindowClosedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate14treatAsVisibleEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QWindow *QWindowPrivate::eventReceiver()
  QWindow *eventReceiver() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall0 call = reinterpret_cast<CuteQVulkanWindowPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QWindowPrivate::eventReceiver();
  }

  //  QPalette QWindowPrivate::windowPalette() const
  QPalette windowPalette() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall1 call = reinterpret_cast<CuteQVulkanWindowPrivateCall1>(taken[1]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::windowPalette();
  }

  //  void QWindowPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[2]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall2 call = reinterpret_cast<CuteQVulkanWindowPrivateCall2>(taken[2]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWindowPrivate::setVisible(visible);
  }

  //  void QWindowPrivate::clearFocusObject()
  void clearFocusObject() override {
    if (taken[3]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall3 call = reinterpret_cast<CuteQVulkanWindowPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QWindowPrivate::clearFocusObject();
  }

  //  void QWindowPrivate::setFocusToTarget(FocusTarget a0, Qt::FocusReason
  //      a1)
  void setFocusToTarget(
      QWindowPrivate::FocusTarget a0,
      Qt::FocusReason a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall4 call = reinterpret_cast<CuteQVulkanWindowPrivateCall4>(taken[4]);
      call(this, static_cast<int>(a0), static_cast<int>(a1), &handled);
      if (handled) return;
    }
    QWindowPrivate::setFocusToTarget(a0, a1);
  }

  //  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
  //      const
  QRectF closestAcceptableGeometry(const QRectF &rect) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall5 call = reinterpret_cast<CuteQVulkanWindowPrivateCall5>(taken[5]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::closestAcceptableGeometry(rect);
  }

  //  bool QWindowPrivate::participatesInLastWindowClosed() const
  bool participatesInLastWindowClosed() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall6 call = reinterpret_cast<CuteQVulkanWindowPrivateCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::participatesInLastWindowClosed();
  }

  //  bool QWindowPrivate::treatAsVisible() const
  bool treatAsVisible() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall7 call = reinterpret_cast<CuteQVulkanWindowPrivateCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::treatAsVisible();
  }

  //  void QWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
  //      *event)
  void maybeSynthesizeContextMenuEvent(QMouseEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall8 call = reinterpret_cast<CuteQVulkanWindowPrivateCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWindowPrivate::maybeSynthesizeContextMenuEvent(event);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQVulkanWindowPrivateCall9 call = reinterpret_cast<CuteQVulkanWindowPrivateCall9>(taken[9]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QVulkanWindow *QVulkanWindowPrivate::q_func()
extern "C" Q_DECL_EXPORT
QVulkanWindow *ritual_ZN20QVulkanWindowPrivate6q_funcEv(
    QVulkanWindowPrivate *self) {
  return self->q_func();
}

//  const QVulkanWindow *QVulkanWindowPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QVulkanWindow *ritual_ZNK20QVulkanWindowPrivate6q_funcEv(
    const QVulkanWindowPrivate *self) {
  return self->q_func();
}

//  QVulkanWindowPrivate::~QVulkanWindowPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivateD1Ev(QVulkanWindowPrivate *self) {
  delete self;
}

//  void QVulkanWindowPrivate::ensureStarted()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate13ensureStartedEv(
    QVulkanWindowPrivate *self) {
  self->ensureStarted();
}

//  void QVulkanWindowPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate4initEv(QVulkanWindowPrivate *self) {
  self->init();
}

//  void QVulkanWindowPrivate::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate5resetEv(QVulkanWindowPrivate *self) {
  self->reset();
}

//  bool QVulkanWindowPrivate::createDefaultRenderPass()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QVulkanWindowPrivate23createDefaultRenderPassEv(
    QVulkanWindowPrivate *self) {
  return self->createDefaultRenderPass();
}

//  QSize QVulkanWindowPrivate::surfacePixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK20QVulkanWindowPrivate16surfacePixelSizeEv(
    const QVulkanWindowPrivate *self) {
  return new QSize(self->surfacePixelSize());
}

//  void QVulkanWindowPrivate::recreateSwapChain()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate17recreateSwapChainEv(
    QVulkanWindowPrivate *self) {
  self->recreateSwapChain();
}

//  uint32_t QVulkanWindowPrivate::chooseTransientImageMemType(VkImage img,
//      uint32_t startIndex)
extern "C" Q_DECL_EXPORT
uint32_t ritual_ZN20QVulkanWindowPrivate27chooseTransientImageMemTypeEP9VkImage_Tj(
    QVulkanWindowPrivate *self,
    VkImage img,
    uint32_t startIndex) {
  return self->chooseTransientImageMemType(img, startIndex);
}

//  bool QVulkanWindowPrivate::createTransientImage(VkFormat format,
//      VkImageUsageFlags usage, VkImageAspectFlags aspectMask, VkImage
//      *images, VkDeviceMemory *mem, VkImageView *views, int count)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QVulkanWindowPrivate20createTransientImageE8VkFormatjjPP9VkImage_TPP16VkDeviceMemory_TPP13VkImageView_Ti(
    QVulkanWindowPrivate *self,
    const VkFormat *format,
    VkImageUsageFlags usage,
    VkImageAspectFlags aspectMask,
    VkImage *images,
    VkDeviceMemory *mem,
    VkImageView *views,
    int count) {
  return self->createTransientImage(
      *format,
      usage,
      aspectMask,
      images,
      mem,
      views,
      count);
}

//  bool QVulkanWindowPrivate::createSwapChainResources()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QVulkanWindowPrivate24createSwapChainResourcesEv(
    QVulkanWindowPrivate *self) {
  return self->createSwapChainResources();
}

//  void QVulkanWindowPrivate::destroySwapChainResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate25destroySwapChainResourcesEv(
    QVulkanWindowPrivate *self) {
  self->destroySwapChainResources();
}

//  void QVulkanWindowPrivate::releaseSwapChain()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate16releaseSwapChainEv(
    QVulkanWindowPrivate *self) {
  self->releaseSwapChain();
}

//  void QVulkanWindowPrivate::beginFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate10beginFrameEv(
    QVulkanWindowPrivate *self) {
  self->beginFrame();
}

//  void QVulkanWindowPrivate::endFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate8endFrameEv(QVulkanWindowPrivate *self) {
  self->endFrame();
}

//  bool QVulkanWindowPrivate::checkDeviceLost(VkResult err)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QVulkanWindowPrivate15checkDeviceLostE8VkResult(
    QVulkanWindowPrivate *self,
    const VkResult *err) {
  return self->checkDeviceLost(*err);
}

//  bool QVulkanWindowPrivate::addReadback()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QVulkanWindowPrivate11addReadbackEv(
    QVulkanWindowPrivate *self) {
  return self->addReadback();
}

//  void QVulkanWindowPrivate::releaseReadbackResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate24releaseReadbackResourcesEv(
    QVulkanWindowPrivate *self) {
  self->releaseReadbackResources();
}

//  void QVulkanWindowPrivate::finishBlockingReadback()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate22finishBlockingReadbackEv(
    QVulkanWindowPrivate *self) {
  self->finishBlockingReadback();
}

//  a Python function taken by a CuteQVulkanWindowPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVulkanWindowPrivate(
    QVulkanWindowPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVulkanWindowPrivate *>(self)->take(key, call);
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#include <QtCore/qbytearray.h>
#include <QtGui/qimage.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qlist.h>

//  QVulkanWindowPrivate::QVulkanWindowPrivate()
extern "C" Q_DECL_EXPORT
QVulkanWindowPrivate *ritual_ZN20QVulkanWindowPrivateC1Ev() {
  return new CuteQVulkanWindowPrivate();
}

//  reads the data member Status QVulkanWindowPrivate::status
extern "C" Q_DECL_EXPORT
QVulkanWindowPrivate::Status ritual_get_20QVulkanWindowPrivate6status(
    QVulkanWindowPrivate *self) {
  return self->status;
}

//  writes the data member Status QVulkanWindowPrivate::status
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate6status(
    QVulkanWindowPrivate *self,
    QVulkanWindowPrivate::Status value) {
  self->status = value;
}

//  reads the data member QVulkanWindowRenderer *
//      QVulkanWindowPrivate::renderer
extern "C" Q_DECL_EXPORT
QVulkanWindowRenderer *ritual_get_20QVulkanWindowPrivate8renderer(
    QVulkanWindowPrivate *self) {
  return self->renderer;
}

//  writes the data member QVulkanWindowRenderer *
//      QVulkanWindowPrivate::renderer
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate8renderer(
    QVulkanWindowPrivate *self,
    QVulkanWindowRenderer *value) {
  self->renderer = value;
}

//  reads the data member QVulkanInstance * QVulkanWindowPrivate::inst
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_get_20QVulkanWindowPrivate4inst(
    QVulkanWindowPrivate *self) {
  return self->inst;
}

//  writes the data member QVulkanInstance * QVulkanWindowPrivate::inst
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate4inst(
    QVulkanWindowPrivate *self,
    QVulkanInstance *value) {
  self->inst = value;
}

//  reads the data member VkSurfaceKHR QVulkanWindowPrivate::surface
extern "C" Q_DECL_EXPORT
VkSurfaceKHR ritual_get_20QVulkanWindowPrivate7surface(
    QVulkanWindowPrivate *self) {
  return self->surface;
}

//  writes the data member VkSurfaceKHR QVulkanWindowPrivate::surface
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate7surface(
    QVulkanWindowPrivate *self,
    VkSurfaceKHR value) {
  self->surface = value;
}

//  reads the data member int QVulkanWindowPrivate::physDevIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20QVulkanWindowPrivate12physDevIndex(
    QVulkanWindowPrivate *self) {
  return self->physDevIndex;
}

//  writes the data member int QVulkanWindowPrivate::physDevIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate12physDevIndex(
    QVulkanWindowPrivate *self,
    int value) {
  self->physDevIndex = value;
}

//  reads the data member QVulkanWindow::Flags QVulkanWindowPrivate::flags
extern "C" Q_DECL_EXPORT
int ritual_get_20QVulkanWindowPrivate5flags(QVulkanWindowPrivate *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QVulkanWindow::Flags QVulkanWindowPrivate::flags
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate5flags(
    QVulkanWindowPrivate *self,
    int value) {
  self->flags = QFlags<QVulkanWindow::Flag>::fromInt(value);
}

//  reads the data member QByteArrayList
//      QVulkanWindowPrivate::requestedDevExtensions
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_20QVulkanWindowPrivate22requestedDevExtensions(
    QVulkanWindowPrivate *self) {
  return &self->requestedDevExtensions;
}

//  writes the data member QByteArrayList
//      QVulkanWindowPrivate::requestedDevExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate22requestedDevExtensions(
    QVulkanWindowPrivate *self,
    const QList<QByteArray> *value) {
  self->requestedDevExtensions = *value;
}

//  reads the data member VkDevice QVulkanWindowPrivate::dev
extern "C" Q_DECL_EXPORT
VkDevice ritual_get_20QVulkanWindowPrivate3dev(QVulkanWindowPrivate *self) {
  return self->dev;
}

//  writes the data member VkDevice QVulkanWindowPrivate::dev
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate3dev(
    QVulkanWindowPrivate *self,
    VkDevice value) {
  self->dev = value;
}

//  reads the data member QVulkanDeviceFunctions *
//      QVulkanWindowPrivate::devFuncs
extern "C" Q_DECL_EXPORT
QVulkanDeviceFunctions *ritual_get_20QVulkanWindowPrivate8devFuncs(
    QVulkanWindowPrivate *self) {
  return self->devFuncs;
}

//  writes the data member QVulkanDeviceFunctions *
//      QVulkanWindowPrivate::devFuncs
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate8devFuncs(
    QVulkanWindowPrivate *self,
    QVulkanDeviceFunctions *value) {
  self->devFuncs = value;
}

//  reads the data member uint32_t QVulkanWindowPrivate::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QVulkanWindowPrivate17gfxQueueFamilyIdx(
    QVulkanWindowPrivate *self) {
  return self->gfxQueueFamilyIdx;
}

//  writes the data member uint32_t QVulkanWindowPrivate::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate17gfxQueueFamilyIdx(
    QVulkanWindowPrivate *self,
    uint32_t value) {
  self->gfxQueueFamilyIdx = value;
}

//  reads the data member uint32_t QVulkanWindowPrivate::presQueueFamilyIdx
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QVulkanWindowPrivate18presQueueFamilyIdx(
    QVulkanWindowPrivate *self) {
  return self->presQueueFamilyIdx;
}

//  writes the data member uint32_t QVulkanWindowPrivate::presQueueFamilyIdx
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate18presQueueFamilyIdx(
    QVulkanWindowPrivate *self,
    uint32_t value) {
  self->presQueueFamilyIdx = value;
}

//  reads the data member VkQueue QVulkanWindowPrivate::gfxQueue
extern "C" Q_DECL_EXPORT
VkQueue ritual_get_20QVulkanWindowPrivate8gfxQueue(
    QVulkanWindowPrivate *self) {
  return self->gfxQueue;
}

//  writes the data member VkQueue QVulkanWindowPrivate::gfxQueue
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate8gfxQueue(
    QVulkanWindowPrivate *self,
    VkQueue value) {
  self->gfxQueue = value;
}

//  reads the data member VkQueue QVulkanWindowPrivate::presQueue
extern "C" Q_DECL_EXPORT
VkQueue ritual_get_20QVulkanWindowPrivate9presQueue(
    QVulkanWindowPrivate *self) {
  return self->presQueue;
}

//  writes the data member VkQueue QVulkanWindowPrivate::presQueue
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate9presQueue(
    QVulkanWindowPrivate *self,
    VkQueue value) {
  self->presQueue = value;
}

//  reads the data member VkCommandPool QVulkanWindowPrivate::cmdPool
extern "C" Q_DECL_EXPORT
VkCommandPool ritual_get_20QVulkanWindowPrivate7cmdPool(
    QVulkanWindowPrivate *self) {
  return self->cmdPool;
}

//  writes the data member VkCommandPool QVulkanWindowPrivate::cmdPool
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate7cmdPool(
    QVulkanWindowPrivate *self,
    VkCommandPool value) {
  self->cmdPool = value;
}

//  reads the data member VkCommandPool QVulkanWindowPrivate::presCmdPool
extern "C" Q_DECL_EXPORT
VkCommandPool ritual_get_20QVulkanWindowPrivate11presCmdPool(
    QVulkanWindowPrivate *self) {
  return self->presCmdPool;
}

//  writes the data member VkCommandPool QVulkanWindowPrivate::presCmdPool
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate11presCmdPool(
    QVulkanWindowPrivate *self,
    VkCommandPool value) {
  self->presCmdPool = value;
}

//  reads the data member uint32_t QVulkanWindowPrivate::hostVisibleMemIndex
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QVulkanWindowPrivate19hostVisibleMemIndex(
    QVulkanWindowPrivate *self) {
  return self->hostVisibleMemIndex;
}

//  writes the data member uint32_t QVulkanWindowPrivate::hostVisibleMemIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate19hostVisibleMemIndex(
    QVulkanWindowPrivate *self,
    uint32_t value) {
  self->hostVisibleMemIndex = value;
}

//  reads the data member uint32_t QVulkanWindowPrivate::deviceLocalMemIndex
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QVulkanWindowPrivate19deviceLocalMemIndex(
    QVulkanWindowPrivate *self) {
  return self->deviceLocalMemIndex;
}

//  writes the data member uint32_t QVulkanWindowPrivate::deviceLocalMemIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate19deviceLocalMemIndex(
    QVulkanWindowPrivate *self,
    uint32_t value) {
  self->deviceLocalMemIndex = value;
}

//  reads the data member PFN_vkCreateSwapchainKHR
//      QVulkanWindowPrivate::vkCreateSwapchainKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate20vkCreateSwapchainKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkCreateSwapchainKHR);
}

//  writes the data member PFN_vkCreateSwapchainKHR
//      QVulkanWindowPrivate::vkCreateSwapchainKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate20vkCreateSwapchainKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkCreateSwapchainKHR = reinterpret_cast<PFN_vkCreateSwapchainKHR>(value);
}

//  reads the data member PFN_vkDestroySwapchainKHR
//      QVulkanWindowPrivate::vkDestroySwapchainKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate21vkDestroySwapchainKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkDestroySwapchainKHR);
}

//  writes the data member PFN_vkDestroySwapchainKHR
//      QVulkanWindowPrivate::vkDestroySwapchainKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate21vkDestroySwapchainKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkDestroySwapchainKHR = reinterpret_cast<PFN_vkDestroySwapchainKHR>(value);
}

//  reads the data member PFN_vkGetSwapchainImagesKHR
//      QVulkanWindowPrivate::vkGetSwapchainImagesKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate23vkGetSwapchainImagesKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkGetSwapchainImagesKHR);
}

//  writes the data member PFN_vkGetSwapchainImagesKHR
//      QVulkanWindowPrivate::vkGetSwapchainImagesKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate23vkGetSwapchainImagesKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkGetSwapchainImagesKHR = reinterpret_cast<PFN_vkGetSwapchainImagesKHR>(value);
}

//  reads the data member PFN_vkAcquireNextImageKHR
//      QVulkanWindowPrivate::vkAcquireNextImageKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate21vkAcquireNextImageKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkAcquireNextImageKHR);
}

//  writes the data member PFN_vkAcquireNextImageKHR
//      QVulkanWindowPrivate::vkAcquireNextImageKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate21vkAcquireNextImageKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkAcquireNextImageKHR = reinterpret_cast<PFN_vkAcquireNextImageKHR>(value);
}

//  reads the data member PFN_vkQueuePresentKHR
//      QVulkanWindowPrivate::vkQueuePresentKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate17vkQueuePresentKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkQueuePresentKHR);
}

//  writes the data member PFN_vkQueuePresentKHR
//      QVulkanWindowPrivate::vkQueuePresentKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate17vkQueuePresentKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkQueuePresentKHR = reinterpret_cast<PFN_vkQueuePresentKHR>(value);
}

//  reads the data member PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
//      QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceCapabilitiesKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate41vkGetPhysicalDeviceSurfaceCapabilitiesKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkGetPhysicalDeviceSurfaceCapabilitiesKHR);
}

//  writes the data member PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
//      QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceCapabilitiesKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate41vkGetPhysicalDeviceSurfaceCapabilitiesKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkGetPhysicalDeviceSurfaceCapabilitiesKHR = reinterpret_cast<PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR>(value);
}

//  reads the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
//      QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceFormatsKHR
extern "C" Q_DECL_EXPORT
void *ritual_get_20QVulkanWindowPrivate36vkGetPhysicalDeviceSurfaceFormatsKHR(
    QVulkanWindowPrivate *self) {
  return reinterpret_cast<void *>(self->vkGetPhysicalDeviceSurfaceFormatsKHR);
}

//  writes the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
//      QVulkanWindowPrivate::vkGetPhysicalDeviceSurfaceFormatsKHR
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate36vkGetPhysicalDeviceSurfaceFormatsKHR(
    QVulkanWindowPrivate *self,
    void *value) {
  self->vkGetPhysicalDeviceSurfaceFormatsKHR = reinterpret_cast<PFN_vkGetPhysicalDeviceSurfaceFormatsKHR>(value);
}

//  reads the data member int QVulkanWindowPrivate::swapChainBufferCount
extern "C" Q_DECL_EXPORT
int ritual_get_20QVulkanWindowPrivate20swapChainBufferCount(
    QVulkanWindowPrivate *self) {
  return self->swapChainBufferCount;
}

//  writes the data member int QVulkanWindowPrivate::swapChainBufferCount
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate20swapChainBufferCount(
    QVulkanWindowPrivate *self,
    int value) {
  self->swapChainBufferCount = value;
}

//  reads the data member int QVulkanWindowPrivate::frameLag
extern "C" Q_DECL_EXPORT
int ritual_get_20QVulkanWindowPrivate8frameLag(QVulkanWindowPrivate *self) {
  return self->frameLag;
}

//  writes the data member int QVulkanWindowPrivate::frameLag
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate8frameLag(
    QVulkanWindowPrivate *self,
    int value) {
  self->frameLag = value;
}

//  reads the data member QSize QVulkanWindowPrivate::swapChainImageSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_20QVulkanWindowPrivate18swapChainImageSize(
    QVulkanWindowPrivate *self) {
  return &self->swapChainImageSize;
}

//  writes the data member QSize QVulkanWindowPrivate::swapChainImageSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate18swapChainImageSize(
    QVulkanWindowPrivate *self,
    const QSize *value) {
  self->swapChainImageSize = *value;
}

//  reads the data member VkSwapchainKHR QVulkanWindowPrivate::swapChain
extern "C" Q_DECL_EXPORT
VkSwapchainKHR ritual_get_20QVulkanWindowPrivate9swapChain(
    QVulkanWindowPrivate *self) {
  return self->swapChain;
}

//  writes the data member VkSwapchainKHR QVulkanWindowPrivate::swapChain
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate9swapChain(
    QVulkanWindowPrivate *self,
    VkSwapchainKHR value) {
  self->swapChain = value;
}

//  reads the data member bool
//      QVulkanWindowPrivate::swapChainSupportsReadBack
extern "C" Q_DECL_EXPORT
bool ritual_get_20QVulkanWindowPrivate25swapChainSupportsReadBack(
    QVulkanWindowPrivate *self) {
  return self->swapChainSupportsReadBack;
}

//  writes the data member bool
//      QVulkanWindowPrivate::swapChainSupportsReadBack
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate25swapChainSupportsReadBack(
    QVulkanWindowPrivate *self,
    bool value) {
  self->swapChainSupportsReadBack = value;
}

//  reads the data member VkDeviceMemory QVulkanWindowPrivate::msaaImageMem
extern "C" Q_DECL_EXPORT
VkDeviceMemory ritual_get_20QVulkanWindowPrivate12msaaImageMem(
    QVulkanWindowPrivate *self) {
  return self->msaaImageMem;
}

//  writes the data member VkDeviceMemory QVulkanWindowPrivate::msaaImageMem
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate12msaaImageMem(
    QVulkanWindowPrivate *self,
    VkDeviceMemory value) {
  self->msaaImageMem = value;
}

//  reads the data member uint32_t QVulkanWindowPrivate::currentImage
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QVulkanWindowPrivate12currentImage(
    QVulkanWindowPrivate *self) {
  return self->currentImage;
}

//  writes the data member uint32_t QVulkanWindowPrivate::currentImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate12currentImage(
    QVulkanWindowPrivate *self,
    uint32_t value) {
  self->currentImage = value;
}

//  reads the data member uint32_t QVulkanWindowPrivate::currentFrame
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_20QVulkanWindowPrivate12currentFrame(
    QVulkanWindowPrivate *self) {
  return self->currentFrame;
}

//  writes the data member uint32_t QVulkanWindowPrivate::currentFrame
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate12currentFrame(
    QVulkanWindowPrivate *self,
    uint32_t value) {
  self->currentFrame = value;
}

//  reads the data member VkRenderPass
//      QVulkanWindowPrivate::defaultRenderPass
extern "C" Q_DECL_EXPORT
VkRenderPass ritual_get_20QVulkanWindowPrivate17defaultRenderPass(
    QVulkanWindowPrivate *self) {
  return self->defaultRenderPass;
}

//  writes the data member VkRenderPass
//      QVulkanWindowPrivate::defaultRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate17defaultRenderPass(
    QVulkanWindowPrivate *self,
    VkRenderPass value) {
  self->defaultRenderPass = value;
}

//  reads the data member VkDeviceMemory QVulkanWindowPrivate::dsMem
extern "C" Q_DECL_EXPORT
VkDeviceMemory ritual_get_20QVulkanWindowPrivate5dsMem(
    QVulkanWindowPrivate *self) {
  return self->dsMem;
}

//  writes the data member VkDeviceMemory QVulkanWindowPrivate::dsMem
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate5dsMem(
    QVulkanWindowPrivate *self,
    VkDeviceMemory value) {
  self->dsMem = value;
}

//  reads the data member VkImage QVulkanWindowPrivate::dsImage
extern "C" Q_DECL_EXPORT
VkImage ritual_get_20QVulkanWindowPrivate7dsImage(
    QVulkanWindowPrivate *self) {
  return self->dsImage;
}

//  writes the data member VkImage QVulkanWindowPrivate::dsImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate7dsImage(
    QVulkanWindowPrivate *self,
    VkImage value) {
  self->dsImage = value;
}

//  reads the data member VkImageView QVulkanWindowPrivate::dsView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_20QVulkanWindowPrivate6dsView(
    QVulkanWindowPrivate *self) {
  return self->dsView;
}

//  writes the data member VkImageView QVulkanWindowPrivate::dsView
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate6dsView(
    QVulkanWindowPrivate *self,
    VkImageView value) {
  self->dsView = value;
}

//  reads the data member bool QVulkanWindowPrivate::framePending
extern "C" Q_DECL_EXPORT
bool ritual_get_20QVulkanWindowPrivate12framePending(
    QVulkanWindowPrivate *self) {
  return self->framePending;
}

//  writes the data member bool QVulkanWindowPrivate::framePending
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate12framePending(
    QVulkanWindowPrivate *self,
    bool value) {
  self->framePending = value;
}

//  reads the data member bool QVulkanWindowPrivate::frameGrabbing
extern "C" Q_DECL_EXPORT
bool ritual_get_20QVulkanWindowPrivate13frameGrabbing(
    QVulkanWindowPrivate *self) {
  return self->frameGrabbing;
}

//  writes the data member bool QVulkanWindowPrivate::frameGrabbing
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate13frameGrabbing(
    QVulkanWindowPrivate *self,
    bool value) {
  self->frameGrabbing = value;
}

//  reads the data member QImage QVulkanWindowPrivate::frameGrabTargetImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_20QVulkanWindowPrivate20frameGrabTargetImage(
    QVulkanWindowPrivate *self) {
  return &self->frameGrabTargetImage;
}

//  writes the data member QImage QVulkanWindowPrivate::frameGrabTargetImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate20frameGrabTargetImage(
    QVulkanWindowPrivate *self,
    const QImage *value) {
  self->frameGrabTargetImage = *value;
}

//  reads the data member VkImage QVulkanWindowPrivate::frameGrabImage
extern "C" Q_DECL_EXPORT
VkImage ritual_get_20QVulkanWindowPrivate14frameGrabImage(
    QVulkanWindowPrivate *self) {
  return self->frameGrabImage;
}

//  writes the data member VkImage QVulkanWindowPrivate::frameGrabImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14frameGrabImage(
    QVulkanWindowPrivate *self,
    VkImage value) {
  self->frameGrabImage = value;
}

//  reads the data member VkDeviceMemory
//      QVulkanWindowPrivate::frameGrabImageMem
extern "C" Q_DECL_EXPORT
VkDeviceMemory ritual_get_20QVulkanWindowPrivate17frameGrabImageMem(
    QVulkanWindowPrivate *self) {
  return self->frameGrabImageMem;
}

//  writes the data member VkDeviceMemory
//      QVulkanWindowPrivate::frameGrabImageMem
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate17frameGrabImageMem(
    QVulkanWindowPrivate *self,
    VkDeviceMemory value) {
  self->frameGrabImageMem = value;
}

//  reads the data member QMatrix4x4 QVulkanWindowPrivate::m_clipCorrect
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_20QVulkanWindowPrivate13m_clipCorrect(
    QVulkanWindowPrivate *self) {
  return &self->m_clipCorrect;
}

//  writes the data member QMatrix4x4 QVulkanWindowPrivate::m_clipCorrect
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate13m_clipCorrect(
    QVulkanWindowPrivate *self,
    const QMatrix4x4 *value) {
  self->m_clipCorrect = *value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QVulkanWindowPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanWindowPrivate() {
  return new QMetaType(QMetaType::fromType<QVulkanWindowPrivate>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
