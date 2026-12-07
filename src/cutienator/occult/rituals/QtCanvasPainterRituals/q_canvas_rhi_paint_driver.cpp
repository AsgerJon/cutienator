//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvasrhipaintdriver.h, Qt 6.12.0. Changes made here are
//  lost. Edited by hand on 2026-12-06:
//  ritual_cute_canvas_rhi_paint_driver_grab_canvas, for
//  QCanvasRhiPaintDriver.grabCanvas, with the three lines bringing in
//  QObject, QImage and std::shared_ptr for it; it reads the renderer of the
//  driver, and whether it is valid, where Qt 6.12.0 lays them out, as said
//  there.
#include <QtCanvasPainter/qcanvasrhipaintdriver.h>
#include <QtGui/qcolor.h>
#include <QtCore/qsize.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCanvasPainter/qcanvasoffscreencanvas.h>
#include <QtCore/qobject.h>
#include <QtGui/qimage.h>
#include <memory>

//  QCanvasRhiPaintDriver::QCanvasRhiPaintDriver()
extern "C" Q_DECL_EXPORT
QCanvasRhiPaintDriver *ritual_ZN21QCanvasRhiPaintDriverC1Ev() {
  return new QCanvasRhiPaintDriver();
}

//  QCanvasRhiPaintDriver::~QCanvasRhiPaintDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriverD1Ev(QCanvasRhiPaintDriver *self) {
  delete self;
}

//  void QCanvasRhiPaintDriver::resetForNewFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver16resetForNewFrameEv(
    QCanvasRhiPaintDriver *self) {
  self->resetForNewFrame();
}

//  void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
//      QRhiRenderTarget *rt, QColor fillColor, QSize logicalSize, qreal dpr,
//      BeginPaintFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver10beginPaintEP17QRhiCommandBufferP16QRhiRenderTarget6QColor5QSized6QFlagsINS_14BeginPaintFlagEE(
    QCanvasRhiPaintDriver *self,
    QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt,
    const QColor *fillColor,
    const QSize *logicalSize,
    qreal dpr,
    int flags) {
  self->beginPaint(
      cb,
      rt,
      *fillColor,
      *logicalSize,
      dpr,
      QFlags<QCanvasRhiPaintDriver::BeginPaintFlag>::fromInt(flags));
}

//  void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
//      QRhiRenderTarget *rt, const QMatrix4x4 &matrix, BeginPaintFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver10beginPaintEP17QRhiCommandBufferP16QRhiRenderTargetRK10QMatrix4x46QFlagsINS_14BeginPaintFlagEE(
    QCanvasRhiPaintDriver *self,
    QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt,
    const QMatrix4x4 *matrix,
    int flags) {
  self->beginPaint(
      cb,
      rt,
      *matrix,
      QFlags<QCanvasRhiPaintDriver::BeginPaintFlag>::fromInt(flags));
}

//  void QCanvasRhiPaintDriver::beginPaint(QCanvasOffscreenCanvas &canvas,
//      QRhiCommandBuffer *cb, BeginPaintFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver10beginPaintER22QCanvasOffscreenCanvasP17QRhiCommandBuffer6QFlagsINS_14BeginPaintFlagEE(
    QCanvasRhiPaintDriver *self,
    QCanvasOffscreenCanvas *canvas,
    QRhiCommandBuffer *cb,
    int flags) {
  self->beginPaint(
      *canvas,
      cb,
      QFlags<QCanvasRhiPaintDriver::BeginPaintFlag>::fromInt(flags));
}

//  void QCanvasRhiPaintDriver::endPaint(EndPaintFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver8endPaintE6QFlagsINS_12EndPaintFlagEE(
    QCanvasRhiPaintDriver *self,
    int flags) {
  self->endPaint(
      QFlags<QCanvasRhiPaintDriver::EndPaintFlag>::fromInt(flags));
}

//  void QCanvasRhiPaintDriver::renderPaint()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver11renderPaintEv(
    QCanvasRhiPaintDriver *self) {
  self->renderPaint();
}

//  void QCanvasRhiPaintDriver::grabCanvasImpl(const QCanvasOffscreenCanvas
//      &canvas, const QObject *context, QtPrivate::QSlotObjectBase *slotObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasRhiPaintDriver14grabCanvasImplERK22QCanvasOffscreenCanvasPK7QObjectPN9QtPrivate15QSlotObjectBaseE(
    QCanvasRhiPaintDriver *self,
    const QCanvasOffscreenCanvas *canvas,
    const QObject *context,
    QtPrivate::QSlotObjectBase *slotObj) {
  self->grabCanvasImpl(*canvas, context, slotObj);
}

//  QCanvasRhiPaintDriver::grabCanvas<Functor>(canvas, context, callback),
//  written by hand on 2026-12-06, for QCanvasRhiPaintDriver.grabCanvas:
//  Qt's template with a functor of C++ around two functions of C that
//  Python hands over. Qt calls the functor with the picture once the
//  texture is read back, before this returns or later: 'call' gets 'key'
//  and the address of a copy made here with 'new', which is Python's own
//  from there. The copy has pixels of its own ('QImage::copy'): the image
//  Qt hands over may stand on the bytes of the readback, which go with the
//  call. Qt keeps the functor in a slot object until then, and Python its
//  function as long: 'drop' is called with 'key' when the last copy of the
//  functor goes, called or not (a null canvas, or the context removed
//  first). The shared pointer counts the copies, as C++ copies and moves a
//  functor on its way in.
//
//  Gives false, and calls nothing of Qt's, for a driver that has no
//  renderer: Qt's 'grabCanvasImpl' calls the renderer without asking
//  whether it is there, which ends the program. Only
//  'QCanvasPainterFactory::create' gives a driver its renderer, to the
//  driver of that factory ('paintDriver()'); one made by its constructor
//  never has one. Nothing public of the driver says so, and its private
//  header does not compile from an installed Qt (it brings in "engine/..."
//  beside itself), so the renderer is read where Qt 6.12.0 lays it out
//  (qcanvasrhipaintdriver.h and qcanvasrhipaintdriver_p.h): the one member
//  of the driver is 'std::unique_ptr<QCanvasRhiPaintDriverPrivate> d', a
//  pointer, and the private class begins with 'QCanvasPainter *painter'
//  and 'QCPainterRhiRenderer *renderer'. The compiler refuses the ritual
//  where the driver is not one pointer.
//
//  Gives false too where the renderer is no longer valid: after
//  'QCanvasPainterFactory::destroy', which keeps the driver and its
//  renderer but takes the renderer's graphics context, Qt's own reads
//  that context, and the program ends as well. The renderer, Qt's
//  engine class 'QCPainterRhiRenderer' (engine/qcpainterrhirenderer_p.h),
//  has no base class and no virtual function, and its first member is
//  'QCContext *ctx', which its 'isValid()' asks for: 'ctx != nullptr'.
//  It is read there, as the factory's 'isValid()' reads it.
namespace {

struct CuteRhiPaintDriverPrivateHead {
  void *painter;
  void *renderer;
};

struct CuteRhiRendererHead {
  void *ctx;
};

}  // namespace

extern "C" Q_DECL_EXPORT
bool ritual_cute_canvas_rhi_paint_driver_grab_canvas(
    QCanvasRhiPaintDriver *self,
    const QCanvasOffscreenCanvas *canvas,
    const QObject *context,
    void (*call)(void *, void *),
    void (*drop)(void *),
    void *key) {
  static_assert(sizeof(QCanvasRhiPaintDriver) == sizeof(void *),
                "QCanvasRhiPaintDriver is not laid out as in Qt 6.12.0");
  std::shared_ptr<void> held(key, drop);
  const CuteRhiPaintDriverPrivateHead *head = *reinterpret_cast<
      const CuteRhiPaintDriverPrivateHead *const *>(self);
  if (!head || !head->renderer)
    return false;
  if (!static_cast<const CuteRhiRendererHead *>(head->renderer)->ctx)
    return false;
  self->grabCanvas(
      *canvas, context,
      [call, held](const QImage &image) {
        call(held.get(), new QImage(image.copy()));
      });
  return true;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasRhiPaintDriver, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasRhiPaintDriver() {
  return new QMetaType(QMetaType::fromType<QCanvasRhiPaintDriver>());
}
