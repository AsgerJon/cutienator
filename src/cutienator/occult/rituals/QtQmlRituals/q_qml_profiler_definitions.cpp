//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlprofilerdefinitions_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlprofilerdefinitions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlProfilerDefinitions::~QQmlProfilerDefinitions()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlProfilerDefinitionsD1Ev(QQmlProfilerDefinitions *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_debug)
#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)

//  QQmlProfilerDefinitions::QQmlProfilerDefinitions()
extern "C" Q_DECL_EXPORT
QQmlProfilerDefinitions *ritual_ZN23QQmlProfilerDefinitionsC1Ev() {
  return new QQmlProfilerDefinitions();
}

//  QQmlProfilerDefinitions::QQmlProfilerDefinitions(const
//      QQmlProfilerDefinitions &other)
extern "C" Q_DECL_EXPORT
QQmlProfilerDefinitions *ritual_ZN23QQmlProfilerDefinitionsC1ERKS_(
    const QQmlProfilerDefinitions *other) {
  return new QQmlProfilerDefinitions(*other);
}

#endif  // QT_CONFIG(qml_debug)
#endif  // QT_CONFIG(qml_debug)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_debug)
#if QT_CONFIG(qml_debug)

//  the QMetaType of QQmlProfilerDefinitions, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlProfilerDefinitions() {
  return new QMetaType(QMetaType::fromType<QQmlProfilerDefinitions>());
}

#endif  // QT_CONFIG(qml_debug)
#endif  // QT_CONFIG(qml_debug)
