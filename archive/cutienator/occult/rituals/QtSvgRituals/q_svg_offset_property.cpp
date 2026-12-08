//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgcssproperties_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtSvg/qtsvgglobal.h>
#include <QtSvg/private/qtsvgglobal_p.h>
#if QT_CONFIG(cssparser)
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgcssproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgOffsetProperty::~QSvgOffsetProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSvgOffsetPropertyD1Ev(QSvgOffsetProperty *self) {
  delete self;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)

//  QSvgOffsetProperty::QSvgOffsetProperty()
extern "C" Q_DECL_EXPORT
QSvgOffsetProperty *ritual_ZN18QSvgOffsetPropertyC1Ev() {
  return new QSvgOffsetProperty();
}

//  QSvgOffsetProperty::QSvgOffsetProperty(const QSvgOffsetProperty &other)
extern "C" Q_DECL_EXPORT
QSvgOffsetProperty *ritual_ZN18QSvgOffsetPropertyC1ERKS_(
    const QSvgOffsetProperty *other) {
  return new QSvgOffsetProperty(*other);
}

//  reads the data member qreal QSvgOffsetProperty::distance
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSvgOffsetProperty8distance(QSvgOffsetProperty *self) {
  return self->distance;
}

//  writes the data member qreal QSvgOffsetProperty::distance
extern "C" Q_DECL_EXPORT
void ritual_set_18QSvgOffsetProperty8distance(
    QSvgOffsetProperty *self,
    qreal value) {
  self->distance = value;
}

//  reads the data member qreal QSvgOffsetProperty::angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSvgOffsetProperty5angle(QSvgOffsetProperty *self) {
  return self->angle;
}

//  writes the data member qreal QSvgOffsetProperty::angle
extern "C" Q_DECL_EXPORT
void ritual_set_18QSvgOffsetProperty5angle(
    QSvgOffsetProperty *self,
    qreal value) {
  self->angle = value;
}

//  reads the data member QtSvg::OffsetRotateType
//      QSvgOffsetProperty::rotateType
extern "C" Q_DECL_EXPORT
QtSvg::OffsetRotateType ritual_get_18QSvgOffsetProperty10rotateType(
    QSvgOffsetProperty *self) {
  return self->rotateType;
}

//  writes the data member QtSvg::OffsetRotateType
//      QSvgOffsetProperty::rotateType
extern "C" Q_DECL_EXPORT
void ritual_set_18QSvgOffsetProperty10rotateType(
    QSvgOffsetProperty *self,
    QtSvg::OffsetRotateType value) {
  self->rotateType = value;
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qpainterpath.h>

#if QT_CONFIG(cssparser)

//  reads the data member std::optional<QPainterPath>
//      QSvgOffsetProperty::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_18QSvgOffsetProperty4path(
    QSvgOffsetProperty *self) {
  return [](std::optional<QPainterPath> given) -> QPainterPath * {
    return given ? new QPainterPath(std::move(*given)) : nullptr;
  }(self->path);
}

//  writes the data member std::optional<QPainterPath>
//      QSvgOffsetProperty::path
extern "C" Q_DECL_EXPORT
void ritual_set_18QSvgOffsetProperty4path(
    QSvgOffsetProperty *self,
    const QPainterPath *value) {
  self->path = value ? std::optional<QPainterPath>(*value) : std::optional<QPainterPath>();
}

#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)

//  the QMetaType of QSvgOffsetProperty, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgOffsetProperty() {
  return new QMetaType(QMetaType::fromType<QSvgOffsetProperty>());
}

#endif  // QT_CONFIG(cssparser)
