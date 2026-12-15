//  Written by hand on 2026-12-15, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGraphicsEffectSource in
//  QtWidgets/private/qgraphicseffect_p.h and hands its objects to a program
//  by the public function QGraphicsEffect::source: an eldritch class. Each
//  ritual is on public functions of the class alone.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#include <QtWidgets/private/qgraphicseffect_p.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qwidget.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qrect.h>

//  const QGraphicsItem *QGraphicsEffectSource::graphicsItem() const
extern "C" Q_DECL_EXPORT
const QGraphicsItem *ritual_cute_graphics_effect_source_graphics_item(
    const QGraphicsEffectSource *self) {
  return self->graphicsItem();
}

//  const QWidget *QGraphicsEffectSource::widget() const
extern "C" Q_DECL_EXPORT
const QWidget *ritual_cute_graphics_effect_source_widget(
    const QGraphicsEffectSource *self) {
  return self->widget();
}

//  const QStyleOption *QGraphicsEffectSource::styleOption() const
//  Qt's own lives for one drawing alone: a copy, which Python owns. It is
//  always the one an item is drawn with.
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_cute_graphics_effect_source_style_option(
    const QGraphicsEffectSource *self) {
  const QStyleOptionGraphicsItem *option =
      qstyleoption_cast<const QStyleOptionGraphicsItem *>(
          self->styleOption());
  return option ? new QStyleOptionGraphicsItem(*option) : nullptr;
}

//  bool QGraphicsEffectSource::isPixmap() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphics_effect_source_is_pixmap(
    const QGraphicsEffectSource *self) {
  return self->isPixmap();
}

//  void QGraphicsEffectSource::draw(QPainter *painter)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphics_effect_source_draw(
    QGraphicsEffectSource *self,
    QPainter *painter) {
  self->draw(painter);
}

//  void QGraphicsEffectSource::update()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphics_effect_source_update(QGraphicsEffectSource *self) {
  self->update();
}

//  QRectF QGraphicsEffectSource::boundingRect(Qt::CoordinateSystem
//      coordinateSystem) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_cute_graphics_effect_source_bounding_rect(
    const QGraphicsEffectSource *self,
    int system) {
  return new QRectF(
      self->boundingRect(static_cast<Qt::CoordinateSystem>(system)));
}

//  QPixmap QGraphicsEffectSource::pixmap(Qt::CoordinateSystem system,
//      QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_cute_graphics_effect_source_pixmap(
    const QGraphicsEffectSource *self,
    int system,
    QPoint *offset,
    int mode) {
  return new QPixmap(self->pixmap(
      static_cast<Qt::CoordinateSystem>(system),
      offset,
      static_cast<QGraphicsEffect::PixmapPadMode>(mode)));
}

//  Whether 'pixmap' may be asked now. For a widget and the coordinates of
//  the widget, Qt reads the painter of the drawing without looking whether
//  one is running. It says so itself for the coordinates of the device: the
//  rectangle is null outside of a drawing.
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphics_effect_source_may_give_pixmap(
    const QGraphicsEffectSource *self,
    int system) {
  if (system == Qt::DeviceCoordinates || !self->widget())
    return true;
  return !self->boundingRect(Qt::DeviceCoordinates).isNull();
}
#endif  // QT_CONFIG(graphicseffect)
