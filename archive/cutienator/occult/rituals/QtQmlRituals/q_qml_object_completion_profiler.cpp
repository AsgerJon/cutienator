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

//  QQmlObjectCompletionProfiler::QQmlObjectCompletionProfiler(QQmlVmeProfile
//      r *parent)
extern "C" Q_DECL_EXPORT
QQmlObjectCompletionProfiler *ritual_ZN28QQmlObjectCompletionProfilerC1EP15QQmlVmeProfiler(
    QQmlVmeProfiler *parent) {
  return new QQmlObjectCompletionProfiler(parent);
}

//  QQmlObjectCompletionProfiler::~QQmlObjectCompletionProfiler()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlObjectCompletionProfilerD1Ev(
    QQmlObjectCompletionProfiler *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQmlObjectCompletionProfiler::QQmlObjectCompletionProfiler(const
//      QQmlObjectCompletionProfiler &other)
extern "C" Q_DECL_EXPORT
QQmlObjectCompletionProfiler *ritual_ZN28QQmlObjectCompletionProfilerC1ERKS_(
    const QQmlObjectCompletionProfiler *other) {
  return new QQmlObjectCompletionProfiler(*other);
}

//  reads the data member QQmlProfiler *
//      QQmlObjectCompletionProfiler::profiler
extern "C" Q_DECL_EXPORT
QQmlProfiler *ritual_get_28QQmlObjectCompletionProfiler8profiler(
    QQmlObjectCompletionProfiler *self) {
  return self->profiler;
}

//  writes the data member QQmlProfiler *
//      QQmlObjectCompletionProfiler::profiler
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCompletionProfiler8profiler(
    QQmlObjectCompletionProfiler *self,
    QQmlProfiler *value) {
  self->profiler = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQmlObjectCompletionProfiler, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlObjectCompletionProfiler() {
  return new QMetaType(QMetaType::fromType<QQmlObjectCompletionProfiler>());
}

#endif  // !(!QT_CONFIG(qml_debug))
