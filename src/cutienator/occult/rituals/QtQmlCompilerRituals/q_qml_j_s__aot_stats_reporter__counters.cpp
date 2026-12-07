//  Written by dev_tooling.RitualGenerator from the records of QtQmlCompiler/
//  6.12.0/QtQmlCompiler/private/qqmljscompilerstatsreporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilerstatsreporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::AotStatsReporter::Counters::Counters()
extern "C" Q_DECL_EXPORT
QQmlJS::AotStatsReporter::Counters *ritual_ZN6QQmlJS16AotStatsReporter8CountersC1Ev() {
  return new QQmlJS::AotStatsReporter::Counters();
}

//  reads the data member int QQmlJS::AotStatsReporter::Counters::successes
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS16AotStatsReporter8Counters9successes(
    QQmlJS::AotStatsReporter::Counters *self) {
  return self->successes;
}

//  writes the data member int QQmlJS::AotStatsReporter::Counters::successes
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16AotStatsReporter8Counters9successes(
    QQmlJS::AotStatsReporter::Counters *self,
    int value) {
  self->successes = value;
}

//  reads the data member int QQmlJS::AotStatsReporter::Counters::skips
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS16AotStatsReporter8Counters5skips(
    QQmlJS::AotStatsReporter::Counters *self) {
  return self->skips;
}

//  writes the data member int QQmlJS::AotStatsReporter::Counters::skips
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16AotStatsReporter8Counters5skips(
    QQmlJS::AotStatsReporter::Counters *self,
    int value) {
  self->skips = value;
}

//  reads the data member int QQmlJS::AotStatsReporter::Counters::codegens
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS16AotStatsReporter8Counters8codegens(
    QQmlJS::AotStatsReporter::Counters *self) {
  return self->codegens;
}

//  writes the data member int QQmlJS::AotStatsReporter::Counters::codegens
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16AotStatsReporter8Counters8codegens(
    QQmlJS::AotStatsReporter::Counters *self,
    int value) {
  self->codegens = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJS::AotStatsReporter::Counters::~Counters()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS16AotStatsReporter8CountersD1Ev(
    QQmlJS::AotStatsReporter::Counters *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AotStatsReporter::Counters, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AotStatsReporter_Counters() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AotStatsReporter::Counters>());
}
