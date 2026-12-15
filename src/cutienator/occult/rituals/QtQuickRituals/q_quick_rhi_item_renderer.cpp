//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickrhiitem.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_quick_rhi_item_renderer_rhi, _color_texture and
//  _resolve_texture added, for QQuickRhiItemRenderer.rhi, colorTexture and
//  resolveTexture, which give a QRhi and a QRhiTexture, eldritch classes.
//  Kept as it is when RitualGenerator writes the file again. Edited by hand
//  on 2026-12-14: ritual_cute_quick_rhi_item_renderer_render_target,
//  _initialize and _render added: QQuickRhiItemRenderer.renderTarget gives a
//  QRhiRenderTarget, and 'initialize' and 'render' take a QRhiCommandBuffer,
//  eldritch classes. Edited by hand on 2026-12-15:
//  ritual_cute_quick_rhi_item_renderer_msaa_color_buffer and
//  _depth_stencil_buffer added: QQuickRhiItemRenderer.msaaColorBuffer and
//  depthStencilBuffer give a QRhiRenderBuffer, an eldritch class.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickrhiitem.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QQuickRhiItemRenderer that Python can take functions over in. Every QQuickRhiItemRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickRhiItemRendererCall0)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQQuickRhiItemRendererCall1)(const void *, QQuickRhiItem *, int *);
typedef void (*CuteQQuickRhiItemRendererCall2)(const void *, QRhiCommandBuffer *, int *);
class CuteQQuickRhiItemRenderer : public QQuickRhiItemRenderer {
public:
  using QQuickRhiItemRenderer::QQuickRhiItemRenderer;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QQuickRhiItemRenderer10initializeEP17QRhiCommandBuffer")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QQuickRhiItemRenderer11synchronizeEP13QQuickRhiItem")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QQuickRhiItemRenderer6renderEP17QRhiCommandBuffer")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QQuickRhiItemRenderer::initialize(QRhiCommandBuffer *cb)
  void initialize(QRhiCommandBuffer *cb) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickRhiItemRendererCall0 cuteCall = reinterpret_cast<CuteQQuickRhiItemRendererCall0>(taken[0]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickRhiItemRenderer::synchronize(QQuickRhiItem *item)
  void synchronize(QQuickRhiItem *item) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickRhiItemRendererCall1 cuteCall = reinterpret_cast<CuteQQuickRhiItemRendererCall1>(taken[1]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickRhiItemRenderer::render(QRhiCommandBuffer *cb)
  void render(QRhiCommandBuffer *cb) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickRhiItemRendererCall2 cuteCall = reinterpret_cast<CuteQQuickRhiItemRendererCall2>(taken[2]);
      cuteCall(this, cb, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QQuickRhiItemRenderer::QQuickRhiItemRenderer()
extern "C" Q_DECL_EXPORT
QQuickRhiItemRenderer *ritual_ZN21QQuickRhiItemRendererC1Ev() {
  return new CuteQQuickRhiItemRenderer();
}

//  QQuickRhiItemRenderer::~QQuickRhiItemRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickRhiItemRendererD1Ev(QQuickRhiItemRenderer *self) {
  delete self;
}

//  void QQuickRhiItemRenderer::synchronize(QQuickRhiItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickRhiItemRenderer11synchronizeEP13QQuickRhiItem(
    QQuickRhiItemRenderer *self,
    QQuickRhiItem *item) {
  self->synchronize(item);
}

//  void QQuickRhiItemRenderer::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickRhiItemRenderer6updateEv(QQuickRhiItemRenderer *self) {
  self->update();
}

//  a Python function taken by a CuteQQuickRhiItemRenderer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickRhiItemRenderer(
    QQuickRhiItemRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickRhiItemRenderer *>(self)->take(key, call);
}

//  the QMetaType of QQuickRhiItemRenderer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRhiItemRenderer() {
  return new QMetaType(QMetaType::fromType<QQuickRhiItemRenderer>());
}

//  QRhi *QQuickRhiItemRenderer::rhi() const
//  Added by hand on 2026-12-14: QRhi is an eldritch class, which Qt hands
//  out here.
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_quick_rhi_item_renderer_rhi(
    const QQuickRhiItemRenderer *self) {
  return self->rhi();
}

//  QRhiTexture *QQuickRhiItemRenderer::colorTexture() const
//  Added by hand on 2026-12-14: QRhiTexture is an eldritch class, which Qt
//  hands out here.
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_quick_rhi_item_renderer_color_texture(
    const QQuickRhiItemRenderer *self) {
  return self->colorTexture();
}

//  QRhiTexture *QQuickRhiItemRenderer::resolveTexture() const
//  Added by hand on 2026-12-14: QRhiTexture is an eldritch class, which Qt
//  hands out here.
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_quick_rhi_item_renderer_resolve_texture(
    const QQuickRhiItemRenderer *self) {
  return self->resolveTexture();
}

//  QRhiRenderTarget *QQuickRhiItemRenderer::renderTarget() const
//  Added by hand on 2026-12-14: QRhiRenderTarget is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_cute_quick_rhi_item_renderer_render_target(
    const QQuickRhiItemRenderer *self) {
  return self->renderTarget();
}

//  void QQuickRhiItemRenderer::initialize(QRhiCommandBuffer *cb), as the
//      class of the object has it
//  Added by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
//  which Qt takes here.
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_rhi_item_renderer_initialize(
    QQuickRhiItemRenderer *self,
    QRhiCommandBuffer *cb) {
  self->initialize(cb);
}

//  void QQuickRhiItemRenderer::render(QRhiCommandBuffer *cb), as the
//      class of the object has it
//  Added by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
//  which Qt takes here.
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_rhi_item_renderer_render(
    QQuickRhiItemRenderer *self,
    QRhiCommandBuffer *cb) {
  self->render(cb);
}

//  QRhiRenderBuffer *QQuickRhiItemRenderer::msaaColorBuffer() const
//  Added by hand on 2026-12-15: QRhiRenderBuffer is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_quick_rhi_item_renderer_msaa_color_buffer(
    const QQuickRhiItemRenderer *self) {
  return self->msaaColorBuffer();
}

//  QRhiRenderBuffer *QQuickRhiItemRenderer::depthStencilBuffer() const
//  Added by hand on 2026-12-15: QRhiRenderBuffer is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_quick_rhi_item_renderer_depth_stencil_buffer(
    const QQuickRhiItemRenderer *self) {
  return self->depthStencilBuffer();
}
