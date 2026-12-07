//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlMeta/6.12.0/QtQmlMeta/private/qqmllocaleenums_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQmlMeta/qtqmlmetaexports.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)
#include <QtCore/private/qglobal_p.h>
#include <QtQmlMeta/QtQmlMeta>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlMeta/private/qqmllocaleenums_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlLocaleEnums::~QQmlLocaleEnums()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlLocaleEnumsD1Ev(QQmlLocaleEnums *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  QQmlLocaleEnums::QQmlLocaleEnums()
extern "C" Q_DECL_EXPORT
QQmlLocaleEnums *ritual_ZN15QQmlLocaleEnumsC1Ev() {
  return new QQmlLocaleEnums();
}

//  QQmlLocaleEnums::QQmlLocaleEnums(const QQmlLocaleEnums &other)
extern "C" Q_DECL_EXPORT
QQmlLocaleEnums *ritual_ZN15QQmlLocaleEnumsC1ERKS_(
    const QQmlLocaleEnums *other) {
  return new QQmlLocaleEnums(*other);
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  the QMetaType of QQmlLocaleEnums, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlLocaleEnums() {
  return new QMetaType(QMetaType::fromType<QQmlLocaleEnums>());
}

//  the meta-object moc wrote for QQmlLocaleEnums, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlLocaleEnums() {
  return &QQmlLocaleEnums::staticMetaObject;
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)
