//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilerstats_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilerstats_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQmlJS::AotStatsEntry::operator<(const AotStatsEntry &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS13AotStatsEntryltERKS0_(
    const QQmlJS::AotStatsEntry *self,
    const QQmlJS::AotStatsEntry *a0) {
  return self->operator<(*a0);
}

//  QQmlJS::AotStatsEntry::~AotStatsEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS13AotStatsEntryD1Ev(QQmlJS::AotStatsEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlJS::AotStatsEntry::AotStatsEntry()
extern "C" Q_DECL_EXPORT
QQmlJS::AotStatsEntry *ritual_ZN6QQmlJS13AotStatsEntryC1Ev() {
  return new QQmlJS::AotStatsEntry();
}

//  QQmlJS::AotStatsEntry::AotStatsEntry(const QQmlJS::AotStatsEntry &other)
extern "C" Q_DECL_EXPORT
QQmlJS::AotStatsEntry *ritual_ZN6QQmlJS13AotStatsEntryC1ERKS0_(
    const QQmlJS::AotStatsEntry *other) {
  return new QQmlJS::AotStatsEntry(*other);
}

//  reads the data member std::chrono::microseconds
//      QQmlJS::AotStatsEntry::codegenDuration
extern "C" Q_DECL_EXPORT
long long ritual_get_6QQmlJS13AotStatsEntry15codegenDuration(
    QQmlJS::AotStatsEntry *self) {
  return static_cast<long long>(self->codegenDuration.count());
}

//  writes the data member std::chrono::microseconds
//      QQmlJS::AotStatsEntry::codegenDuration
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS13AotStatsEntry15codegenDuration(
    QQmlJS::AotStatsEntry *self,
    long long value) {
  self->codegenDuration = std::chrono::microseconds(value);
}

//  reads the data member QString QQmlJS::AotStatsEntry::functionName
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS13AotStatsEntry12functionName(
    QQmlJS::AotStatsEntry *self) {
  return new QString(self->functionName);
}

//  writes the data member QString QQmlJS::AotStatsEntry::functionName
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS13AotStatsEntry12functionName(
    QQmlJS::AotStatsEntry *self,
    const QString *value) {
  self->functionName = *value;
}

//  reads the data member QString QQmlJS::AotStatsEntry::message
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS13AotStatsEntry7message(
    QQmlJS::AotStatsEntry *self) {
  return new QString(self->message);
}

//  writes the data member QString QQmlJS::AotStatsEntry::message
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS13AotStatsEntry7message(
    QQmlJS::AotStatsEntry *self,
    const QString *value) {
  self->message = *value;
}

//  reads the data member int QQmlJS::AotStatsEntry::line
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS13AotStatsEntry4line(QQmlJS::AotStatsEntry *self) {
  return self->line;
}

//  writes the data member int QQmlJS::AotStatsEntry::line
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS13AotStatsEntry4line(
    QQmlJS::AotStatsEntry *self,
    int value) {
  self->line = value;
}

//  reads the data member int QQmlJS::AotStatsEntry::column
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS13AotStatsEntry6column(QQmlJS::AotStatsEntry *self) {
  return self->column;
}

//  writes the data member int QQmlJS::AotStatsEntry::column
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS13AotStatsEntry6column(
    QQmlJS::AotStatsEntry *self,
    int value) {
  self->column = value;
}

//  reads the data member CodegenResult QQmlJS::AotStatsEntry::codegenResult
extern "C" Q_DECL_EXPORT
QQmlJS::CodegenResult ritual_get_6QQmlJS13AotStatsEntry13codegenResult(
    QQmlJS::AotStatsEntry *self) {
  return self->codegenResult;
}

//  writes the data member CodegenResult QQmlJS::AotStatsEntry::codegenResult
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS13AotStatsEntry13codegenResult(
    QQmlJS::AotStatsEntry *self,
    QQmlJS::CodegenResult value) {
  self->codegenResult = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AotStatsEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AotStatsEntry() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AotStatsEntry>());
}
