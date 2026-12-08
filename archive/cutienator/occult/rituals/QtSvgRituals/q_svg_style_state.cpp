//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgStyleState::~QSvgStyleState()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSvgStyleStateD1Ev(QSvgStyleState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#include <QtGui/qtransform.h>

//  QSvgStyleState::QSvgStyleState()
extern "C" Q_DECL_EXPORT
QSvgStyleState *ritual_ZN14QSvgStyleStateC1Ev() {
  return new QSvgStyleState();
}

//  QSvgStyleState::QSvgStyleState(const QSvgStyleState &other)
extern "C" Q_DECL_EXPORT
QSvgStyleState *ritual_ZN14QSvgStyleStateC1ERKS_(
    const QSvgStyleState *other) {
  return new QSvgStyleState(*other);
}

//  reads the data member QBrush QSvgStyleState::fill
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_14QSvgStyleState4fill(QSvgStyleState *self) {
  return &self->fill;
}

//  writes the data member QBrush QSvgStyleState::fill
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState4fill(
    QSvgStyleState *self,
    const QBrush *value) {
  self->fill = *value;
}

//  reads the data member QPen QSvgStyleState::stroke
extern "C" Q_DECL_EXPORT
QPen *ritual_get_14QSvgStyleState6stroke(QSvgStyleState *self) {
  return &self->stroke;
}

//  writes the data member QPen QSvgStyleState::stroke
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState6stroke(
    QSvgStyleState *self,
    const QPen *value) {
  self->stroke = *value;
}

//  reads the data member qreal QSvgStyleState::fillOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSvgStyleState11fillOpacity(QSvgStyleState *self) {
  return self->fillOpacity;
}

//  writes the data member qreal QSvgStyleState::fillOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState11fillOpacity(
    QSvgStyleState *self,
    qreal value) {
  self->fillOpacity = value;
}

//  reads the data member qreal QSvgStyleState::strokeOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSvgStyleState13strokeOpacity(QSvgStyleState *self) {
  return self->strokeOpacity;
}

//  writes the data member qreal QSvgStyleState::strokeOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState13strokeOpacity(
    QSvgStyleState *self,
    qreal value) {
  self->strokeOpacity = value;
}

//  reads the data member qreal QSvgStyleState::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSvgStyleState7opacity(QSvgStyleState *self) {
  return self->opacity;
}

//  writes the data member qreal QSvgStyleState::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState7opacity(QSvgStyleState *self, qreal value) {
  self->opacity = value;
}

//  reads the data member QTransform QSvgStyleState::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_14QSvgStyleState9transform(QSvgStyleState *self) {
  return &self->transform;
}

//  writes the data member QTransform QSvgStyleState::transform
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState9transform(
    QSvgStyleState *self,
    const QTransform *value) {
  self->transform = *value;
}

//  reads the data member qreal QSvgStyleState::offsetDistance
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSvgStyleState14offsetDistance(QSvgStyleState *self) {
  return self->offsetDistance;
}

//  writes the data member qreal QSvgStyleState::offsetDistance
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState14offsetDistance(
    QSvgStyleState *self,
    qreal value) {
  self->offsetDistance = value;
}

//  reads the data member qreal QSvgStyleState::offsetRotate
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QSvgStyleState12offsetRotate(QSvgStyleState *self) {
  return self->offsetRotate;
}

//  writes the data member qreal QSvgStyleState::offsetRotate
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState12offsetRotate(
    QSvgStyleState *self,
    qreal value) {
  self->offsetRotate = value;
}

//  reads the data member QtSvg::OffsetRotateType
//      QSvgStyleState::offsetRotateType
extern "C" Q_DECL_EXPORT
QtSvg::OffsetRotateType ritual_get_14QSvgStyleState16offsetRotateType(
    QSvgStyleState *self) {
  return self->offsetRotateType;
}

//  writes the data member QtSvg::OffsetRotateType
//      QSvgStyleState::offsetRotateType
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState16offsetRotateType(
    QSvgStyleState *self,
    QtSvg::OffsetRotateType value) {
  self->offsetRotateType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qpainterpath.h>

//  reads the data member std::optional<QPainterPath>
//      QSvgStyleState::offsetPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_14QSvgStyleState10offsetPath(QSvgStyleState *self) {
  return [](std::optional<QPainterPath> given) -> QPainterPath * {
    return given ? new QPainterPath(std::move(*given)) : nullptr;
  }(self->offsetPath);
}

//  writes the data member std::optional<QPainterPath>
//      QSvgStyleState::offsetPath
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgStyleState10offsetPath(
    QSvgStyleState *self,
    const QPainterPath *value) {
  self->offsetPath = value ? std::optional<QPainterPath>(*value) : std::optional<QPainterPath>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgStyleState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgStyleState() {
  return new QMetaType(QMetaType::fromType<QSvgStyleState>());
}
