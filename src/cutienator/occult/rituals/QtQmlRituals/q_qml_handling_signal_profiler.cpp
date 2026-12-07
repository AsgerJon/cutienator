//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlprofiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlHandlingSignalProfiler::QQmlHandlingSignalProfiler(QQmlProfiler
//      *profiler, QQmlBoundSignalExpression *expression)
extern "C" Q_DECL_EXPORT
QQmlHandlingSignalProfiler *ritual_ZN26QQmlHandlingSignalProfilerC1EP12QQmlProfilerP25QQmlBoundSignalExpression(
    QQmlProfiler *profiler,
    QQmlBoundSignalExpression *expression) {
  return new QQmlHandlingSignalProfiler(profiler, expression);
}

//  QQmlHandlingSignalProfiler::~QQmlHandlingSignalProfiler()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlHandlingSignalProfilerD1Ev(
    QQmlHandlingSignalProfiler *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQmlHandlingSignalProfiler::QQmlHandlingSignalProfiler(const
//      QQmlHandlingSignalProfiler &other)
extern "C" Q_DECL_EXPORT
QQmlHandlingSignalProfiler *ritual_ZN26QQmlHandlingSignalProfilerC1ERKS_(
    const QQmlHandlingSignalProfiler *other) {
  return new QQmlHandlingSignalProfiler(*other);
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQmlHandlingSignalProfiler, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlHandlingSignalProfiler() {
  return new QMetaType(QMetaType::fromType<QQmlHandlingSignalProfiler>());
}

#endif  // !(!QT_CONFIG(qml_debug))
