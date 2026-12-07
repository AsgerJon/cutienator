//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmllocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmllocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlDateExtension::~QQmlDateExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDateExtensionD1Ev(QQmlDateExtension *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  QQmlDateExtension::QQmlDateExtension()
extern "C" Q_DECL_EXPORT
QQmlDateExtension *ritual_ZN17QQmlDateExtensionC1Ev() {
  return new QQmlDateExtension();
}

//  QQmlDateExtension::QQmlDateExtension(const QQmlDateExtension &other)
extern "C" Q_DECL_EXPORT
QQmlDateExtension *ritual_ZN17QQmlDateExtensionC1ERKS_(
    const QQmlDateExtension *other) {
  return new QQmlDateExtension(*other);
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  the QMetaType of QQmlDateExtension, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDateExtension() {
  return new QMetaType(QMetaType::fromType<QQmlDateExtension>());
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)
