//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qstylekitstyle_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLabsStyleKit/qtlabsstylekitexports.h>
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#if 1
#include <QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qstylekitstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(MetricsCacheKey lhs, MetricsCacheKey rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN21QStyleKitStylePrivate15MetricsCacheKeyES0_(
    const QStyleKitStylePrivate::MetricsCacheKey *lhs,
    const QStyleKitStylePrivate::MetricsCacheKey *rhs) {
  return operator==(*lhs, *rhs);
}

//  QStyleKitStylePrivate::MetricsCacheKey::MetricsCacheKey()
extern "C" Q_DECL_EXPORT
QStyleKitStylePrivate::MetricsCacheKey *ritual_ZN21QStyleKitStylePrivate15MetricsCacheKeyC1Ev() {
  return new QStyleKitStylePrivate::MetricsCacheKey();
}

//  reads the data member QQStyleKitReader::ControlType
//      QStyleKitStylePrivate::MetricsCacheKey::type
extern "C" Q_DECL_EXPORT
QQStyleKitReader::ControlType ritual_get_21QStyleKitStylePrivate15MetricsCacheKey4type(
    QStyleKitStylePrivate::MetricsCacheKey *self) {
  return self->type;
}

//  writes the data member QQStyleKitReader::ControlType
//      QStyleKitStylePrivate::MetricsCacheKey::type
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate15MetricsCacheKey4type(
    QStyleKitStylePrivate::MetricsCacheKey *self,
    QQStyleKitReader::ControlType value) {
  self->type = value;
}

//  reads the data member QQSK::State
//      QStyleKitStylePrivate::MetricsCacheKey::state
extern "C" Q_DECL_EXPORT
int ritual_get_21QStyleKitStylePrivate15MetricsCacheKey5state(
    QStyleKitStylePrivate::MetricsCacheKey *self) {
  return static_cast<int>(self->state.toInt());
}

//  writes the data member QQSK::State
//      QStyleKitStylePrivate::MetricsCacheKey::state
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleKitStylePrivate15MetricsCacheKey5state(
    QStyleKitStylePrivate::MetricsCacheKey *self,
    int value) {
  self->state = QFlags<QQSK::StateFlag>::fromInt(value);
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1

//  QStyleKitStylePrivate::MetricsCacheKey::~MetricsCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleKitStylePrivate15MetricsCacheKeyD1Ev(
    QStyleKitStylePrivate::MetricsCacheKey *self) {
  delete self;
}

#endif  // 1

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1

//  the QMetaType of QStyleKitStylePrivate::MetricsCacheKey, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleKitStylePrivate_MetricsCacheKey() {
  return new QMetaType(QMetaType::fromType<QStyleKitStylePrivate::MetricsCacheKey>());
}

#endif  // 1
