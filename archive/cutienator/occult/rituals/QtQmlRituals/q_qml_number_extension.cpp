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

//  QQmlNumberExtension::~QQmlNumberExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlNumberExtensionD1Ev(QQmlNumberExtension *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  QQmlNumberExtension::QQmlNumberExtension()
extern "C" Q_DECL_EXPORT
QQmlNumberExtension *ritual_ZN19QQmlNumberExtensionC1Ev() {
  return new QQmlNumberExtension();
}

//  QQmlNumberExtension::QQmlNumberExtension(const QQmlNumberExtension
//      &other)
extern "C" Q_DECL_EXPORT
QQmlNumberExtension *ritual_ZN19QQmlNumberExtensionC1ERKS_(
    const QQmlNumberExtension *other) {
  return new QQmlNumberExtension(*other);
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  the QMetaType of QQmlNumberExtension, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNumberExtension() {
  return new QMetaType(QMetaType::fromType<QQmlNumberExtension>());
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)
