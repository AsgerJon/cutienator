//  Written by dev_tooling.RitualGenerator from the records of QtQmlCompiler/
//  6.12.0/QtQmlCompiler/private/qqmljscompilerstatsreporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilerstatsreporter_p.h>
#include <QtQmlCompiler/private/qqmljscompilerstats_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJS::AotStatsReporter::AotStatsReporter(const QQmlJS::AotStats &stats,
//      const QStringList &emptyModules, const QStringList
//      &onlyBytecodeModules)
extern "C" Q_DECL_EXPORT
QQmlJS::AotStatsReporter *ritual_ZN6QQmlJS16AotStatsReporterC1ERKNS_8AotStatsERK5QListI7QStringES8_(
    const QQmlJS::AotStats *stats,
    const QList<QString> *emptyModules,
    const QList<QString> *onlyBytecodeModules) {
  return new QQmlJS::AotStatsReporter(
      *stats,
      *emptyModules,
      *onlyBytecodeModules);
}

//  QString QQmlJS::AotStatsReporter::format() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS16AotStatsReporter6formatEv(
    const QQmlJS::AotStatsReporter *self) {
  return new QString(self->format());
}

//  void QQmlJS::AotStatsReporter::formatDetailedStats(QTextStream &a0) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK6QQmlJS16AotStatsReporter19formatDetailedStatsER11QTextStream(
    const QQmlJS::AotStatsReporter *self,
    QTextStream *a0) {
  self->formatDetailedStats(*a0);
}

//  void QQmlJS::AotStatsReporter::formatSummary(QTextStream &a0) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK6QQmlJS16AotStatsReporter13formatSummaryER11QTextStream(
    const QQmlJS::AotStatsReporter *self,
    QTextStream *a0) {
  self->formatSummary(*a0);
}

//  QString QQmlJS::AotStatsReporter::formatSuccessRate(int codegens, int
//      successes, int skips) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlJS16AotStatsReporter17formatSuccessRateEiii(
    const QQmlJS::AotStatsReporter *self,
    int codegens,
    int successes,
    int skips) {
  return new QString(self->formatSuccessRate(codegens, successes, skips));
}

//  QQmlJS::AotStatsReporter::~AotStatsReporter()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS16AotStatsReporterD1Ev(QQmlJS::AotStatsReporter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJS::AotStatsReporter::AotStatsReporter(const QQmlJS::AotStatsReporter
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJS::AotStatsReporter *ritual_ZN6QQmlJS16AotStatsReporterC1ERKS0_(
    const QQmlJS::AotStatsReporter *other) {
  return new QQmlJS::AotStatsReporter(*other);
}

//  reads the data member const AotStats &
//      QQmlJS::AotStatsReporter::m_aotstats
extern "C" Q_DECL_EXPORT
QQmlJS::AotStats *ritual_get_6QQmlJS16AotStatsReporter10m_aotstats(
    QQmlJS::AotStatsReporter *self) {
  return new QQmlJS::AotStats(self->m_aotstats);
}

//  reads the data member const QStringList &
//      QQmlJS::AotStatsReporter::m_emptyModules
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_6QQmlJS16AotStatsReporter14m_emptyModules(
    QQmlJS::AotStatsReporter *self) {
  return new QList<QString>(self->m_emptyModules);
}

//  reads the data member const QStringList &
//      QQmlJS::AotStatsReporter::m_onlyBytecodeModules
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_6QQmlJS16AotStatsReporter21m_onlyBytecodeModules(
    QQmlJS::AotStatsReporter *self) {
  return new QList<QString>(self->m_onlyBytecodeModules);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member Counters QQmlJS::AotStatsReporter::m_totalCounters
extern "C" Q_DECL_EXPORT
QQmlJS::AotStatsReporter::Counters *ritual_get_6QQmlJS16AotStatsReporter15m_totalCounters(
    QQmlJS::AotStatsReporter *self) {
  return &self->m_totalCounters;
}

//  writes the data member Counters QQmlJS::AotStatsReporter::m_totalCounters
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16AotStatsReporter15m_totalCounters(
    QQmlJS::AotStatsReporter *self,
    const QQmlJS::AotStatsReporter::Counters *value) {
  self->m_totalCounters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AotStatsReporter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AotStatsReporter() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AotStatsReporter>());
}
