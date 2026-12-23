//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/qcanvaspainterfactory.h, Qt 6.12.0. Changes made here are
//  lost, save the two at the end, for 'create' and 'sharedInstance', which
//  take a QRhi, written by hand on 2026-12-22.
#include <QtCanvasPainter/qcanvaspainterfactory.h>
#include <QtCore/qmetatype.h>

//  QCanvasPainterFactory::QCanvasPainterFactory()
extern "C" Q_DECL_EXPORT
QCanvasPainterFactory *ritual_ZN21QCanvasPainterFactoryC1Ev() {
  return new QCanvasPainterFactory();
}

//  QCanvasPainterFactory::~QCanvasPainterFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterFactoryD1Ev(QCanvasPainterFactory *self) {
  delete self;
}

//  bool QCanvasPainterFactory::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QCanvasPainterFactory7isValidEv(
    const QCanvasPainterFactory *self) {
  return self->isValid();
}

//  void QCanvasPainterFactory::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanvasPainterFactory7destroyEv(
    QCanvasPainterFactory *self) {
  self->destroy();
}

//  QCanvasPainter *QCanvasPainterFactory::painter()
extern "C" Q_DECL_EXPORT
QCanvasPainter *ritual_ZN21QCanvasPainterFactory7painterEv(
    QCanvasPainterFactory *self) {
  return self->painter();
}

//  QCanvasRhiPaintDriver *QCanvasPainterFactory::paintDriver()
extern "C" Q_DECL_EXPORT
QCanvasRhiPaintDriver *ritual_ZN21QCanvasPainterFactory11paintDriverEv(
    QCanvasPainterFactory *self) {
  return self->paintDriver();
}

//  the QMetaType of QCanvasPainterFactory, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasPainterFactory() {
  return new QMetaType(QMetaType::fromType<QCanvasPainterFactory>());
}

//  QCanvasPainter *QCanvasPainterFactory::create(QRhi *rhi)
//  Written by hand on 2026-12-22, as the one below: QRhi is an eldritch
//  class, which Qt takes here.
extern "C" Q_DECL_EXPORT
QCanvasPainter *ritual_cute_canvas_painter_factory_create(
    QCanvasPainterFactory *self,
    QRhi *rhi) {
  return self->create(rhi);
}

//  QCanvasPainterFactory *QCanvasPainterFactory::sharedInstance(QRhi *rhi)
extern "C" Q_DECL_EXPORT
QCanvasPainterFactory *ritual_cute_canvas_painter_factory_shared_instance(
    QRhi *rhi) {
  return QCanvasPainterFactory::sharedInstance(rhi);
}
