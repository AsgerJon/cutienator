//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGraphicsItemPaintInfo::QGraphicsItemPaintInfo(const QTransform *const
//      xform1, const QTransform *const xform2, const QTransform *const
//      xform3, QRegion *r, QWidget *w, QStyleOptionGraphicsItem *opt,
//      QPainter *p, qreal o, bool b1, bool b2)
extern "C" Q_DECL_EXPORT
QGraphicsItemPaintInfo *ritual_ZN22QGraphicsItemPaintInfoC1EPK10QTransformS2_S2_P7QRegionP7QWidgetP24QStyleOptionGraphicsItemP8QPainterdbb(
    const QTransform *const xform1,
    const QTransform *const xform2,
    const QTransform *const xform3,
    QRegion *r,
    QWidget *w,
    QStyleOptionGraphicsItem *opt,
    QPainter *p,
    qreal o,
    bool b1,
    bool b2) {
  return new QGraphicsItemPaintInfo(
      xform1,
      xform2,
      xform3,
      r,
      w,
      opt,
      p,
      o,
      b1,
      b2);
}

//  QGraphicsItemPaintInfo::~QGraphicsItemPaintInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsItemPaintInfoD1Ev(QGraphicsItemPaintInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QGraphicsItemPaintInfo::QGraphicsItemPaintInfo(const
//      QGraphicsItemPaintInfo &other)
extern "C" Q_DECL_EXPORT
QGraphicsItemPaintInfo *ritual_ZN22QGraphicsItemPaintInfoC1ERKS_(
    const QGraphicsItemPaintInfo *other) {
  return new QGraphicsItemPaintInfo(*other);
}

//  reads the data member const QTransform *
//      QGraphicsItemPaintInfo::viewTransform
extern "C" Q_DECL_EXPORT
const QTransform *ritual_get_22QGraphicsItemPaintInfo13viewTransform(
    QGraphicsItemPaintInfo *self) {
  return self->viewTransform;
}

//  writes the data member const QTransform *
//      QGraphicsItemPaintInfo::viewTransform
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo13viewTransform(
    QGraphicsItemPaintInfo *self,
    const QTransform *value) {
  self->viewTransform = value;
}

//  reads the data member const QTransform *
//      QGraphicsItemPaintInfo::transformPtr
extern "C" Q_DECL_EXPORT
const QTransform *ritual_get_22QGraphicsItemPaintInfo12transformPtr(
    QGraphicsItemPaintInfo *self) {
  return self->transformPtr;
}

//  writes the data member const QTransform *
//      QGraphicsItemPaintInfo::transformPtr
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo12transformPtr(
    QGraphicsItemPaintInfo *self,
    const QTransform *value) {
  self->transformPtr = value;
}

//  reads the data member const QTransform *
//      QGraphicsItemPaintInfo::effectTransform
extern "C" Q_DECL_EXPORT
const QTransform *ritual_get_22QGraphicsItemPaintInfo15effectTransform(
    QGraphicsItemPaintInfo *self) {
  return self->effectTransform;
}

//  writes the data member const QTransform *
//      QGraphicsItemPaintInfo::effectTransform
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo15effectTransform(
    QGraphicsItemPaintInfo *self,
    const QTransform *value) {
  self->effectTransform = value;
}

//  reads the data member QRegion * QGraphicsItemPaintInfo::exposedRegion
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_22QGraphicsItemPaintInfo13exposedRegion(
    QGraphicsItemPaintInfo *self) {
  return self->exposedRegion;
}

//  writes the data member QRegion * QGraphicsItemPaintInfo::exposedRegion
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo13exposedRegion(
    QGraphicsItemPaintInfo *self,
    QRegion *value) {
  self->exposedRegion = value;
}

//  reads the data member QWidget * QGraphicsItemPaintInfo::widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_22QGraphicsItemPaintInfo6widget(
    QGraphicsItemPaintInfo *self) {
  return self->widget;
}

//  writes the data member QWidget * QGraphicsItemPaintInfo::widget
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo6widget(
    QGraphicsItemPaintInfo *self,
    QWidget *value) {
  self->widget = value;
}

//  reads the data member QStyleOptionGraphicsItem *
//      QGraphicsItemPaintInfo::option
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_get_22QGraphicsItemPaintInfo6option(
    QGraphicsItemPaintInfo *self) {
  return self->option;
}

//  writes the data member QStyleOptionGraphicsItem *
//      QGraphicsItemPaintInfo::option
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo6option(
    QGraphicsItemPaintInfo *self,
    QStyleOptionGraphicsItem *value) {
  self->option = value;
}

//  reads the data member QPainter * QGraphicsItemPaintInfo::painter
extern "C" Q_DECL_EXPORT
QPainter *ritual_get_22QGraphicsItemPaintInfo7painter(
    QGraphicsItemPaintInfo *self) {
  return self->painter;
}

//  writes the data member QPainter * QGraphicsItemPaintInfo::painter
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo7painter(
    QGraphicsItemPaintInfo *self,
    QPainter *value) {
  self->painter = value;
}

//  reads the data member qreal QGraphicsItemPaintInfo::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QGraphicsItemPaintInfo7opacity(
    QGraphicsItemPaintInfo *self) {
  return self->opacity;
}

//  writes the data member qreal QGraphicsItemPaintInfo::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo7opacity(
    QGraphicsItemPaintInfo *self,
    qreal value) {
  self->opacity = value;
}

//  reads the data member quint32
//      QGraphicsItemPaintInfo::wasDirtySceneTransform
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QGraphicsItemPaintInfo22wasDirtySceneTransform(
    QGraphicsItemPaintInfo *self) {
  return self->wasDirtySceneTransform;
}

//  writes the data member quint32
//      QGraphicsItemPaintInfo::wasDirtySceneTransform
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo22wasDirtySceneTransform(
    QGraphicsItemPaintInfo *self,
    quint32 value) {
  self->wasDirtySceneTransform = value;
}

//  reads the data member quint32 QGraphicsItemPaintInfo::drawItem
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QGraphicsItemPaintInfo8drawItem(
    QGraphicsItemPaintInfo *self) {
  return self->drawItem;
}

//  writes the data member quint32 QGraphicsItemPaintInfo::drawItem
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsItemPaintInfo8drawItem(
    QGraphicsItemPaintInfo *self,
    quint32 value) {
  self->drawItem = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsItemPaintInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItemPaintInfo() {
  return new QMetaType(QMetaType::fromType<QGraphicsItemPaintInfo>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
