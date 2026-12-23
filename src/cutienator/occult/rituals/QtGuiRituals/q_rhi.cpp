//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhi, an eldritch class. Qt declares it in 'rhi/qrhi.h' and hands
//  out its objects through public functions, as 'QQuickWindow::rhi()'.
//  The dev tooling writes no ritual file for a class of that folder. The
//  end of a QRhi Qt removes, 'ritual_cute_rhi_watch', and how far Qt is
//  with its cleanup functions were written by hand on 2026-12-22.
#include <QtGui/rhi/qrhi.h>
#include <QtGui/rhi/qrhi_platform.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <QtCore/qsize.h>
#include <QtCore/qthread.h>
#include <memory>

//  What goes with a QRhi Python made: the thread it was made on, and what
//  Python keeps for it, the surface it draws onto and the like, which
//  'drop' lets go of once the QRhi is gone.
struct CuteRhiKept {
  QPointer<QThread> thread;
  void (*drop)(void *);
  void *held;
};

//  That of every QRhi Python made which is not gone, and the guard of it:
//  Python makes and lets go of a QRhi on any thread.
static QMutex cuteRhiGuard;
static QHash<QRhi *, CuteRhiKept> &cuteRhiKept() {
  static auto *all = new QHash<QRhi *, CuteRhiKept>;
  return *all;
}

//  static QRhi *QRhi::create(Implementation impl, QRhiInitParams *params,
//      Flags flags, QRhiNativeHandles *importDevice, QRhiAdapter *adapter)
//  Qt reads 'params', 'importDevice' and 'adapter' as what the backend
//  'impl' names has for them, and only before it returns; with no adapter
//  this is Qt's 'create' of four arguments. Python hands the number of what
//  it keeps for the QRhi, 'held', and the function that lets go of it,
//  'drop', which is called once the QRhi is gone, and never where none was
//  made.
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_rhi_create(
    int impl,
    QRhiInitParams *params,
    int flags,
    QRhiNativeHandles *importDevice,
    QRhiAdapter *adapter,
    void (*drop)(void *),
    void *held) {
  QRhi *self = QRhi::create(
      static_cast<QRhi::Implementation>(impl), params,
      QRhi::Flags::fromInt(flags), importDevice, adapter);
  if (self) {
    const QMutexLocker locker(&cuteRhiGuard);
    cuteRhiKept().insert(self, {QThread::currentThread(), drop, held});
  }
  return self;
}

//  QRhi::~QRhi(), for a QRhi Python made with 'create'
//  Python lets go of it on whatever thread its collector runs, and an OpenGL
//  context is made current on its own thread alone: Qt ends the program
//  elsewhere. So one that draws by OpenGL is removed by the loop of events
//  of the thread it was made on, as an object removed by 'deleteLater' is.
//  Where that thread is gone no one can remove it, and it stays.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_drop(QRhi *self) {
  CuteRhiKept kept;
  {
    const QMutexLocker locker(&cuteRhiGuard);
    kept = cuteRhiKept().take(self);
  }
  const auto remove = [self, kept]() {
    delete self;
    kept.drop(kept.held);
  };
  if (self->backend() != QRhi::OpenGLES2
      || kept.thread == QThread::currentThread()) {
    remove();
    return;
  }
  if (!kept.thread)
    return;
  QObject *last = new QObject;
  QObject::connect(last, &QObject::destroyed, remove);
  last->moveToThread(kept.thread);
  last->deleteLater();
}

//  Implementation QRhi::backend() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_backend(const QRhi *self) {
  return static_cast<int>(self->backend());
}

//  const char *QRhi::backendName() const
extern "C" Q_DECL_EXPORT
const char *ritual_cute_rhi_backend_name(const QRhi *self) {
  return self->backendName();
}

//  static const char *QRhi::backendName(Implementation impl)
extern "C" Q_DECL_EXPORT
const char *ritual_cute_rhi_backend_name_of(int impl) {
  return QRhi::backendName(static_cast<QRhi::Implementation>(impl));
}

//  QThread *QRhi::thread() const
extern "C" Q_DECL_EXPORT
QThread *ritual_cute_rhi_thread(const QRhi *self) {
  return self->thread();
}

//  QRhiTexture *QRhi::newTexture(QRhiTexture::Format format, const QSize
//      &pixelSize, int sampleCount, QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_new_texture(
    QRhi *self,
    int format,
    const QSize *pixelSize,
    int sampleCount,
    int flags) {
  return self->newTexture(
      static_cast<QRhiTexture::Format>(format), *pixelSize, sampleCount,
      QRhiTexture::Flags::fromInt(flags));
}

//  QRhiTexture *QRhi::newTexture(QRhiTexture::Format format, int width,
//      int height, int depth, int sampleCount, QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_new_texture_3d(
    QRhi *self,
    int format,
    int width,
    int height,
    int depth,
    int sampleCount,
    int flags) {
  return self->newTexture(
      static_cast<QRhiTexture::Format>(format), width, height, depth,
      sampleCount, QRhiTexture::Flags::fromInt(flags));
}

//  QRhiTexture *QRhi::newTextureArray(QRhiTexture::Format format, int
//      arraySize, const QSize &pixelSize, int sampleCount,
//      QRhiTexture::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_rhi_new_texture_array(
    QRhi *self,
    int format,
    int arraySize,
    const QSize *pixelSize,
    int sampleCount,
    int flags) {
  return self->newTextureArray(
      static_cast<QRhiTexture::Format>(format), arraySize, *pixelSize,
      sampleCount, QRhiTexture::Flags::fromInt(flags));
}

//  bool QRhi::isRecordingFrame() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_recording_frame(const QRhi *self) {
  return self->isRecordingFrame();
}

//  int QRhi::currentFrameSlot() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_current_frame_slot(const QRhi *self) {
  return self->currentFrameSlot();
}

//  QRhi::FrameOpResult QRhi::finish()
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_finish(QRhi *self) {
  return static_cast<int>(self->finish());
}

//  QRhiResourceUpdateBatch *QRhi::nextResourceUpdateBatch()
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_cute_rhi_next_resource_update_batch(
    QRhi *self) {
  return self->nextResourceUpdateBatch();
}

//  QList<int> QRhi::supportedSampleCounts() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_cute_rhi_supported_sample_counts(const QRhi *self) {
  return new QList<int>(self->supportedSampleCounts());
}

//  int QRhi::ubufAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_ubuf_alignment(const QRhi *self) {
  return self->ubufAlignment();
}

//  int QRhi::ubufAligned(int v) const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_ubuf_aligned(const QRhi *self, int v) {
  return self->ubufAligned(v);
}

//  static int QRhi::mipLevelsForSize(const QSize &size)
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_mip_levels_for_size(const QSize *size) {
  return QRhi::mipLevelsForSize(*size);
}

//  static QSize QRhi::sizeForMipLevel(int mipLevel, const QSize
//      &baseLevelSize)
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_size_for_mip_level(
    int mipLevel,
    const QSize *baseLevelSize) {
  return new QSize(QRhi::sizeForMipLevel(mipLevel, *baseLevelSize));
}

//  bool QRhi::isYUpInFramebuffer() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_y_up_in_framebuffer(const QRhi *self) {
  return self->isYUpInFramebuffer();
}

//  bool QRhi::isYUpInNDC() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_y_up_in_ndc(const QRhi *self) {
  return self->isYUpInNDC();
}

//  bool QRhi::isClipDepthZeroToOne() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_clip_depth_zero_to_one(const QRhi *self) {
  return self->isClipDepthZeroToOne();
}

//  QMatrix4x4 QRhi::clipSpaceCorrMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_rhi_clip_space_corr_matrix(const QRhi *self) {
  return new QMatrix4x4(self->clipSpaceCorrMatrix());
}

//  bool QRhi::isTextureFormatSupported(QRhiTexture::Format format,
//      QRhiTexture::Flags flags) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_texture_format_supported(
    const QRhi *self,
    int format,
    int flags) {
  return self->isTextureFormatSupported(
      static_cast<QRhiTexture::Format>(format),
      QRhiTexture::Flags::fromInt(flags));
}

//  bool QRhi::isFeatureSupported(QRhi::Feature feature) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_feature_supported(const QRhi *self, int feature) {
  return self->isFeatureSupported(static_cast<QRhi::Feature>(feature));
}

//  int QRhi::resourceLimit(ResourceLimit limit) const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_resource_limit(const QRhi *self, int limit) {
  return self->resourceLimit(static_cast<QRhi::ResourceLimit>(limit));
}

//  bool QRhi::makeThreadLocalNativeContextCurrent()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_make_thread_local_native_context_current(QRhi *self) {
  return self->makeThreadLocalNativeContextCurrent();
}

//  void QRhi::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_release_cached_resources(QRhi *self) {
  self->releaseCachedResources();
}

//  bool QRhi::isDeviceLost() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_is_device_lost(const QRhi *self) {
  return self->isDeviceLost();
}

//  QByteArray QRhi::pipelineCacheData()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_rhi_pipeline_cache_data(QRhi *self) {
  return new QByteArray(self->pipelineCacheData());
}

//  void QRhi::setPipelineCacheData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_pipeline_cache_data(
    QRhi *self,
    const QByteArray *data) {
  self->setPipelineCacheData(*data);
}

//  QRhiBuffer *QRhi::newBuffer(QRhiBuffer::Type type,
//      QRhiBuffer::UsageFlags usage, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_cute_rhi_new_buffer(
    QRhi *self,
    int type,
    int usage,
    quint32 size) {
  return self->newBuffer(
      static_cast<QRhiBuffer::Type>(type),
      QRhiBuffer::UsageFlags::fromInt(usage), size);
}

//  QRhiGraphicsPipeline *QRhi::newGraphicsPipeline()
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_cute_rhi_new_graphics_pipeline(QRhi *self) {
  return self->newGraphicsPipeline();
}

//  QRhiShaderResourceBindings *QRhi::newShaderResourceBindings()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_cute_rhi_new_shader_resource_bindings(
    QRhi *self) {
  return self->newShaderResourceBindings();
}

//  QRhiSampler *QRhi::newSampler(QRhiSampler::Filter magFilter,
//      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
//      QRhiSampler::AddressMode addressU, QRhiSampler::AddressMode
//      addressV, QRhiSampler::AddressMode addressW)
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_cute_rhi_new_sampler(
    QRhi *self,
    int magFilter,
    int minFilter,
    int mipmapMode,
    int addressU,
    int addressV,
    int addressW) {
  return self->newSampler(
      static_cast<QRhiSampler::Filter>(magFilter),
      static_cast<QRhiSampler::Filter>(minFilter),
      static_cast<QRhiSampler::Filter>(mipmapMode),
      static_cast<QRhiSampler::AddressMode>(addressU),
      static_cast<QRhiSampler::AddressMode>(addressV),
      static_cast<QRhiSampler::AddressMode>(addressW));
}

//  QList<QSize> QRhi::supportedShadingRates(int sampleCount) const
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_cute_rhi_supported_shading_rates(
    const QRhi *self,
    int sampleCount) {
  return new QList<QSize>(self->supportedShadingRates(sampleCount));
}

//  How far Qt is with the cleanup functions of a QRhi: it has not begun; it
//  runs one a program added without a key; or it has begun, and may be
//  running any other. Qt walks those without a key first, then those with
//  one, and a function added to or taken out of the list it is walking ends
//  the program.
enum class CuteRhiStage { Open, Plain, Closing };

//  That of every QRhi whose end Python is told of, by
//  'ritual_cute_rhi_watch', which is not gone. The guard is that above.
static QHash<QRhi *, CuteRhiStage> &cuteRhiStages() {
  static auto *all = new QHash<QRhi *, CuteRhiStage>;
  return *all;
}

static void cuteRhiStageIs(QRhi *self, CuteRhiStage stage) {
  const QMutexLocker locker(&cuteRhiGuard);
  const auto found = cuteRhiStages().find(self);
  if (found != cuteRhiStages().end())
    *found = stage;
}

//  Whether the list of functions without a key, or that of those with one,
//  may be changed now.
static bool cuteRhiMayChange(QRhi *self, bool keyed) {
  const QMutexLocker locker(&cuteRhiGuard);
  const CuteRhiStage stage =
      cuteRhiStages().value(self, CuteRhiStage::Open);
  return stage == CuteRhiStage::Open
      || (keyed && stage == CuteRhiStage::Plain);
}

//  What tells our function from every other under a key: its own address.
static const char cuteRhiKey = 0;

//  Tells Python of the end of a QRhi, by the two functions 'QRhi::
//  addCleanupCallback(const CleanupCallback &callback)' and 'QRhi::
//  addCleanupCallback(const void *key, const CleanupCallback &callback)':
//  'ended' is called with the QRhi once Qt has run the last cleanup function
//  of it, those of the program among them, and before it removes anything.
//  Neither of the two functors does more than hold 'last', and Qt lets go of
//  the second together with all it holds under a key, after it ran them. The
//  first adds the second only as Qt calls it, so that this may be called
//  while Qt walks those with a key too, as in the 'releaseResources' of a
//  QRhiWidget: Qt lets go of it with the QRhi then.
//  Gives false, and does nothing, on another thread than that of the QRhi,
//  which may be changing the same lists, but for 'anyThread'. Gives true
//  where it was called for this QRhi before.
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_watch(
    QRhi *self, void (*ended)(void *), bool anyThread) {
  if (!anyThread && self->thread() != QThread::currentThread())
    return false;
  {
    const QMutexLocker locker(&cuteRhiGuard);
    if (cuteRhiStages().contains(self))
      return true;
    cuteRhiStages().insert(self, CuteRhiStage::Open);
  }
  const std::shared_ptr<QRhi> last(self, [ended](QRhi *gone) {
    {
      const QMutexLocker locker(&cuteRhiGuard);
      cuteRhiStages().remove(gone);
    }
    ended(gone);
  });
  self->addCleanupCallback([last](QRhi *rhi) {
    cuteRhiStageIs(rhi, CuteRhiStage::Closing);
    rhi->addCleanupCallback(&cuteRhiKey, [last](QRhi *) {});
  });
  return true;
}

//  void QRhi::addCleanupCallback(const CleanupCallback &callback), with a
//  functor of C++ around two functions of C that Python hands over. Qt
//  calls the functor as the QRhi is removed: 'call' gets 'held' and the
//  QRhi, which is still whole then. Qt keeps the functor until then, and
//  Python its function as long: 'drop' is called with 'held' when the
//  last copy of the functor goes, called or not. The shared pointer counts
//  the copies, as C++ copies a functor on its way in.
//  Gives false, and adds nothing, where Qt has begun to call the functions
//  of the QRhi; see 'CuteRhiStage'. The QRhi was handed to
//  'ritual_cute_rhi_watch' before.
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_add_cleanup_callback(
    QRhi *self,
    void (*call)(void *, QRhi *),
    void (*drop)(void *),
    void *held) {
  if (!cuteRhiMayChange(self, false))
    return false;
  const std::shared_ptr<void> kept(held, drop);
  self->addCleanupCallback([call, kept](QRhi *rhi) {
    cuteRhiStageIs(rhi, CuteRhiStage::Plain);
    call(kept.get(), rhi);
    cuteRhiStageIs(rhi, CuteRhiStage::Closing);
  });
  return true;
}

//  void QRhi::addCleanupCallback(const void *key, const CleanupCallback
//      &callback); see 'ritual_cute_rhi_add_cleanup_callback'. Qt reads
//  nothing at 'key': it tells the functors apart by it. A functor Qt held
//  under the same key goes as this one takes its place.
//  Gives false, and adds nothing, where Qt has begun to call the functions
//  of the QRhi, but for inside one the program added without a key: Qt
//  comes to those with a key after it.
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_add_keyed_cleanup_callback(
    QRhi *self,
    const void *key,
    void (*call)(void *, QRhi *),
    void (*drop)(void *),
    void *held) {
  if (!cuteRhiMayChange(self, true))
    return false;
  const std::shared_ptr<void> kept(held, drop);
  self->addCleanupCallback(key, [call, kept](QRhi *rhi) {
    cuteRhiStageIs(rhi, CuteRhiStage::Closing);
    call(kept.get(), rhi);
  });
  return true;
}

//  void QRhi::removeCleanupCallback(const void *key)
//  Gives false, and does nothing, where
//  'ritual_cute_rhi_add_keyed_cleanup_callback' does.
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_remove_cleanup_callback(QRhi *self, const void *key) {
  if (!cuteRhiMayChange(self, true))
    return false;
  self->removeCleanupCallback(key);
  return true;
}

//  QRhiRenderBuffer *QRhi::newRenderBuffer(QRhiRenderBuffer::Type type,
//      const QSize &pixelSize, int sampleCount, QRhiRenderBuffer::Flags
//      flags, QRhiTexture::Format backingFormatHint)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_rhi_new_render_buffer(
    QRhi *self,
    int type,
    const QSize *pixelSize,
    int sampleCount,
    int flags,
    int backingFormatHint) {
  return self->newRenderBuffer(
      static_cast<QRhiRenderBuffer::Type>(type), *pixelSize, sampleCount,
      QRhiRenderBuffer::Flags::fromInt(flags),
      static_cast<QRhiTexture::Format>(backingFormatHint));
}

//  QRhiShadingRateMap *QRhi::newShadingRateMap()
//  Gives no object where the backend has none, as the Null backend.
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_cute_rhi_new_shading_rate_map(QRhi *self) {
  return self->newShadingRateMap();
}

//  QRhiTextureRenderTarget *QRhi::newTextureRenderTarget(const
//      QRhiTextureRenderTargetDescription &desc,
//      QRhiTextureRenderTarget::Flags flags)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_cute_rhi_new_texture_render_target(
    QRhi *self,
    const QRhiTextureRenderTargetDescription *desc,
    int flags) {
  return self->newTextureRenderTarget(
      *desc, QRhiTextureRenderTarget::Flags::fromInt(flags));
}

//  FrameOpResult QRhi::beginOffscreenFrame(QRhiCommandBuffer **cb,
//      BeginFrameFlags flags)
//  Python hands the address of a place for one address. It is empty before
//  the call, as Qt writes nothing there when it begins no frame.
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_begin_offscreen_frame(
    QRhi *self,
    QRhiCommandBuffer **cb,
    int flags) {
  *cb = nullptr;
  return static_cast<int>(self->beginOffscreenFrame(
      cb, QRhi::BeginFrameFlags::fromInt(flags)));
}

//  FrameOpResult QRhi::endOffscreenFrame(EndFrameFlags flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_end_offscreen_frame(QRhi *self, int flags) {
  return static_cast<int>(self->endOffscreenFrame(
      QRhi::EndFrameFlags::fromInt(flags)));
}

//  QRhiSwapChain *QRhi::newSwapChain()
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_cute_rhi_new_swap_chain(QRhi *self) {
  return self->newSwapChain();
}

//  FrameOpResult QRhi::beginFrame(QRhiSwapChain *swapChain, BeginFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_begin_frame(
    QRhi *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return static_cast<int>(self->beginFrame(
      swapChain, QRhi::BeginFrameFlags::fromInt(flags)));
}

//  FrameOpResult QRhi::endFrame(QRhiSwapChain *swapChain, EndFrameFlags
//      flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_end_frame(
    QRhi *self,
    QRhiSwapChain *swapChain,
    int flags) {
  return static_cast<int>(self->endFrame(
      swapChain, QRhi::EndFrameFlags::fromInt(flags)));
}

//  static QRhiSwapChainProxyData QRhi::updateSwapChainProxyData(
//      Implementation impl, QWindow *window)
extern "C" Q_DECL_EXPORT
QRhiSwapChainProxyData *ritual_cute_rhi_update_swap_chain_proxy_data(
    int impl,
    QWindow *window) {
  return new QRhiSwapChainProxyData(QRhi::updateSwapChainProxyData(
      static_cast<QRhi::Implementation>(impl), window));
}

//  QRhiComputePipeline *QRhi::newComputePipeline()
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_cute_rhi_new_compute_pipeline(QRhi *self) {
  return self->newComputePipeline();
}

//  QRhiDriverInfo QRhi::driverInfo() const
//  The name has a 'get' in it, as 'ritual_cute_rhi_driver_info_' begins
//  those of QRhiDriverInfo itself.
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_cute_rhi_get_driver_info(const QRhi *self) {
  return new QRhiDriverInfo(self->driverInfo());
}

//  QRhiStats QRhi::statistics() const
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_cute_rhi_statistics(const QRhi *self) {
  return new QRhiStats(self->statistics());
}

//  static bool QRhi::probe(Implementation impl, QRhiInitParams *params)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_probe(int impl, QRhiInitParams *params) {
  return QRhi::probe(static_cast<QRhi::Implementation>(impl), params);
}

//  const QRhiNativeHandles *QRhi::nativeHandles()
//  Gives where the struct is inside the QRhi. The name has a 'get' in it,
//  as 'ritual_cute_rhi_native_handles_' begins those of QRhiNativeHandles
//  itself.
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_cute_rhi_get_native_handles(QRhi *self) {
  return self->nativeHandles();
}

//  void QRhi::setQueueSubmitParams(QRhiNativeHandles *params)
//  Vulkan alone heeds it, and reads 'params' as a
//  QRhiVulkanQueueSubmitParams without looking, before it returns; Python
//  hands over nothing else. Every other backend does nothing.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_queue_submit_params(
    QRhi *self,
    QRhiNativeHandles *params) {
  self->setQueueSubmitParams(params);
}

//  static AdapterList QRhi::enumerateAdapters(Implementation impl,
//      QRhiInitParams *params, QRhiNativeHandles *nativeHandles)
//  Gives a copy of Qt's list, which Python reads with the three rituals
//  below. The adapters in it are the caller's.
extern "C" Q_DECL_EXPORT
QRhi::AdapterList *ritual_cute_rhi_enumerate_adapters(
    int impl,
    QRhiInitParams *params,
    QRhiNativeHandles *nativeHandles) {
  return new QRhi::AdapterList(QRhi::enumerateAdapters(
      static_cast<QRhi::Implementation>(impl), params, nativeHandles));
}

//  how many adapters a list holds
extern "C" Q_DECL_EXPORT
long long ritual_cute_rhi_adapters_count(const QRhi::AdapterList *self) {
  return static_cast<long long>(self->size());
}

//  one adapter of a list
extern "C" Q_DECL_EXPORT
QRhiAdapter *ritual_cute_rhi_adapters_at(
    const QRhi::AdapterList *self,
    long long index) {
  return self->at(static_cast<qsizetype>(index));
}

//  removes a list, and none of the adapters it holds
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_adapters_drop(QRhi::AdapterList *self) {
  delete self;
}
