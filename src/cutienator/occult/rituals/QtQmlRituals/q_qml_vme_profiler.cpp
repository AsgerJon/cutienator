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

//  QQmlVmeProfiler::QQmlVmeProfiler()
extern "C" Q_DECL_EXPORT
QQmlVmeProfiler *ritual_ZN15QQmlVmeProfilerC1Ev() {
  return new QQmlVmeProfiler();
}

//  void QQmlVmeProfiler::init(QQmlProfiler *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlVmeProfiler4initEP12QQmlProfiler(
    QQmlVmeProfiler *self,
    QQmlProfiler *p) {
  self->init(p);
}

//  const QV4::CompiledData::Object *QQmlVmeProfiler::pop()
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Object *ritual_ZN15QQmlVmeProfiler3popEv(
    QQmlVmeProfiler *self) {
  return self->pop();
}

//  void QQmlVmeProfiler::push(const QV4::CompiledData::Object *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlVmeProfiler4pushEPKN3QV412CompiledData6ObjectE(
    QQmlVmeProfiler *self,
    const QV4::CompiledData::Object *object) {
  self->push(object);
}

//  QQmlVmeProfiler::~QQmlVmeProfiler()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlVmeProfilerD1Ev(QQmlVmeProfiler *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QQmlVmeProfiler::QQmlVmeProfiler(const QQmlVmeProfiler &other)
extern "C" Q_DECL_EXPORT
QQmlVmeProfiler *ritual_ZN15QQmlVmeProfilerC1ERKS_(
    const QQmlVmeProfiler *other) {
  return new QQmlVmeProfiler(*other);
}

//  reads the data member QQmlProfiler * QQmlVmeProfiler::profiler
extern "C" Q_DECL_EXPORT
QQmlProfiler *ritual_get_15QQmlVmeProfiler8profiler(QQmlVmeProfiler *self) {
  return self->profiler;
}

//  writes the data member QQmlProfiler * QQmlVmeProfiler::profiler
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlVmeProfiler8profiler(
    QQmlVmeProfiler *self,
    QQmlProfiler *value) {
  self->profiler = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QQmlVmeProfiler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlVmeProfiler() {
  return new QMetaType(QMetaType::fromType<QQmlVmeProfiler>());
}

#endif  // !(!QT_CONFIG(qml_debug))
