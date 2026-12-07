//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvaspainteritemrenderer.h, Qt 6.12.0. Changes made
//  here are lost. Edited by hand on 2026-12-06:
//  ritual_cute_canvas_painter_item_renderer_grab_canvas, for
//  QCanvasPainterItemRenderer.grabCanvas, with the three lines bringing in
//  QObject, QImage and std::shared_ptr for it.
#include <QtCanvasPainter/qtcanvaspainterglobal.h>
#if 1
#include <QtCanvasPainter/QtCanvasPainter>
#include <QtCanvasPainter/qcanvaspainteritemrenderer.h>
#include <QtGui/qcolor.h>
#include <QtCanvasPainter/qcanvasoffscreencanvas.h>
#include <QtCore/qobject.h>
#include <QtGui/qimage.h>
#include <cstring>
#include <memory>

//  Only a class built on QCanvasPainterItemRenderer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQCanvasPainterItemRenderer : QCanvasPainterItemRenderer {
  using QCanvasPainterItemRenderer::initializeResources;
  using QCanvasPainterItemRenderer::prePaint;
  using QCanvasPainterItemRenderer::paint;
  using QCanvasPainterItemRenderer::synchronizeData;
  using QCanvasPainterItemRenderer::initialize;
  using QCanvasPainterItemRenderer::render;
  using QCanvasPainterItemRenderer::synchronize;
};

//  A QCanvasPainterItemRenderer that Python can take functions over in. Every QCanvasPainterItemRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQCanvasPainterItemRendererCall0)(const void *, QCanvasPainter *, int *);
typedef void (*CuteQCanvasPainterItemRendererCall1)(const void *, QCanvasPainter *, int *);
typedef void (*CuteQCanvasPainterItemRendererCall2)(const void *, QCanvasPainter *, int *);
typedef void (*CuteQCanvasPainterItemRendererCall3)(const void *, QCanvasPainterItem *, int *);
typedef void (*CuteQCanvasPainterItemRendererCall4)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQCanvasPainterItemRendererCall5)(const void *, QRhiCommandBuffer *, int *);
typedef void (*CuteQCanvasPainterItemRendererCall6)(const void *, QQuickRhiItem *, int *);
class CuteQCanvasPainterItemRenderer : public QCanvasPainterItemRenderer {
public:
  using QCanvasPainterItemRenderer::QCanvasPainterItemRenderer;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QCanvasPainterItemRenderer19initializeResourcesEP14QCanvasPainter")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QCanvasPainterItemRenderer8prePaintEP14QCanvasPainter")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QCanvasPainterItemRenderer5paintEP14QCanvasPainter")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QCanvasPainterItemRenderer15synchronizeDataEP18QCanvasPainterItem")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QQuickRhiItemRenderer10initializeEP17QRhiCommandBuffer")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QQuickRhiItemRenderer6renderEP17QRhiCommandBuffer")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QQuickRhiItemRenderer11synchronizeEP13QQuickRhiItem")) {
      taken[6] = call;
      return true;
    }
    return false;
  }

  //  void QCanvasPainterItemRenderer::initializeResources(QCanvasPainter
  //      *painter)
  void initializeResources(QCanvasPainter *painter) override {
    if (taken[0]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall0 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall0>(taken[0]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::initializeResources(painter);
  }

  //  void QCanvasPainterItemRenderer::prePaint(QCanvasPainter *painter)
  void prePaint(QCanvasPainter *painter) override {
    if (taken[1]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall1 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall1>(taken[1]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::prePaint(painter);
  }

  //  void QCanvasPainterItemRenderer::paint(QCanvasPainter *painter)
  void paint(QCanvasPainter *painter) override {
    if (taken[2]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall2 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall2>(taken[2]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::paint(painter);
  }

  //  void QCanvasPainterItemRenderer::synchronizeData(QCanvasPainterItem
  //      *item)
  void synchronizeData(QCanvasPainterItem *item) override {
    if (taken[3]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall3 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall3>(taken[3]);
      call(this, item, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::synchronizeData(item);
  }

  //  void QCanvasPainterItemRenderer::initialize(QRhiCommandBuffer *cb)
  void initialize(QRhiCommandBuffer *cb) override {
    if (taken[4]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall4 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall4>(taken[4]);
      call(this, cb, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::initialize(cb);
  }

  //  void QCanvasPainterItemRenderer::render(QRhiCommandBuffer *cb)
  void render(QRhiCommandBuffer *cb) override {
    if (taken[5]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall5 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall5>(taken[5]);
      call(this, cb, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::render(cb);
  }

  //  void QCanvasPainterItemRenderer::synchronize(QQuickRhiItem *item)
  void synchronize(QQuickRhiItem *item) override {
    if (taken[6]) {
      int handled = 0;
      CuteQCanvasPainterItemRendererCall6 call = reinterpret_cast<CuteQCanvasPainterItemRendererCall6>(taken[6]);
      call(this, item, &handled);
      if (handled) return;
    }
    QCanvasPainterItemRenderer::synchronize(item);
  }
};

//  QCanvasPainterItemRenderer::QCanvasPainterItemRenderer()
extern "C" Q_DECL_EXPORT
QCanvasPainterItemRenderer *ritual_ZN26QCanvasPainterItemRendererC1Ev() {
  return new CuteQCanvasPainterItemRenderer();
}

//  QCanvasPainterItemRenderer::~QCanvasPainterItemRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRendererD1Ev(
    QCanvasPainterItemRenderer *self) {
  delete self;
}

//  QColor QCanvasPainterItemRenderer::fillColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK26QCanvasPainterItemRenderer9fillColorEv(
    const QCanvasPainterItemRenderer *self) {
  return new QColor(self->fillColor());
}

//  QCanvasPainter *QCanvasPainterItemRenderer::painter() const
extern "C" Q_DECL_EXPORT
QCanvasPainter *ritual_ZNK26QCanvasPainterItemRenderer7painterEv(
    const QCanvasPainterItemRenderer *self) {
  return self->painter();
}

//  qreal QCanvasPainterItemRenderer::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QCanvasPainterItemRenderer5widthEv(
    const QCanvasPainterItemRenderer *self) {
  return self->width();
}

//  qreal QCanvasPainterItemRenderer::height() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QCanvasPainterItemRenderer6heightEv(
    const QCanvasPainterItemRenderer *self) {
  return self->height();
}

//  bool QCanvasPainterItemRenderer::hasSharedPainter() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QCanvasPainterItemRenderer16hasSharedPainterEv(
    const QCanvasPainterItemRenderer *self) {
  return self->hasSharedPainter();
}

//  void QCanvasPainterItemRenderer::setSharedPainter(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer16setSharedPainterEb(
    QCanvasPainterItemRenderer *self,
    bool enable) {
  self->setSharedPainter(enable);
}

//  void QCanvasPainterItemRenderer::initializeResources(QCanvasPainter
//      *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer19initializeResourcesEP14QCanvasPainter(
    QCanvasPainterItemRenderer *self,
    QCanvasPainter *painter) {
  self->initializeResources(painter);
}

//  void QCanvasPainterItemRenderer::prePaint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer8prePaintEP14QCanvasPainter(
    QCanvasPainterItemRenderer *self,
    QCanvasPainter *painter) {
  self->prePaint(painter);
}

//  void QCanvasPainterItemRenderer::paint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer5paintEP14QCanvasPainter(
    QCanvasPainterItemRenderer *self,
    QCanvasPainter *painter) {
  self->paint(painter);
}

//  void QCanvasPainterItemRenderer::synchronizeData(QCanvasPainterItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer15synchronizeDataEP18QCanvasPainterItem(
    QCanvasPainterItemRenderer *self,
    QCanvasPainterItem *item) {
  self->synchronizeData(item);
}

//  void QCanvasPainterItemRenderer::initialize(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer10initializeEP17QRhiCommandBuffer(
    QCanvasPainterItemRenderer *self,
    QRhiCommandBuffer *cb) {
  self->initialize(cb);
}

//  void QCanvasPainterItemRenderer::render(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer6renderEP17QRhiCommandBuffer(
    QCanvasPainterItemRenderer *self,
    QRhiCommandBuffer *cb) {
  self->render(cb);
}

//  void QCanvasPainterItemRenderer::synchronize(QQuickRhiItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer11synchronizeEP13QQuickRhiItem(
    QCanvasPainterItemRenderer *self,
    QQuickRhiItem *item) {
  self->synchronize(item);
}

//  void
//      QCanvasPainterItemRenderer::beginCanvasPainting(QCanvasOffscreenCanva
//      s &canvas)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer19beginCanvasPaintingER22QCanvasOffscreenCanvas(
    QCanvasPainterItemRenderer *self,
    QCanvasOffscreenCanvas *canvas) {
  self->beginCanvasPainting(*canvas);
}

//  void QCanvasPainterItemRenderer::endCanvasPainting()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer17endCanvasPaintingEv(
    QCanvasPainterItemRenderer *self) {
  self->endCanvasPainting();
}

//  QCanvasPainterItemRendererPrivate *QCanvasPainterItemRenderer::d_func()
extern "C" Q_DECL_EXPORT
QCanvasPainterItemRendererPrivate *ritual_ZN26QCanvasPainterItemRenderer6d_funcEv(
    QCanvasPainterItemRenderer *self) {
  return self->d_func();
}

//  const QCanvasPainterItemRendererPrivate
//      *QCanvasPainterItemRenderer::d_func() const
extern "C" Q_DECL_EXPORT
const QCanvasPainterItemRendererPrivate *ritual_ZNK26QCanvasPainterItemRenderer6d_funcEv(
    const QCanvasPainterItemRenderer *self) {
  return self->d_func();
}

//  void QCanvasPainterItemRenderer::grabCanvasImpl(const
//      QCanvasOffscreenCanvas &canvas, const QObject *context,
//      QtPrivate::QSlotObjectBase *slotObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCanvasPainterItemRenderer14grabCanvasImplERK22QCanvasOffscreenCanvasPK7QObjectPN9QtPrivate15QSlotObjectBaseE(
    QCanvasPainterItemRenderer *self,
    const QCanvasOffscreenCanvas *canvas,
    const QObject *context,
    QtPrivate::QSlotObjectBase *slotObj) {
  self->grabCanvasImpl(*canvas, context, slotObj);
}

//  a Python function taken by a CuteQCanvasPainterItemRenderer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasPainterItemRenderer(
    QCanvasPainterItemRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasPainterItemRenderer *>(self)->take(key, call);
}

//  void QCanvasPainterItemRenderer::initializeResources(QCanvasPainter
//      *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer19initializeResourcesEP14QCanvasPainter(
    QCanvasPainterItemRenderer *self,
    QCanvasPainter *painter) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::initializeResources(
      painter);
}

//  void QCanvasPainterItemRenderer::prePaint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer8prePaintEP14QCanvasPainter(
    QCanvasPainterItemRenderer *self,
    QCanvasPainter *painter) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::prePaint(
      painter);
}

//  void QCanvasPainterItemRenderer::paint(QCanvasPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer5paintEP14QCanvasPainter(
    QCanvasPainterItemRenderer *self,
    QCanvasPainter *painter) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::paint(
      painter);
}

//  void QCanvasPainterItemRenderer::synchronizeData(QCanvasPainterItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer15synchronizeDataEP18QCanvasPainterItem(
    QCanvasPainterItemRenderer *self,
    QCanvasPainterItem *item) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::synchronizeData(
      item);
}

//  void QCanvasPainterItemRenderer::initialize(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer10initializeEP17QRhiCommandBuffer(
    QCanvasPainterItemRenderer *self,
    QRhiCommandBuffer *cb) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::initialize(
      cb);
}

//  void QCanvasPainterItemRenderer::render(QRhiCommandBuffer *cb)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer6renderEP17QRhiCommandBuffer(
    QCanvasPainterItemRenderer *self,
    QRhiCommandBuffer *cb) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::render(
      cb);
}

//  void QCanvasPainterItemRenderer::synchronize(QQuickRhiItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QCanvasPainterItemRenderer11synchronizeEP13QQuickRhiItem(
    QCanvasPainterItemRenderer *self,
    QQuickRhiItem *item) {
  static_cast<OwnQCanvasPainterItemRenderer *>(self)->OwnQCanvasPainterItemRenderer::synchronize(
      item);
}

//  QCanvasPainterItemRenderer::grabCanvas<Functor>(canvas, context,
//  callback), written by hand on 2026-12-06, for
//  QCanvasPainterItemRenderer.grabCanvas: Qt's template with a functor of
//  C++ around two functions of C that Python hands over. Qt calls the
//  functor on the render thread with the picture once the texture is read
//  back, before this returns or later: 'call' gets 'key' and the address of
//  a copy made here with 'new', which is Python's own from there. The copy
//  has pixels of its own ('QImage::copy'): the image Qt hands over may
//  stand on the bytes of the readback, which go with the call. Qt keeps
//  the functor in a slot object until then, and Python its function as
//  long: 'drop' is called with 'key' when the last copy of the functor
//  goes, called or not (a null canvas, or the context removed first). The
//  shared pointer counts the copies, as C++ copies and moves a functor on
//  its way in.
//
//  Gives false, and calls nothing of Qt's, for a renderer that has no
//  painter: Qt's 'grabCanvasImpl' reads the painter factory of the
//  renderer without asking whether it is there, which ends the program
//  before the first 'initialize'. Qt's 'painter()' gives the painter only
//  where the factory is there and valid.
extern "C" Q_DECL_EXPORT
bool ritual_cute_canvas_painter_item_renderer_grab_canvas(
    QCanvasPainterItemRenderer *self,
    const QCanvasOffscreenCanvas *canvas,
    const QObject *context,
    void (*call)(void *, void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  if (!self->painter())
    return false;
  self->grabCanvas(
      *canvas, context,
      [call, held](const QImage &image) {
        call(held.get(), new QImage(image.copy()));
      });
  return true;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QCanvasPainterItemRenderer, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasPainterItemRenderer() {
  return new QMetaType(QMetaType::fromType<QCanvasPainterItemRenderer>());
}

#endif  // 1
