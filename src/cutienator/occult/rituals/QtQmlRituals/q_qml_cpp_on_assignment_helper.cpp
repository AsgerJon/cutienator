//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcpponassignment_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcpponassignment_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlproperty.h>

//  void QQmlCppOnAssignmentHelper::set(QQmlPropertyValueInterceptor
//      *interceptor, const QQmlProperty &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlCppOnAssignmentHelper3setEP28QQmlPropertyValueInterceptorRK12QQmlProperty(
    QQmlPropertyValueInterceptor *interceptor,
    const QQmlProperty *property) {
  QQmlCppOnAssignmentHelper::set(interceptor, *property);
}

//  void QQmlCppOnAssignmentHelper::set(QQmlPropertyValueSource *valueSource,
//      const QQmlProperty &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlCppOnAssignmentHelper3setEP23QQmlPropertyValueSourceRK12QQmlProperty(
    QQmlPropertyValueSource *valueSource,
    const QQmlProperty *property) {
  QQmlCppOnAssignmentHelper::set(valueSource, *property);
}

//  QQmlCppOnAssignmentHelper::~QQmlCppOnAssignmentHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlCppOnAssignmentHelperD1Ev(
    QQmlCppOnAssignmentHelper *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlCppOnAssignmentHelper::QQmlCppOnAssignmentHelper()
extern "C" Q_DECL_EXPORT
QQmlCppOnAssignmentHelper *ritual_ZN25QQmlCppOnAssignmentHelperC1Ev() {
  return new QQmlCppOnAssignmentHelper();
}

//  QQmlCppOnAssignmentHelper::QQmlCppOnAssignmentHelper(const
//      QQmlCppOnAssignmentHelper &other)
extern "C" Q_DECL_EXPORT
QQmlCppOnAssignmentHelper *ritual_ZN25QQmlCppOnAssignmentHelperC1ERKS_(
    const QQmlCppOnAssignmentHelper *other) {
  return new QQmlCppOnAssignmentHelper(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlCppOnAssignmentHelper, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlCppOnAssignmentHelper() {
  return new QMetaType(QMetaType::fromType<QQmlCppOnAssignmentHelper>());
}
