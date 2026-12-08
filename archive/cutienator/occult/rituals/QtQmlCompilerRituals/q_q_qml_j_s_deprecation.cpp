//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsannotation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsannotation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQQmlJSDeprecation::~QQQmlJSDeprecation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQQmlJSDeprecationD1Ev(QQQmlJSDeprecation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQQmlJSDeprecation::QQQmlJSDeprecation()
extern "C" Q_DECL_EXPORT
QQQmlJSDeprecation *ritual_ZN18QQQmlJSDeprecationC1Ev() {
  return new QQQmlJSDeprecation();
}

//  QQQmlJSDeprecation::QQQmlJSDeprecation(const QQQmlJSDeprecation &other)
extern "C" Q_DECL_EXPORT
QQQmlJSDeprecation *ritual_ZN18QQQmlJSDeprecationC1ERKS_(
    const QQQmlJSDeprecation *other) {
  return new QQQmlJSDeprecation(*other);
}

//  reads the data member QString QQQmlJSDeprecation::reason
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQQmlJSDeprecation6reason(QQQmlJSDeprecation *self) {
  return new QString(self->reason);
}

//  writes the data member QString QQQmlJSDeprecation::reason
extern "C" Q_DECL_EXPORT
void ritual_set_18QQQmlJSDeprecation6reason(
    QQQmlJSDeprecation *self,
    const QString *value) {
  self->reason = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQQmlJSDeprecation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQQmlJSDeprecation() {
  return new QMetaType(QMetaType::fromType<QQQmlJSDeprecation>());
}
