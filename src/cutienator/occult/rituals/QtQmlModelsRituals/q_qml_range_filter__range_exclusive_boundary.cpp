//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrangefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlrangefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlRangeFilter::RangeExclusiveBoundary::~RangeExclusiveBoundary()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlRangeFilter22RangeExclusiveBoundaryD1Ev(
    QQmlRangeFilter::RangeExclusiveBoundary *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qvariant.h>

//  QQmlRangeFilter::RangeExclusiveBoundary::RangeExclusiveBoundary()
extern "C" Q_DECL_EXPORT
QQmlRangeFilter::RangeExclusiveBoundary *ritual_ZN15QQmlRangeFilter22RangeExclusiveBoundaryC1Ev() {
  return new QQmlRangeFilter::RangeExclusiveBoundary();
}

//  QQmlRangeFilter::RangeExclusiveBoundary::RangeExclusiveBoundary(const
//      QQmlRangeFilter::RangeExclusiveBoundary &other)
extern "C" Q_DECL_EXPORT
QQmlRangeFilter::RangeExclusiveBoundary *ritual_ZN15QQmlRangeFilter22RangeExclusiveBoundaryC1ERKS0_(
    const QQmlRangeFilter::RangeExclusiveBoundary *other) {
  return new QQmlRangeFilter::RangeExclusiveBoundary(*other);
}

//  reads the data member QVariant
//      QQmlRangeFilter::RangeExclusiveBoundary::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_15QQmlRangeFilter22RangeExclusiveBoundary5value(
    QQmlRangeFilter::RangeExclusiveBoundary *self) {
  return &self->value;
}

//  writes the data member QVariant
//      QQmlRangeFilter::RangeExclusiveBoundary::value
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlRangeFilter22RangeExclusiveBoundary5value(
    QQmlRangeFilter::RangeExclusiveBoundary *self,
    const QVariant *value) {
  self->value = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlRangeFilter::RangeExclusiveBoundary, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlRangeFilter_RangeExclusiveBoundary() {
  return new QMetaType(QMetaType::fromType<QQmlRangeFilter::RangeExclusiveBoundary>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
